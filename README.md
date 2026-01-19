# 📦 Parcel Scanner - YOLO Detection + OCR

A web application that uses YOLO (You Only Look Once) for parcel detection and OCR (Optical Character Recognition) for text extraction from parcel images. The system allows you to access your camera, select an area, and automatically detect parcels and extract recipient details.

## Features

- 🎥 **Camera Access**: Real-time camera feed in your browser
- 🖱️ **Area Selection**: Select a specific area on the video feed to scan
- 🔍 **YOLO Detection**: Automatic parcel detection using YOLO11/YOLOv8 models
- 📝 **OCR Text Extraction**: Extract text from detected parcels using Tesseract OCR
- 🎨 **Modern UI**: Beautiful, responsive web interface
- 📱 **Mobile Friendly**: Works on desktop and mobile devices

## Project Structure

```
Parcel_Recipient_Details_v2/
├── app.py                 # Flask backend application
├── templates/
│   └── index.html        # Frontend web interface
├── requirements.txt      # Python dependencies
├── data.yaml            # YOLO dataset configuration
├── yolo11n.pt          # YOLO11 model weights
├── yolov8n.pt          # YOLOv8 model weights
├── train/              # Training dataset
├── valid/              # Validation dataset
└── test/               # Test dataset
```

## Prerequisites

- Python 3.8 or higher
- Tesseract OCR installed on your system
- Web browser with camera access support

### Installing Tesseract OCR

**Windows:**
1. Download installer from: https://github.com/UB-Mannheim/tesseract/wiki
2. Install and add to PATH
3. Or use: `choco install tesseract` (if you have Chocolatey)

**macOS:**
```bash
brew install tesseract
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get install tesseract-ocr
```

## Installation

1. **Clone the repository:**
```bash
git clone <your-repo-url>
cd Parcel_Recipient_Details_v2
```

2. **Create a virtual environment:**
```bash
python -m venv venv
```

3. **Activate the virtual environment:**

**Windows:**
```bash
venv\Scripts\activate
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

4. **Install dependencies:**
```bash
pip install -r requirements.txt
```

5. **Download YOLO model weights** (if not already present):
   - The repository should include `yolo11n.pt` or `yolov8n.pt`
   - If missing, Ultralytics will download automatically on first run

## Usage

1. **Start the Flask server:**
```bash
python app.py
```

2. **Open your browser:**
   - Navigate to `http://localhost:5000`
   - Allow camera access when prompted

3. **Use the application:**
   - Click **"Start Camera"** to begin
   - Click and drag on the video feed to select an area (optional)
   - Click **"Scan Parcel"** to detect parcels and extract text
   - View results in the results panel

## Deployment Options

### Option 1: Deploy on Render (Recommended)

1. Create a `render.yaml` file (see below)
2. Push to GitHub
3. Connect your GitHub repo to Render
4. Render will automatically deploy

### Option 2: Deploy on Railway

1. Install Railway CLI: `npm i -g @railway/cli`
2. Run: `railway login` and `railway init`
3. Deploy: `railway up`

### Option 3: Deploy on Heroku

1. Create a `Procfile` (see below)
2. Install Heroku CLI
3. Run: `heroku create` and `git push heroku main`

### Option 4: Local Development

Just run `python app.py` and access at `http://localhost:5000`

## Configuration Files

### For Render Deployment

Create `render.yaml`:
```yaml
services:
  - type: web
    name: parcel-scanner
    env: python
    buildCommand: pip install -r requirements.txt
    startCommand: python app.py
    envVars:
      - key: PYTHON_VERSION
        value: 3.11.0
```

### For Heroku Deployment

Create `Procfile`:
```
web: python app.py
```

Create `runtime.txt`:
```
python-3.11.0
```

## Model Training

The YOLO model can be trained on your custom dataset:

```python
from ultralytics import YOLO

# Load a model
model = YOLO('yolo11n.pt')  # or yolov8n.pt

# Train the model
model.train(data='data.yaml', epochs=100, imgsz=640)
```

## API Endpoints

### POST `/api/detect`

Detect parcels and extract text from an image.

**Request Body:**
```json
{
  "image": "data:image/jpeg;base64,...",
  "selection": {
    "x1": 100,
    "y1": 100,
    "x2": 500,
    "y2": 400
  }
}
```

**Response:**
```json
{
  "detections": [
    {
      "bbox": [100, 100, 500, 400],
      "confidence": 0.95,
      "class": 0,
      "text": "Extracted text here"
    }
  ],
  "extracted_texts": ["Text 1", "Text 2"],
  "count": 1
}
```

## Troubleshooting

### Camera not working
- Ensure you're using HTTPS or localhost (browsers require secure context for camera)
- Check browser permissions for camera access

### Tesseract not found
- Ensure Tesseract is installed and in your PATH
- On Windows, you may need to set the path in code:
  ```python
  pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
  ```

### Model not loading
- Ensure model files (`yolo11n.pt` or `yolov8n.pt`) are present
- Check that Ultralytics can download models if missing

## License

CC BY 4.0 (as per dataset license)

## Contributing

Feel free to submit issues and enhancement requests!

## Acknowledgments

- YOLO models by Ultralytics
- Tesseract OCR
- Roboflow for dataset management
