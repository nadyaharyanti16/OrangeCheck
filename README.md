# CitrusCheck — Analisis Jeruk RGB dan HSV

Jalankan:
```bash
pip install -r requirements.txt
python -m streamlit run app.py
```

Aplikasi menampilkan preprocessing grayscale, Gaussian blur (dipakai sebelum Canny), deteksi tepi, kanal R/G/B, statistik RGB dan HSV, histogram RGB/HSV/grayscale, distribusi warna, dan klasifikasi rule-based.

Catatan: seluruh foto dianalisis; segmentasi objek jeruk otomatis belum diterapkan. Ambang warna awal perlu dikalibrasi menggunakan dataset foto jeruk berlabel.
