# Vercel Deployment Guide

## ⚠️ Important Limitations

**Vercel has significant limitations for this application:**

1. **Tesseract OCR**: Not available in serverless functions (requires system-level installation)
2. **Model Size**: YOLO model files may exceed serverless function size limits
3. **Cold Starts**: Serverless functions have cold start delays
4. **Memory Limits**: May hit memory limits with YOLO inference

## Recommended Alternative

**Use Render.com or Railway instead** - they support:
- System dependencies (Tesseract)
- Larger file sizes
- Better for ML/AI workloads
- See `DEPLOYMENT.md` for instructions

## If You Still Want to Deploy on Vercel

### Option 1: Use Python 3.11 (Recommended)

Create `vercel.json` with Python 3.11:

```json
{
  "version": 2,
  "builds": [
    {
      "src": "app.py",
      "use": "@vercel/python",
      "config": {
        "maxLambdaSize": "50mb"
      }
    }
  ],
  "routes": [
    {
      "src": "/(.*)",
      "dest": "app.py"
    }
  ]
}
```

### Option 2: Update requirements.txt for Python 3.12

The current `requirements.txt` has been updated with Python 3.12 compatible versions:
- `numpy>=1.26.0` (fixes distutils issue)
- `opencv-python-headless` (lighter version)

### Option 3: Use Alternative OCR (Cloud-based)

Since Tesseract won't work on Vercel, you could:

1. **Use Google Cloud Vision API** or **AWS Textract** instead
2. **Use EasyOCR** (pure Python, no system dependencies)

To use EasyOCR, update `requirements.txt`:
```
easyocr>=1.7.0
```

And update `app.py`:
```python
import easyocr

# Initialize EasyOCR reader (one-time, can be slow)
reader = easyocr.Reader(['en'])

def extract_text(image):
    try:
        results = reader.readtext(image)
        text = ' '.join([result[1] for result in results])
        return text.strip()
    except Exception as e:
        print(f"OCR Error: {e}")
        return ""
```

## Deployment Steps

1. **Install Vercel CLI:**
   ```bash
   npm i -g vercel
   ```

2. **Login:**
   ```bash
   vercel login
   ```

3. **Deploy:**
   ```bash
   vercel
   ```

4. **For production:**
   ```bash
   vercel --prod
   ```

## Troubleshooting

### Error: "distutils not found"
- ✅ Fixed in updated `requirements.txt` (numpy>=1.26.0)

### Error: "Tesseract not found"
- Use EasyOCR or cloud OCR APIs instead
- Or deploy on Render/Railway

### Error: "Function too large"
- Model files are too big for serverless
- Use external storage (S3, etc.) and download on first request
- Or use Render/Railway

### Error: "Timeout"
- Increase timeout in `vercel.json`:
  ```json
  "functions": {
    "app.py": {
      "maxDuration": 60
    }
  }
  ```

## Best Practice

For ML/AI applications with:
- Large model files
- System dependencies
- Heavy computation

**Use Render.com or Railway** instead of Vercel.

See `DEPLOYMENT.md` for Render/Railway instructions.
