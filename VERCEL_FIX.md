# Fixing Vercel Deployment Error

## Problem
```
ModuleNotFoundError: No module named 'distutils'
hint: `distutils` was removed from the standard library in Python 3.12.
```

## Solution

The error occurs because Vercel uses Python 3.12, but your `requirements.txt` has `numpy==1.24.3` which depends on `distutils` (removed in Python 3.12).

### ✅ Fixed Files

1. **`requirements.txt`** - Updated with Python 3.12 compatible versions:
   - `numpy>=1.26.0` (fixes distutils issue)
   - `opencv-python-headless` (lighter, better for serverless)

2. **`vercel.json`** - Added configuration for Vercel deployment

## ⚠️ Important: Vercel Limitations

**Your app has dependencies that won't work on Vercel:**

1. **Tesseract OCR** - Requires system-level installation (not available in serverless)
2. **YOLO Models** - May exceed serverless function size limits (~50MB)
3. **Cold Starts** - First request will be slow (model loading)

## Two Options

### Option 1: Use Updated Requirements (Current Setup)
The updated `requirements.txt` fixes the distutils error, but **Tesseract still won't work**.

**To deploy:**
```bash
vercel
```

**Expected issues:**
- OCR will fail (Tesseract not available)
- Model files may be too large

### Option 2: Use Vercel-Compatible Version (Recommended)

I've created alternative files:

1. **`app-vercel.py`** - Uses EasyOCR instead of Tesseract (no system deps)
2. **`requirements-vercel.txt`** - Compatible dependencies

**To use this version:**

1. Rename files:
   ```bash
   mv app.py app-original.py
   mv app-vercel.py app.py
   mv requirements.txt requirements-original.txt
   mv requirements-vercel.txt requirements.txt
   ```

2. Deploy:
   ```bash
   vercel
   ```

**Note:** EasyOCR is larger and slower than Tesseract, but works on serverless.

## Best Recommendation

**Use Render.com or Railway instead of Vercel** for this application:

- ✅ Supports Tesseract (system dependencies)
- ✅ Better for ML/AI workloads
- ✅ No size limits for model files
- ✅ Free tier available

See `DEPLOYMENT.md` for Render/Railway instructions.

## Quick Fix for Current Error

Just update `requirements.txt` (already done):
- Changed `numpy==1.24.3` → `numpy>=1.26.0`
- Changed `opencv-python==4.8.1.78` → `opencv-python-headless==4.9.0.80`

Then deploy:
```bash
vercel --prod
```

The distutils error should be fixed, but you'll still have Tesseract issues.
