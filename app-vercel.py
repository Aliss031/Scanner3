"""
Vercel-compatible version using EasyOCR instead of Tesseract
This version works on serverless platforms without system dependencies
"""
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import cv2
import numpy as np
from ultralytics import YOLO
import easyocr
from PIL import Image
import base64
import os

app = Flask(__name__)
CORS(app)

# Initialize EasyOCR reader (lazy loading)
reader = None

def get_ocr_reader():
    """Lazy load EasyOCR reader"""
    global reader
    if reader is None:
        print("Initializing EasyOCR reader...")
        reader = easyocr.Reader(['en'], gpu=False)
    return reader

# Initialize YOLO model
model_path = 'yolo11n.pt'
if not os.path.exists(model_path):
    model_path = 'yolov8n.pt'

try:
    model = YOLO(model_path)
    print(f"Loaded YOLO model: {model_path}")
except Exception as e:
    print(f"Error loading YOLO model: {e}")
    model = None

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'model_loaded': model is not None,
        'ocr_available': True  # EasyOCR is always available
    })

@app.route('/api/detect', methods=['POST'])
def detect_parcels():
    try:
        data = request.json
        image_data = data.get('image')
        
        # Remove data URL prefix if present
        if ',' in image_data:
            image_data = image_data.split(',')[1]
        
        # Decode base64 image
        image_bytes = base64.b64decode(image_data)
        nparr = np.frombuffer(image_bytes, np.uint8)
        image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        
        if image is None:
            return jsonify({'error': 'Failed to decode image'}), 400
        
        # Get selection area if provided
        selection = data.get('selection', None)
        
        # Crop image to selection area if provided
        if selection:
            x1, y1, x2, y2 = selection['x1'], selection['y1'], selection['x2'], selection['y2']
            x1, y1 = max(0, int(x1)), max(0, int(y1))
            x2, y2 = min(image.shape[1], int(x2)), min(image.shape[0], int(y2))
            image = image[y1:y2, x1:x2]
        
        if model is None:
            return jsonify({'error': 'YOLO model not loaded'}), 500
        
        # Run YOLO detection
        results = model(image)
        
        detections = []
        extracted_texts = []
        
        for result in results:
            boxes = result.boxes
            for box in boxes:
                # Get bounding box coordinates
                x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
                confidence = float(box.conf[0].cpu().numpy())
                class_id = int(box.cls[0].cpu().numpy())
                
                # Crop the detected parcel area
                x1_int, y1_int = int(x1), int(y1)
                x2_int, y2_int = int(x2), int(y2)
                parcel_crop = image[y1_int:y2_int, x1_int:x2_int]
                
                # Extract text using EasyOCR
                text = extract_text(parcel_crop)
                
                detections.append({
                    'bbox': [float(x1), float(y1), float(x2), float(y2)],
                    'confidence': confidence,
                    'class': class_id,
                    'text': text
                })
                
                if text.strip():
                    extracted_texts.append(text)
        
        return jsonify({
            'detections': detections,
            'extracted_texts': extracted_texts,
            'count': len(detections)
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

def extract_text(image):
    """Extract text from image using EasyOCR"""
    try:
        ocr_reader = get_ocr_reader()
        
        # EasyOCR works with BGR images directly
        results = ocr_reader.readtext(image)
        
        # Combine all detected text
        text = ' '.join([result[1] for result in results])
        
        return text.strip()
    except Exception as e:
        print(f"OCR Error: {e}")
        return ""

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_ENV') != 'production'
    app.run(debug=debug, host='0.0.0.0', port=port)
