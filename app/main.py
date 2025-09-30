from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.schemas import PredictionRequest, PredictionResponse, LabelCorrection, MetricsResponse, ExportBlob
from app.model import classifier, get_model_info
from app.analytics import metrics, record_prediction, record_correction, populate_mock_data
from app.storage import export_json, import_json
from app.utils import validate_image_size, get_file_extension, is_valid_image_extension
from PIL import Image
import io
import logging
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Acuvera API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.get("/api/health")
def health():
    return {"status": "ok"}

@app.post("/api/validate-password")
async def validate_password(password: str):
    """Validate the provided password against the environment variable"""
    try:
        correct_password = os.getenv("ACUVERA_PASSWORD", "Acuvera2024!")
        if password == correct_password:
            return {"valid": True, "message": "Password is correct"}
        else:
            return {"valid": False, "message": "Invalid password"}
    except Exception as e:
        logger.error(f"Error validating password: {e}")
        raise HTTPException(status_code=500, detail="Password validation failed")

@app.get("/api/model-info")
def model_info():
    return get_model_info()

@app.post("/api/classify", response_model=PredictionResponse)
async def classify(file: UploadFile = File(...)):
    try:
        # Validate file size (10MB limit)
        if not validate_image_size(file.size):
            raise HTTPException(status_code=413, detail="File too large. Maximum size is 10MB.")
        
        # Validate file extension
        extension = get_file_extension(file.filename or "")
        if not extension or not is_valid_image_extension(extension):
            raise HTTPException(status_code=400, detail="Invalid file type. Please upload a valid image file.")
        
        bytes_ = await file.read()
        img = Image.open(io.BytesIO(bytes_)).convert("RGB")
    except Exception as e:
        logger.error(f"Error processing image: {e}")
        raise HTTPException(status_code=400, detail=f"Invalid image: {e}")

    try:
        result = classifier(img)
        record_prediction(result)
        return result
    except Exception as e:
        logger.error(f"Error during classification: {e}")
        raise HTTPException(status_code=500, detail="Classification failed")

@app.post("/api/correct", response_model=PredictionResponse)
async def correct(correction: LabelCorrection):
    try:
        updated = record_correction(correction)
        return updated
    except Exception as e:
        logger.error(f"Error recording correction: {e}")
        raise HTTPException(status_code=500, detail="Failed to record correction")

@app.get("/api/metrics", response_model=MetricsResponse)
async def get_metrics():
    try:
        return metrics()
    except Exception as e:
        logger.error(f"Error getting metrics: {e}")
        raise HTTPException(status_code=500, detail="Failed to get metrics")

@app.post("/api/export", response_model=ExportBlob)
async def export():
    try:
        return export_json()
    except Exception as e:
        logger.error(f"Error exporting data: {e}")
        raise HTTPException(status_code=500, detail="Failed to export data")

@app.post("/api/import")
async def import_(blob: ExportBlob):
    try:
        import_json(blob)
        return {"ok": True}
    except Exception as e:
        logger.error(f"Error importing data: {e}")
        raise HTTPException(status_code=400, detail=f"Failed to import data: {e}")

@app.post("/api/populate-mock")
async def populate_mock():
    """Populate the session with mock data for demo purposes"""
    try:
        populate_mock_data()
        return {"ok": True, "message": "Mock data populated successfully"}
    except Exception as e:
        logger.error(f"Error populating mock data: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to populate mock data: {e}")

# For uvicorn script entry
def run():
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

if __name__ == "__main__":
    run()
