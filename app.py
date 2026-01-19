from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import cv2
import numpy as np
from ultralytics import YOLO
import pytesseract
from PIL import Image
import base64
import io
import os
import platform

app = Flask(__name__)
CORS(app)

# Configure Tesseract path for Windows
if platform.system() == 'Windows':
    # Common Tesseract installation paths on Windows
    tesseract_paths = [
        r'C:\Program Files\Tesseract-OCR\tesseract.exe',
        r'C:\Program Files (x86)\Tesseract-OCR\tesseract.exe',
    ]
    for path in tesseract_paths:
        if os.path.exists(path):
            pytesseract.pytesseract.tesseract_cmd = path
            break

# Initialize YOLO model
model_path = 'yolo11n.pt'  # Try yolo11n first, fallback to yolov8n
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
    """Health check endpoint for deployment platforms"""
    return jsonify({
        'status': 'healthy',
        'model_loaded': model is not None,
        'tesseract_available': check_tesseract_available()
    })

def check_tesseract_available():
    """Check if Tesseract is available"""
    try:
        pytesseract.get_tesseract_version()
        return True
    except:
        return False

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
                
                # Extract text using OCR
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
    """Extract text from image using Tesseract OCR"""
    try:
        # Convert BGR to RGB
        if len(image.shape) == 3:
            image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        else:
            image_rgb = image
        
        # Preprocess image for better OCR
        gray = cv2.cvtColor(image_rgb, cv2.COLOR_RGB2GRAY) if len(image_rgb.shape) == 3 else image_rgb
        
        # Apply thresholding
        _, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        
        # Use Tesseract OCR
        pil_image = Image.fromarray(thresh)
        text = pytesseract.image_to_string(pil_image, config='--psm 6')
        
        return text.strip()
    except Exception as e:
        print(f"OCR Error: {e}")
        return ""

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_ENV') != 'production'
    app.run(debug=debug, host='0.0.0.0', port=port)
