import streamlit as st
import database as db
from dashboard import tampilkan_dashboard
from kinerja_algoritma import tampilkan_halaman_kinerja

st.set_page_config(page_title="Deteksi Kecanduan HP", layout="wide")

# Pastikan tabel SQLite dan akun default ID=1 tersedia otomatis di server Cloud
db.init_db()

st.sidebar.markdown("<h1 style='text-align: center; font-size: 50px; margin-bottom: -10px;'>⚙️</h1>", unsafe_allow_html=True)
st.sidebar.markdown("<h2 style='text-align: center; color: #2575fc;'>klasifikasi Panel</h2>", unsafe_allow_html=True)
st.sidebar.divider()

menu = st.sidebar.radio(
    "📍 Navigasi Sistem",
    ["Dashboard Klasifikasi", "Kinerja & Logika Algoritma"]
)

if menu == "Dashboard Klasifikasi":
    tampilkan_dashboard()
elif menu == "Kinerja & Logika Algoritma":
    tampilkan_halaman_kinerja()
