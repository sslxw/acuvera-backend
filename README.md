# 🚀 Acuvera Backend API

AI-powered waste classification backend built with FastAPI and OpenAI GPT-4 Vision.

## 🏗️ Features

- **AI Classification**: OpenAI GPT-4 Vision for waste classification
- **Real-time Analytics**: In-memory analytics and metrics
- **RESTful API**: Clean FastAPI endpoints
- **CORS Enabled**: Frontend integration ready
- **Environment Variables**: Secure configuration

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Poetry
- OpenAI API Key

### Installation

```bash
# Install dependencies
poetry install

# Set up environment variables
cp .env.example .env
# Edit .env with your OpenAI API key

# Run the server
poetry run uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### Environment Variables

```bash
OPENAI_API_KEY=your_openai_api_key_here
ACUVERA_PASSWORD=Acuvera2024!
```

## 📡 API Endpoints

- `GET /api/health` - Health check
- `POST /api/classify` - Classify waste image
- `POST /api/correct` - Submit correction
- `GET /api/metrics` - Get analytics
- `POST /api/export` - Export data
- `POST /api/import` - Import data
- `POST /api/validate-password` - Validate password

## 🐳 Docker

```bash
# Build image
docker build -t acuvera-backend .

# Run container
docker run -p 8000:8000 -e OPENAI_API_KEY=your_key acuvera-backend
```

## 🌐 Deployment

### Render
1. Connect this repository to Render
2. Set environment variables
3. Deploy automatically

### Railway
1. Connect to Railway
2. Set environment variables
3. Deploy

### Heroku
1. Create Heroku app
2. Set environment variables
3. Deploy with `git push heroku main`

## 📊 Monitoring

- Health check: `GET /api/health`
- Logs: Check deployment platform logs
- Metrics: `GET /api/metrics`

## 🔒 Security

- Password protection for login
- CORS configured for frontend
- Environment variable security
- Input validation

## 📝 License

MIT License - see LICENSE file for details.