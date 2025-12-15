# VoiceGuardAI Inference API

This project implements a lightweight Flask-based backend API for detecting potential deepfake audio or video content. The system focuses on secure API design, media handling, and structured inference responses using mock detection logic (as permitted by the task).

## Features
- Audio and video file upload
- API key–based authentication
- Rate-limited inference endpoint
- Mock deepfake detection with confidence score
- JSON-based structured responses
- Health check endpoint
- Clean and modular backend design

## Tech Stack
- Python 3
- Flask
- Flask-Limiter
- Docker-ready architecture

## Project Structure
voiceguardai-api/
├── app.py
├── config.py
├── requirements.txt
├── utils/
│ ├── detector.py
│ ├── validator.py
│ └── init.py
├── uploads/
└── README.md




## API Endpoints

### Health Check
GET /health

Response:
{
  "service": "VoiceGuardAI API",
  "status": "ok"
}

### Analyze Media
POST /analyze  
Header:
X-API-KEY: voiceguard-secret-key  

Form Data:
file = audio/video file

Response:
{
  "status": "success",
  "filename": "sample.mp4",
  "result": {
    "media_type": "video",
    "prediction": "fake",
    "confidence": 0.89,
    "processing_time_ms": 0
  }
}


## Notes
- Detection logic is mock-based as allowed by the task.
- Focus is on backend architecture, security, and inference flow.
- The system can be extended with real ML models in the future.
