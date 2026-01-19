# Project Structure

This document explains all the files in the Parcel Scanner project.

## Core Application Files

### `app.py`
Main Flask backend application. Handles:
- YOLO model loading and inference
- OCR text extraction using Tesseract
- REST API endpoints (`/`, `/api/detect`, `/health`)
- Image processing and parcel detection

### `templates/index.html`
Frontend web interface. Features:
- Camera access and video streaming
- Interactive area selection (click and drag)
- Real-time parcel detection
- Results display with extracted text
- Modern, responsive UI design

### `start.py`
Startup script with dependency checking. Verifies:
- Python packages are installed
- Tesseract OCR is available
- YOLO models are present
- Provides helpful error messages

## Configuration Files

### `requirements.txt`
Python package dependencies:
- Flask (web framework)
- Ultralytics (YOLO models)
- OpenCV (image processing)
- Tesseract OCR bindings
- Other required libraries

### `data.yaml`
YOLO dataset configuration:
- Dataset paths (train/valid/test)
- Number of classes (1: recipient_details_box)
- Class names

### `.gitignore`
Git ignore patterns for:
- Python cache files
- Virtual environments
- IDE files
- OS-specific files

## Deployment Files

### `render.yaml`
Configuration for Render.com deployment:
- Service type and settings
- Build and start commands
- Environment variables

### `Procfile`
Heroku deployment configuration:
- Web process definition

### `runtime.txt`
Python version specification for Heroku:
- Python 3.11.0

### `Dockerfile`
Docker container configuration:
- Base Python image
- Tesseract OCR installation
- Application setup
- Port exposure

### `.dockerignore`
Files to exclude from Docker builds

### `Aptfile`
System packages for Heroku (Tesseract OCR)

## Documentation Files

### `README.md`
Main project documentation:
- Features overview
- Installation instructions
- Usage guide
- API documentation
- Troubleshooting

### `DEPLOYMENT.md`
Deployment guide:
- Multiple deployment options
- Platform-specific instructions
- Environment configuration
- Troubleshooting deployment issues

### `QUICKSTART.md`
Quick start guide:
- 5-minute setup
- Basic troubleshooting
- Testing instructions

### `PROJECT_STRUCTURE.md`
This file - explains project organization

## Dataset Files

### `train/`, `valid/`, `test/`
YOLO format dataset:
- `images/`: Training/validation/test images
- `labels/`: YOLO format annotations
- `labels.cache`: Cached label data

### `yolo11n.pt`, `yolov8n.pt`
Pre-trained YOLO model weights:
- Used for parcel detection
- Auto-downloaded if missing

## File Flow

```
User Browser
    ↓
index.html (Frontend)
    ↓ (HTTP POST /api/detect)
app.py (Backend)
    ↓
YOLO Model (yolo11n.pt/yolov8n.pt)
    ↓ (Detections)
Tesseract OCR
    ↓ (Extracted Text)
JSON Response → Frontend Display
```

## Key Technologies

- **Backend**: Flask (Python web framework)
- **Detection**: YOLO11/YOLOv8 (Ultralytics)
- **OCR**: Tesseract OCR
- **Image Processing**: OpenCV
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Camera**: MediaDevices API (Browser)

## Environment Requirements

- Python 3.8+
- Tesseract OCR (system-level)
- Web browser with camera support
- Internet connection (for model download if needed)

## Deployment Platforms Supported

- ✅ Render.com
- ✅ Railway
- ✅ Heroku
- ✅ Docker
- ✅ Local development
- ✅ Any Python hosting platform
