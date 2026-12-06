import streamlit as st
import database as db
from dashboard import tampilkan_dashboard
from kinerja_algoritma import tampilkan_halaman_kinerja

# Konfigurasi halaman wajib diletakkan di baris paling atas
st.set_page_config(page_title="Deteksi Kecanduan HP", layout="wide")

# Pastikan database & akun default tersedia otomatis saat deploy di cloud
db.init_db()

# ==========================================
# SIDEBAR NAVIGASI (TANPA LOGIN / LOGOUT)
# ==========================================
st.sidebar.markdown("<h1 style='text-align: center; font-size: 48px; margin-bottom: -10px;'>📱</h1>", unsafe_allow_html=True)
st.sidebar.markdown("<h2 style='text-align: center; color: #2575fc;'>Panel Navigasi</h2>", unsafe_allow_html=True)
st.sidebar.divider()

menu = st.sidebar.radio(
    "📍 Pilih Halaman",
    ["Dashboard Klasifikasi", "Kinerja & Logika Algoritma"]
)

# Routing halaman langsung tanpa autentikasi
if menu == "Dashboard Klasifikasi":
    tampilkan_dashboard()
elif menu == "Kinerja & Logika Algoritma":
    tampilkan_halaman_kinerja()