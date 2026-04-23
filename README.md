# InfernoGuard AI

![InfernoGuard](https://img.shields.io/badge/AI-InfernoGuard-red?style=for-the-badge) ![Python](https://img.shields.io/badge/Python-Flask-green?style=for-the-badge) ![YOLOv8](https://img.shields.io/badge/Model-YOLOv8-blue?style=for-the-badge)

**InfernoGuard AI** adalah aplikasi canggih berbasis *Computer Vision* yang ditujukan untuk keselamatan dan keamanan secara proaktif. Mesin ini didukung oleh model pendeteksi obyek (Object Detection) termutakhir dari ekosistem **YOLOv8** dan diatur untuk mendeteksi secara sensitif dan membedakan elemen dari **Asap (*Smoke*)** dan **Api (*Fire*)**.

## 🚀 Live Demo
Sistem InfernoGuard kami dapat dites langsung melalui deployment Hugging Face Space di tautan ini:  
👉 **[InfernoGuard AI di Hugging Face Space](https://mariouskono-inferno-guard.hf.space/)**

## 🎯 Fitur Utama
- **Deteksi Api & Asap Akurat**: Mengidentifikasi titik api dan pekatnya asap berkat deteksi visual YOLO.
- **Pewarnaan Segmental & Visual Box**: Menampilkan kotak deteksi berwarna merah untuk menandai Api (Fire) dan abu-abu (Silver/Grey) untuk menandari Asap (Smoke). 
- **Penilaian Bahaya**: Secara otomatis memberikan *feedback status* berbahaya (DANGER_FIRE atau WARNING_SMOKE).
- **Tema Gelap Estetis**: Antarmuka responsif elegan berwarna kemerahan-gelap yang sesuai dengan tema kebakaran/bencana, dibangun dengan basis framework front-end moderen. 

## 🛠️ Stack Teknologi Terkait
- **Backend:** Python + Flask
- **Artificial Intelligence Framework:** Ultralytics (YOLO)
- **Frontend:** Google Fonts (Chakra Petch), HTML5, Tailwind CSS
- **Library Modifikasi Gambar:** OpenCV dan Pillow (PIL)

## 💻 Cara Penggunaan di Lokal
Berikut ini cara mengeksekusi mesin InfernoGuard di dalam komputer lokal:

1. **Unduh Repositori (Clone)**:
   ```bash
   git clone https://github.com/mariouskono/infernoguard.git
   cd infernoguard
   ```

2. **Gunakan Lingkungan Isolasi Python (Virtual Environment)**:
   ```bash
   python -m venv env
   # Bagi pengguna Windows:
   env\Scripts\activate
   # Bagi pengguna Mac/Linux:
   source env/bin/activate
   ```

3. **Install Komponen Terkait (Dependencies)**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Jalankan Aplikasi Web**:
   Server dan skrip AI akan dinyalakan secara bersamaan ketika Anda menjalankan:
   ```bash
   python app.py
   ```

5. **Akses melalui URL Web Browser**:
   Buka peramban jaringan (Chrome/Edge), lalu akses alamat `http://127.0.0.1:7860/` atau `http://localhost:7860/`.

## 🧑‍💻 Author
**Bertnardo Mario Uskono**  
*Email:* bertnardouskono@gmail.com  
*GitHub:* [mariouskono](https://github.com/mariouskono)
