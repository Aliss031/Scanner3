# Deployment Guide

This guide covers different deployment options for the Parcel Scanner application.

## Quick Start (Local Development)

```bash
# Install dependencies
pip install -r requirements.txt

# Run the application
python app.py
# or
python start.py
```

Then open `http://localhost:5000` in your browser.

## Deployment Options

### 1. Render (Recommended - Free Tier Available)

1. **Push to GitHub:**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin <your-github-repo-url>
   git push -u origin main
   ```

2. **Deploy on Render:**
   - Go to https://render.com
   - Sign up/login with GitHub
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Render will auto-detect the `render.yaml` file
   - Click "Create Web Service"
   - Wait for deployment (first time may take 5-10 minutes)

3. **Configure Environment:**
   - Render will automatically install dependencies
   - Make sure Tesseract is available (may need to add buildpack)

**Note:** For Tesseract on Render, you may need to add a buildpack or use a Dockerfile.

### 2. Railway

1. **Install Railway CLI:**
   ```bash
   npm i -g @railway/cli
   ```

2. **Login and Initialize:**
   ```bash
   railway login
   railway init
   ```

3. **Deploy:**
   ```bash
   railway up
   ```

4. **Set Environment Variables** (if needed):
   ```bash
   railway variables set PORT=5000
   ```

### 3. Heroku

1. **Install Heroku CLI:**
   - Download from https://devcenter.heroku.com/articles/heroku-cli

2. **Login:**
   ```bash
   heroku login
   ```

3. **Create App:**
   ```bash
   heroku create your-app-name
   ```

4. **Deploy:**
   ```bash
   git push heroku main
   ```

5. **Add Buildpacks** (for Tesseract):
   ```bash
   heroku buildpacks:add --index 1 heroku-community/apt
   ```
   
   Create `Aptfile`:
   ```
   tesseract-ocr
   ```

### 4. Docker Deployment

Create a `Dockerfile`:

```dockerfile
FROM python:3.11-slim

# Install system dependencies including Tesseract
RUN apt-get update && apt-get install -y \
    tesseract-ocr \
    libtesseract-dev \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["python", "app.py"]
```

Build and run:
```bash
docker build -t parcel-scanner .
docker run -p 5000:5000 parcel-scanner
```

### 5. GitHub Pages (Static Frontend Only)

For a static version that works with GitHub Pages, you would need to:
1. Convert the Flask backend to serverless functions (e.g., Vercel, Netlify Functions)
2. Or use a separate backend service

This is more complex and not recommended for this application.

## Environment Variables

You can set these environment variables:

- `PORT`: Port to run the server on (default: 5000)
- `FLASK_ENV`: Set to `production` for production mode
- `TESSERACT_CMD`: Path to Tesseract executable (auto-detected on most systems)

## Troubleshooting Deployment

### Tesseract Not Found

**On Render/Railway:**
- Add Tesseract to buildpacks or Dockerfile
- Use a Docker deployment with Tesseract pre-installed

**On Heroku:**
- Add `heroku-community/apt` buildpack
- Create `Aptfile` with `tesseract-ocr`

### Model Files Too Large

If model files are too large for Git:
- Use Git LFS: `git lfs track "*.pt"`
- Or download models on first run (Ultralytics does this automatically)

### Port Configuration

Some platforms require using `PORT` environment variable:

```python
import os
port = int(os.environ.get('PORT', 5000))
app.run(host='0.0.0.0', port=port)
```

Update `app.py` if needed for your platform.

## HTTPS/SSL

For camera access, browsers require HTTPS (except localhost). Most deployment platforms provide HTTPS automatically:
- Render: ✅ Automatic HTTPS
- Railway: ✅ Automatic HTTPS  
- Heroku: ✅ Automatic HTTPS

## Monitoring

Consider adding:
- Health check endpoint: `/health`
- Logging for production
- Error tracking (Sentry, etc.)

## Cost Estimates

- **Render**: Free tier available (750 hours/month)
- **Railway**: $5/month minimum
- **Heroku**: $7/month minimum (no free tier)
- **Docker on VPS**: Varies by provider
