import time
import base64
import io
from openai import OpenAI
from PIL import Image
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def classifier(img: Image.Image):
    t0 = time.perf_counter()
    
    try:
        # Convert PIL image to base64
        buffer = io.BytesIO()
        img.save(buffer, format="JPEG", quality=85)
        img_base64 = base64.b64encode(buffer.getvalue()).decode()
        
        # Call OpenAI Vision API
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": """You are a waste classification AI. Analyze this image and classify it as waste material ONLY. 

IMPORTANT: Even if the image shows a person, object, or scene, classify it as waste if it could be considered waste material. Focus on what waste category the main object would belong to.

Return your response as a JSON object with this exact format:
{
    "primary_classification": "main waste type",
    "confidence": 0.95,
    "alternative_classifications": [
        {"type": "alternative1", "confidence": 0.8},
        {"type": "alternative2", "confidence": 0.6},
        {"type": "alternative3", "confidence": 0.4},
        {"type": "alternative4", "confidence": 0.2}
    ],
    "reasoning": "brief explanation of classification"
}

ONLY use these waste categories (choose the closest match):
- plastic
- paper
- cardboard
- glass
- metal
- organic
- fabric
- rubber
- wood
- ceramic
- electronic
- hazardous
- other

If you see a person holding an object, classify the object they're holding. If you see a general scene, classify the most prominent waste material visible. Always provide a waste classification, never refuse to classify."""
                        },
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/jpeg;base64,{img_base64}"
                            }
                        }
                    ]
                }
            ],
            max_tokens=500,
            temperature=0.1
        )
        
        # Parse the response
        content = response.choices[0].message.content
        dt = (time.perf_counter() - t0) * 1000
        
        # Try to parse JSON from response
        import json
        try:
            # Extract JSON from response (in case there's extra text)
            start_idx = content.find('{')
            end_idx = content.rfind('}') + 1
            json_str = content[start_idx:end_idx]
            result = json.loads(json_str)
            
            # Valid waste categories
            valid_categories = [
                "plastic", "paper", "cardboard", "glass", "metal", "organic", 
                "fabric", "rubber", "wood", "ceramic", "electronic", "hazardous", "other"
            ]
            
            # Normalize and validate primary classification
            primary = result["primary_classification"].lower().replace(" ", "_")
            if primary not in valid_categories:
                # Find closest match or default to "other"
                primary = "other"
            
            # Convert to our expected format
            top1 = {
                "label": primary,
                "score": result["confidence"]
            }
            
            # Process alternative classifications
            alternatives = []
            for alt in result["alternative_classifications"]:
                alt_label = alt["type"].lower().replace(" ", "_")
                if alt_label in valid_categories:
                    alternatives.append({
                        "label": alt_label,
                        "score": alt["confidence"]
                    })
            
            # Ensure we have at least one alternative
            if not alternatives:
                alternatives.append({"label": "other", "score": 0.1})
            
            topk = [top1] + alternatives
            
            return {
                "top1": top1,
                "topk": topk,
                "latency_ms": dt,
                "reasoning": result.get("reasoning", "")
            }
            
        except (json.JSONDecodeError, KeyError) as e:
            # Fallback if JSON parsing fails
            print(f"JSON parsing error: {e}")
            print(f"Response content: {content}")
            
            # Extract the first line as primary classification
            lines = content.strip().split('\n')
            primary = lines[0] if lines else "unknown"
            
            return {
                "top1": {"label": primary.lower().replace(" ", "_"), "score": 0.8},
                "topk": [
                    {"label": primary.lower().replace(" ", "_"), "score": 0.8},
                    {"label": "unknown", "score": 0.2}
                ],
                "latency_ms": dt,
                "reasoning": content
            }
            
    except Exception as e:
        print(f"OpenAI API error: {e}")
        dt = (time.perf_counter() - t0) * 1000
        return {
            "top1": {"label": "error", "score": 0.0},
            "topk": [{"label": "error", "score": 0.0}],
            "latency_ms": dt,
            "reasoning": f"API Error: {str(e)}"
        }


def get_model_info():
    return {
        "model": "gpt-4o",
        "task": "waste-classification",
        "provider": "openai",
        "description": "OpenAI GPT-4o for waste material classification"
    }
