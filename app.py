import streamlit as st
import numpy as np
import pandas as pd
import cv2
from PIL import Image
from utils.image_processing import analyze_image
from utils.classification import classify_ripeness
from utils.visualization import (
    plot_rgb_histogram, plot_hsv_histogram, plot_gray_histogram,
    plot_color_distribution, plot_channel_comparison
)

st.set_page_config(page_title="OrangeCheck | Analisis Jeruk", page_icon="🍊", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@600;700;800&display=swap');
:root{--ink:#20352b;--muted:#718076;--green:#2f6b4f;--line:#e7eee7}
html,body,[class*="css"]{font-family:'DM Sans',sans-serif}
.stApp{background:linear-gradient(180deg,#fffaf2 0%,#fff 45%,#f7faf6 100%);color:var(--ink)}
.block-container{max-width:1250px;padding-top:2rem;padding-bottom:4rem}
#MainMenu,footer,header{visibility:hidden}
.hero{background:linear-gradient(115deg,#214b38,#47865d);padding:2.1rem 2.4rem;border-radius:25px;color:#fff;margin-bottom:1.2rem;box-shadow:0 14px 34px #214b381c}
.hero h1{font-family:Manrope,sans-serif;color:white;font-size:2.35rem;margin:0 0 .5rem;font-weight:800}
.hero p{color:#e6f0e7;margin:0;font-size:1rem}
.eyebrow{color:#d5ebd8;font-size:.76rem;font-weight:800;letter-spacing:2px;text-transform:uppercase;margin-bottom:.65rem}
.info{background:#eff5ee;border:1px solid #dce9dc;border-left:4px solid #79a77d;border-radius:13px;padding:1rem 1.2rem;color:#47604d;margin:1rem 0}
.section{font-family:Manrope,sans-serif;font-size:1.35rem;font-weight:800;color:#20352b;margin:1.55rem 0 .3rem}
.sub{color:#718076;font-size:.91rem;margin-bottom:1rem}
.card{background:white;border:1px solid var(--line);border-radius:17px;padding:1rem 1.15rem;box-shadow:0 7px 22px #20352b09}
div[data-testid="stFileUploader"]{background:#fff;border:1.5px dashed #b9cdbb;border-radius:15px;padding:1rem}
div[data-testid="stFileUploader"] button{background:#2f6b4f;color:white;border:0;border-radius:9px}
.metric{background:white;border:1px solid var(--line);border-radius:14px;padding:.9rem 1rem}
.metric small{color:#7b897f;font-weight:700}
.metric strong{display:block;color:#2f6b4f;font-size:1.3rem;margin-top:.25rem}
.stTabs [data-baseweb="tab-list"]{gap:7px}
.stTabs [data-baseweb="tab"]{border-radius:9px 9px 0 0}
.footer{text-align:center;color:#8a968c;font-size:.78rem;margin-top:2rem}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
 <div class="eyebrow">Computer Vision • Digital Image Processing</div>
 <h1>🍊 OrangeCheck — Analisis Kualitas Buah Jeruk</h1>
 <p>Pengolahan citra digital dan analisis lengkap kanal RGB, HSV, serta histogram warna.</p>
</div>
<div class="info"><b>Ruang lingkup:</b> sistem memperkirakan kematangan berdasarkan warna pada seluruh foto yang diunggah.
Latar belakang dan pencahayaan dapat memengaruhi hasil. Untuk analisis paling baik, gunakan foto satu jeruk dengan latar sederhana.</div>
""", unsafe_allow_html=True)

st.markdown('<div class="section">01 · Masukkan citra jeruk</div><div class="sub">Unggah gambar JPG, JPEG, atau PNG. Sistem akan menjalankan tahapan pengolahan citra setelah gambar dipilih.</div>', unsafe_allow_html=True)
file = st.file_uploader("Upload foto buah jeruk", type=["jpg","jpeg","png"])

if file:
    try:
        pil = Image.open(file).convert("RGB")
        rgb = np.array(pil)
        result = analyze_image(rgb)

        st.markdown('<div class="section">02 · Hasil preprocessing dan pengolahan citra</div><div class="sub">Perbandingan citra asli, resize, blur, grayscale, deteksi tepi, dan kanal warna.</div>', unsafe_allow_html=True)
        p1,p2,p3 = st.columns(3)
        with p1:
            st.markdown("**Citra asli (RGB)**")
            st.image(rgb, use_container_width=True)
        with p2:
            st.markdown("**Citra grayscale**")
            st.image(result["gray"], clamp=True, channels="GRAY", use_container_width=True)
        with p3:
            st.markdown("**Deteksi tepi (Canny)**")
            st.image(result["edges"], clamp=True, channels="GRAY", use_container_width=True)

        p4,p5,p6 = st.columns(3)
        with p4:
            st.markdown("**Red channel**")
            st.image(result["red"], clamp=True, channels="GRAY", use_container_width=True)
        with p5:
            st.markdown("**Green channel**")
            st.image(result["green"], clamp=True, channels="GRAY", use_container_width=True)
        with p6:
            st.markdown("**Blue channel**")
            st.image(result["blue"], clamp=True, channels="GRAY", use_container_width=True)

        st.markdown('<div class="section">03 · Analisis statistik RGB dan HSV</div><div class="sub">Nilai rata-rata, minimum, maksimum, dan standar deviasi setiap kanal.</div>', unsafe_allow_html=True)
        rgb_stats = result["rgb_stats"]
        hsv_stats = result["hsv_stats"]
        a,b = st.columns(2)
        with a:
            st.markdown("#### Ruang warna RGB")
            st.dataframe(pd.DataFrame(rgb_stats, index=["R","G","B"]).round(2), use_container_width=True)
            st.caption("RGB terdiri dari kanal Red (merah), Green (hijau), dan Blue (biru), masing-masing bernilai 0–255.")
        with b:
            st.markdown("#### Ruang warna HSV")
            st.dataframe(pd.DataFrame(hsv_stats, index=["H","S","V"]).round(2), use_container_width=True)
            st.caption("OpenCV: Hue 0–179, Saturation 0–255, Value 0–255.")

        st.markdown('<div class="section">04 · Histogram intensitas warna</div><div class="sub">Histogram menunjukkan distribusi jumlah piksel pada setiap tingkat intensitas/rona. Seluruh kanal ditampilkan, bukan hanya satu grafik.</div>', unsafe_allow_html=True)
        t1,t2,t3,t4 = st.tabs(["Histogram RGB","Histogram HSV","Histogram grayscale","Perbandingan kanal"])
        with t1:
            st.pyplot(plot_rgb_histogram(rgb), clear_figure=True, use_container_width=True)
            st.write("**Interpretasi:** puncak pada kanal R, G, atau B menunjukkan tingkat intensitas yang paling banyak muncul pada citra.")
        with t2:
            st.pyplot(plot_hsv_histogram(result["hsv"]), clear_figure=True, use_container_width=True)
            st.write("**Interpretasi:** Hue menunjukkan sebaran rona, Saturation menunjukkan tingkat kejenuhan warna, dan Value menunjukkan kecerahan.")
        with t3:
            st.pyplot(plot_gray_histogram(result["gray"]), clear_figure=True, use_container_width=True)
            st.write("Histogram grayscale memperlihatkan sebaran intensitas terang dan gelap pada citra.")
        with t4:
            st.pyplot(plot_channel_comparison(rgb), clear_figure=True, use_container_width=True)

        st.markdown('<div class="section">05 · Analisis proporsi warna kulit</div><div class="sub">Estimasi proporsi kelompok warna berdasarkan rentang Hue dan batas Saturation/Value awal.</div>', unsafe_allow_html=True)
        ratios = result["ratios"]
        c1,c2,c3 = st.columns(3)
        for col, label, key in [(c1,"Hijau","green"),(c2,"Kuning","yellow"),(c3,"Oranye","orange")]:
            with col:
                st.markdown(f'<div class="metric"><small>PROPORSI {label.upper()}</small><strong>{ratios[key]*100:.2f}%</strong></div>', unsafe_allow_html=True)
        st.pyplot(plot_color_distribution(ratios), clear_figure=True, use_container_width=True)

        category, explanation = classify_ripeness(ratios["green"], ratios["yellow"], ratios["orange"])
        st.markdown('<div class="section">06 · Hasil klasifikasi kematangan</div>', unsafe_allow_html=True)
        icon = "🟢" if category=="Belum matang" else ("🟡" if category=="Setengah matang" else "🟠")
        st.markdown(f'<div class="card"><div style="color:#829086;font-size:.75rem;font-weight:800;letter-spacing:1px">ESTIMASI KATEGORI</div><div style="font-size:2rem;color:#2f6b4f;font-weight:800;margin:.25rem 0">{icon} {category}</div><div style="color:#65766a">{explanation}</div></div>', unsafe_allow_html=True)
        st.warning("Klasifikasi ini menggunakan aturan warna awal (rule-based), bukan model machine learning. Ambang warna perlu dikalibrasi menggunakan foto jeruk berlabel dan kondisi pengambilan gambar yang terkontrol.")

        st.markdown('<div class="section">07 · Ringkasan proses pengolahan citra</div>', unsafe_allow_html=True)
        st.markdown("""
        1. **Akuisisi citra:** membaca foto yang diunggah pengguna.
        2. **Konversi ruang warna:** citra RGB dikonversi menjadi HSV.
        3. **Preprocessing:** citra diubah ke grayscale, Gaussian blur diterapkan, dan tepi dideteksi dengan Canny untuk membantu pengamatan struktur.
        4. **Ekstraksi fitur warna:** menghitung statistik kanal RGB dan HSV serta histogram masing-masing kanal.
        5. **Segmentasi warna sederhana:** piksel dikelompokkan ke rentang hijau, kuning, dan oranye berdasarkan Hue, Saturation, dan Value.
        6. **Klasifikasi:** proporsi warna digunakan untuk memperkirakan kategori belum matang, setengah matang, atau matang.

        **Catatan metodologis:** pada versi ini, perhitungan warna dilakukan pada seluruh area foto, belum menggunakan segmentasi objek jeruk otomatis. Karena itu latar belakang dapat ikut memengaruhi hasil.
        """)
        # Export numerical analysis as CSV
        rows=[]
        for space, stats in [("RGB",rgb_stats),("HSV",hsv_stats)]:
            for channel, values in stats.items():
                rows.append({"Ruang warna":space,"Kanal":channel,**values})
        for name,val in ratios.items():
            rows.append({"Ruang warna":"Proporsi warna","Kanal":name,"mean":val*100})
        csv = pd.DataFrame(rows).to_csv(index=False).encode("utf-8")
        st.download_button("⬇️ Unduh ringkasan statistik (CSV)", csv, "hasil_analisis_jeruk.csv", "text/csv")
    except Exception as e:
        st.error(f"Gambar gagal dianalisis: {e}")
else:
    st.markdown('<div class="card" style="margin-top:1rem"><b>Yang akan ditampilkan setelah foto diunggah</b><br><br>✓ Citra asli, grayscale, deteksi tepi, dan kanal R/G/B<br>✓ Statistik RGB dan HSV lengkap<br>✓ Histogram R, G, B, H, S, V, serta grayscale<br>✓ Distribusi proporsi warna hijau, kuning, dan oranye<br>✓ Estimasi kategori kematangan dan ringkasan tahapan pengolahan citra</div>', unsafe_allow_html=True)

st.markdown('<div class="footer">CitrusCheck • Identifikasi Kualitas Buah Jeruk dengan RGB dan HSV</div>', unsafe_allow_html=True)
