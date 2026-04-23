import base64
import io
import cv2
import numpy as np
from flask import Flask, render_template, request, jsonify
from PIL import Image
from ultralytics import YOLO

app = Flask(__name__)

# --- LOAD MODEL ---
# Pastikan file infernoguard_best.pt sudah diupload sejajar dengan app.py
try:
    model = YOLO("infernoguard_best.pt")
    print("✅ InfernoGuard AI Loaded Successfully!")
except Exception as e:
    print(f"❌ Error loading model: {e}")
    model = None

# --- CONFIG ---
# Warna Bounding Box (Format BGR untuk OpenCV)
COLORS = {
    'smoke': (192, 192, 192), # Silver/Grey
    'fire': (0, 0, 255)       # Red
}

def process_detection(image_bytes):
    # 1. Convert Image
    image = Image.open(io.BytesIO(image_bytes))
    if image.mode != "RGB":
        image = image.convert("RGB")
    
    # Resize jika gambar terlalu besar (Optimasi Kecepatan)
    if image.width > 1280:
        ratio = 1280 / image.width
        new_height = int(image.height * ratio)
        image = image.resize((1280, new_height))

    img_np = np.array(image)
    img_cv2 = cv2.cvtColor(img_np, cv2.COLOR_RGB2BGR)

    # 2. Inference
    # conf=0.35 (Agar tidak terlalu sensitif/salah baca)
    results = model(img_cv2, conf=0.35, iou=0.45)
    
    # 3. Custom Plotting & Logic
    status = "SAFE"
    detected_classes = []
    
    for box in results[0].boxes:
        x1, y1, x2, y2 = map(int, box.xyxy[0])
        conf = float(box.conf[0])
        cls_id = int(box.cls[0])
        name = model.names[cls_id]
        detected_classes.append(name)
        
        # Tentukan Warna
        color = COLORS.get(name, (0, 255, 0))
        
        # Gambar Kotak
        cv2.rectangle(img_cv2, (x1, y1), (x2, y2), color, 3)
        
        # Gambar Label Background
        label = f"{name.upper()} {conf:.0%}"
        t_size = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2)[0]
        cv2.rectangle(img_cv2, (x1, y1), (x1 + t_size[0] + 10, y1 - t_size[1] - 10), color, -1)
        
        # Tulis Teks
        # Jika Fire teks putih, Smoke teks hitam biar kontras
        txt_color = (255, 255, 255) if name == 'fire' else (0, 0, 0)
        cv2.putText(img_cv2, label, (x1 + 5, y1 - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.6, txt_color, 2)

    # 4. Tentukan Status Akhir
    unique_classes = set(detected_classes)
    if 'fire' in unique_classes:
        status = "DANGER_FIRE"
    elif 'smoke' in unique_classes:
        status = "WARNING_SMOKE"

    # 5. Encode ke Base64
    img_rgb = cv2.cvtColor(img_cv2, cv2.COLOR_BGR2RGB)
    img_pil = Image.fromarray(img_rgb)
    buff = io.BytesIO()
    img_pil.save(buff, format="JPEG", quality=85) # Quality 85 biar ringan
    img_str = base64.b64encode(buff.getvalue()).decode("utf-8")
    
    return img_str, status, list(unique_classes)

# --- ROUTES ---
@app.route('/')
def home(): return render_template('index.html', page='home')

@app.route('/about')
def about(): return render_template('about.html', page='about')

@app.route('/detect')
def detect(): return render_template('detect.html', page='detect')

@app.route('/author')
def author(): return render_template('author.html', page='author')

@app.route('/predict_api', methods=['POST'])
def predict_api():
    if not model: return jsonify({'error': 'Model loading...'}), 500
    if 'file' not in request.files: return jsonify({'error': 'No file'}), 400
    
    try:
        file = request.files['file']
        img_str, status, classes = process_detection(file.read())
        return jsonify({
            'image': img_str,
            'status': status,
            'classes': classes
        })
    except Exception as e:
        print(e)
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=7860)