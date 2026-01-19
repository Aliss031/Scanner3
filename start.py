#!/usr/bin/env python
"""
Startup script for Parcel Scanner application
Checks dependencies and starts the Flask server
"""
import sys
import subprocess
import os

def check_dependencies():
    """Check if required dependencies are installed"""
    required_packages = [
        'flask',
        'flask_cors',
        'cv2',
        'ultralytics',
        'pytesseract',
        'PIL'
    ]
    
    missing = []
    for package in required_packages:
        try:
            if package == 'cv2':
                __import__('cv2')
            elif package == 'PIL':
                __import__('PIL')
            else:
                __import__(package)
        except ImportError:
            missing.append(package)
    
    if missing:
        print("❌ Missing dependencies:")
        for pkg in missing:
            print(f"   - {pkg}")
        print("\nPlease install dependencies:")
        print("   pip install -r requirements.txt")
        return False
    
    print("✅ All dependencies installed")
    return True

def check_tesseract():
    """Check if Tesseract OCR is available"""
    try:
        import pytesseract
        pytesseract.get_tesseract_version()
        print("✅ Tesseract OCR found")
        return True
    except Exception as e:
        print(f"⚠️  Tesseract OCR not found: {e}")
        print("   Please install Tesseract OCR:")
        print("   Windows: https://github.com/UB-Mannheim/tesseract/wiki")
        print("   macOS: brew install tesseract")
        print("   Linux: sudo apt-get install tesseract-ocr")
        return False

def check_models():
    """Check if YOLO models are available"""
    models = ['yolo11n.pt', 'yolov8n.pt']
    found = [m for m in models if os.path.exists(m)]
    
    if found:
        print(f"✅ Found model: {found[0]}")
        return True
    else:
        print("⚠️  No model files found. Ultralytics will download automatically on first use.")
        return True  # Not critical, will download automatically

if __name__ == '__main__':
    print("🚀 Starting Parcel Scanner...")
    print("-" * 50)
    
    if not check_dependencies():
        sys.exit(1)
    
    check_tesseract()
    check_models()
    
    print("-" * 50)
    print("✅ Starting Flask server...")
    print("📱 Open http://localhost:5000 in your browser")
    print("-" * 50)
    
    # Start the Flask app
    from app import app
    app.run(debug=True, host='0.0.0.0', port=5000)
