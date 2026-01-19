# Quick Start Guide

Get the Parcel Scanner up and running in 5 minutes!

## Step 1: Install Tesseract OCR

**Windows:**
- Download from: https://github.com/UB-Mannheim/tesseract/wiki
- Install to default location: `C:\Program Files\Tesseract-OCR\`
- Or use Chocolatey: `choco install tesseract`

**macOS:**
```bash
brew install tesseract
```

**Linux:**
```bash
sudo apt-get update
sudo apt-get install tesseract-ocr
```

## Step 2: Install Python Dependencies

```bash
# Create virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Step 3: Run the Application

```bash
python app.py
```

Or use the startup script:
```bash
python start.py
```

## Step 4: Open in Browser

1. Open your browser
2. Navigate to: `http://localhost:5000`
3. Allow camera access when prompted
4. Click "Start Camera"
5. Select an area (optional) and click "Scan Parcel"

## Troubleshooting

### Camera not working?
- Make sure you're using `http://localhost:5000` (localhost works without HTTPS)
- Check browser permissions for camera access
- Try a different browser (Chrome/Firefox recommended)

### Tesseract not found?
- Verify installation: `tesseract --version`
- On Windows, the app will auto-detect common installation paths
- If installed elsewhere, edit `app.py` and set the path manually

### Model not loading?
- The app will try `yolo11n.pt` first, then `yolov8n.pt`
- If neither exists, Ultralytics will download automatically on first use
- This may take a few minutes on first run

### Port already in use?
- Change the port in `app.py`: `app.run(port=5001)`
- Or set environment variable: `set PORT=5001` (Windows) or `export PORT=5001` (macOS/Linux)

## Next Steps

- See `README.md` for full documentation
- See `DEPLOYMENT.md` for deployment options
- Train your own model using the dataset in `train/` folder

## Testing

Test the API endpoint directly:

```bash
# Health check
curl http://localhost:5000/health

# Test detection (requires image data)
# Use the web interface for easier testing
```

## Support

If you encounter issues:
1. Check the console output for error messages
2. Verify all dependencies are installed
3. Ensure Tesseract is in your PATH
4. Check browser console for frontend errors
