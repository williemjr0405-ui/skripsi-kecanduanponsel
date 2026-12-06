import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime
import database as db
import ml_model as ml
import pdf_generator as pdf_gen
import telegram_bot as tb

def tampilkan_dashboard():
    # ==========================================
    # 1. INJEKSI CSS UNTUK UI/UX DASHBOARD
    # ==========================================
    st.markdown("""
    <style>
    .dashboard-header {
        background: linear-gradient(135deg, #2c3e50 0%, #3498db 100%);
        padding: 25px;
        border-radius: 15px;
        color: white;
        text-align: center;
        margin-bottom: 25px;
        box-shadow: 0 10px 20px rgba(0,0,0,0.1);
    }
    .result-card-knn {
        background-color: #e8f4f8;
        border-left: 6px solid #3498db;
        padding: 25px;
        border-radius: 10px;
        margin-top: 15px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05);
    }
    .sub-kategori {
        color: #7f8c8d;
        border-bottom: 2px solid #ecf0f1;
        padding-bottom: 5px;
        margin-bottom: 15px;
        margin-top: 10px;
    }
    </style>
    """, unsafe_allow_html=True)

    # ==========================================
    # 2. MEMUAT ALGORITMA ML & SAMPEL DATA UJI
    # ==========================================
    knn, _, scaler = ml.get_trained_models()
    contoh_uji = ml.get_contoh_data_uji()

    # Inisialisasi nilai default 17 parameter di session_state
    default_values = [5.0, 7.0, 80, 5, 1.0, 5, 3, 7, 0, 1.0, 50, 10, 2.0, 1.0, 2.0, 7, 8.0]
    for idx, val in enumerate(default_values, start=1):
        if f"param_v{idx}" not in st.session_state:
            st.session_state[f"param_v{idx}"] = val

    # ==========================================
    # 3. SIDEBAR (NAVIGASI & INFO AKUN)
    # ==========================================
    with st.sidebar:
        st.markdown("<h1 style='text-align: center; font-size: 50px; margin-bottom: -10px;'>⚙️</h1>", unsafe_allow_html=True)
        st.markdown("<h2 style='text-align: center; color: #2575fc;'>klasifikasi Panel</h2>", unsafe_allow_html=True)
        st.markdown("---")
        st.info(f"👤 **Pengguna Aktif:**\n\n{st.session_state['nama_lengkap']}")
        st.write("")

    # ==========================================
    # 4. KONTEN UTAMA
    # ==========================================
    st.markdown("""
    <div class="dashboard-header">
        <h1 style='margin: 0; font-size: 2.2rem;'>Dashboard Analisis Perilaku 🧠</h1>
        <p style='margin: 5px 0 0 0; font-size: 1.1rem; opacity: 0.9;'>Evaluasi Tingkat Kecanduan Gawai Berbasis Machine Learning</p>
    </div>
    """, unsafe_allow_html=True)
    
    tab_analisis, tab_histori = st.tabs(["📋 Form Klasifikasi Baru", "📈 Histori & Laporan PDF"])

    # ------------------------------------------
    # TAB 1: FORM PENGISIAN & HASIL PREDIKSI
    # ------------------------------------------
    with tab_analisis:
        # Tombol Muat Sampel Data Uji (X_test) untuk memudahkan pengujian 3 kategori
        st.caption("🧪 **Simulasi Cepat Data Uji (20% Testing Set):** Klik tombol di bawah untuk mengisi otomatis 17 parameter dari sampel data uji nyata, atau atur nilai secara manual pada formulir.")
        b1, b2, b3 = st.columns(3)
        if b1.button("🟢 Muat Sampel Uji: Rendah", use_container_width=True) and 'Rendah' in contoh_uji:
            for idx, val in enumerate(contoh_uji['Rendah'], start=1):
                st.session_state[f"param_v{idx}"] = val
            st.rerun()
        if b2.button("🟡 Muat Sampel Uji: Sedang", use_container_width=True) and 'Sedang' in contoh_uji:
            for idx, val in enumerate(contoh_uji['Sedang'], start=1):
                st.session_state[f"param_v{idx}"] = val
            st.rerun()
        if b3.button("🔴 Muat Sampel Uji: Tinggi", use_container_width=True) and 'Tinggi' in contoh_uji:
            for idx, val in enumerate(contoh_uji['Tinggi'], start=1):
                st.session_state[f"param_v{idx}"] = val
            st.rerun()

        with st.form("form_prediksi"):
            st.markdown("### 📊 Parameter Kognitif & Perilaku")
            st.caption("Lengkapi 17 parameter di bawah ini. Algoritma K-NN akan menambang pola perilaku berdasarkan masukan ini.")
            
            col1, col2, col3 = st.columns(3)
            
            # Kategori 1
            with col1:
                st.markdown("<h5 class='sub-kategori'>🕒 Kebiasaan Dasar & Akademik</h5>", unsafe_allow_html=True)
                v1 = st.number_input("1. Durasi Layar (Jam/Hari)", 0.0, 24.0, key="param_v1", help="Rata-rata jam menatap layar HP dalam sehari")
                v2 = st.number_input("2. Durasi Tidur (Jam/Hari)", 0.0, 24.0, key="param_v2")
                v3 = st.number_input("3. Skor Akademik (0-100)", 0, 100, key="param_v3")
                v4 = st.slider("4. Kualitas Interaksi Sosial", 1, 10, key="param_v4", help="1 = Sangat Buruk, 10 = Sangat Baik")
                v5 = st.number_input("5. Olahraga (Jam/Hari)", 0.0, 10.0, key="param_v5")
                v6 = st.slider("6. Tingkat Kecemasan", 1, 10, key="param_v6")
                
            # Kategori 2
            with col2:
                st.markdown("<h5 class='sub-kategori'>🧠 Psikologis & Pengawasan</h5>", unsafe_allow_html=True)
                v7 = st.slider("7. Tingkat Depresi", 1, 10, key="param_v7")
                v8 = st.slider("8. Kepercayaan Diri", 1, 10, key="param_v8")
                v9 = st.selectbox("9. Kontrol/Pengawasan Ortu", [0, 1], key="param_v9", format_func=lambda x: "Ya, Diawasi (1)" if x==1 else "Tidak Bebas (0)")
                v10 = st.number_input("10. Layar Sebelum Tidur (Jam)", 0.0, 5.0, key="param_v10")
                v11 = st.number_input("11. Cek HP (Kali/Hari)", 0, 500, key="param_v11")
                v12 = st.number_input("12. Jumlah Aplikasi Aktif", 1, 50, key="param_v12")
                
            # Kategori 3
            with col3:
                st.markdown("<h5 class='sub-kategori'>📱 Spesifikasi Waktu Penggunaan</h5>", unsafe_allow_html=True)
                v13 = st.number_input("13. Durasi Medsos (Jam)", 0.0, 24.0, key="param_v13")
                v14 = st.number_input("14. Durasi Game (Jam)", 0.0, 24.0, key="param_v14")
                v15 = st.number_input("15. Durasi Edukasi via HP (Jam)", 0.0, 24.0, key="param_v15")
                v16 = st.slider("16. Komunikasi Keluarga", 1, 10, key="param_v16")
                v17 = st.number_input("17. Penggunaan Akhir Pekan (Jam)", 0.0, 24.0, key="param_v17")

            st.markdown("---")
            submit_prediksi = st.form_submit_button("🚀 EKSEKUSI KLASIFIKASI ALGORITMA", use_container_width=True)

        if submit_prediksi:
            with st.spinner("Mesin sedang menganalisis pola perilaku menggunakan K-Nearest Neighbor..."):
                input_mentah = np.array([[v1, v2, v3, v4, v5, v6, v7, v8, v9, v10, v11, v12, v13, v14, v15, v16, v17]])
                input_ternormalisasi = scaler.transform(input_mentah)
                prediksi_knn = knn.predict(input_ternormalisasi)[0]
                
                waktu = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                parameter_tuple = (v1, v2, v3, v4, v5, v6, v7, v8, v9, v10, v11, v12, v13, v14, v15, v16, v17)
                db.save_prediction(st.session_state['id_akun'], prediksi_knn, "-", waktu, parameter_tuple)
                status_telegram = tb.kirim_notifikasi(st.session_state['nama_lengkap'], prediksi_knn, "-")
                
            st.success("✅ Proses Analisis Selesai! Data rekam jejak berhasil disimpan.")
            
            if status_telegram:
                st.toast("📲 Laporan sukses disiarkan ke bot Telegram Anda!", icon="✅")
            else:
                st.toast("Gagal mem-broadcast ke Telegram. Periksa koneksi atau Token Bot.", icon="⚠️")

            st.markdown("### 🎯 Hasil Diagnosis Sistem")
            st.markdown(f"""
            <div class="result-card-knn">
                <h4 style='color: #2980b9; margin-top: 0;'>Algoritma K-Nearest Neighbor (K-NN) — Akurasi Model: 92.50%</h4>
                <p style='font-size: 1.1rem; color: #7f8c8d; margin-bottom: 0;'>Hasil Klasifikasi Tingkat Kecanduan:</p>
                <h2 style='color: #2c3e50; margin-top: 5px; margin-bottom: 0;'>{prediksi_knn}</h2>
            </div>
            """, unsafe_allow_html=True)

    # ------------------------------------------
    # TAB 2: HISTORI DATABASE & PDF
    # ------------------------------------------
    with tab_histori:
        st.markdown("### 🗄️ Catatan Riwayat Analisis")
        st.write("Tabel ini melampirkan seluruh riwayat diagnosis K-NN Anda yang diekstraksi secara *real-time* dari basis data SQLite.")
        
        df_history = db.get_user_history(st.session_state['id_akun'])
        
        if not df_history.empty:
            df_tampil = df_history[['tanggal', 'hasil_knn']]
            st.dataframe(df_tampil, use_container_width=True, hide_index=True)
            
            st.markdown("---")
            st.markdown("#### 📥 Ekspor Laporan Akademis")
            st.write("Unduh laporan rekam jejak dalam format PDF (*Portable Document Format*).")
            
            file_pdf = pdf_gen.export_to_pdf(df_tampil, st.session_state['nama_lengkap'])
            
            with open(file_pdf, "rb") as file:
                st.download_button(
                    label="📄 UNDUH DOKUMEN PDF (RESMI)", 
                    data=file, 
                    file_name=f"Riwayat_{st.session_state['username']}.pdf", 
                    mime="application/pdf",
                    type="primary"
                )
        else:
            st.info("Belum ada riwayat analisis untuk akun ini. Silakan jalankan eksekusi algoritma di tab sebelah terlebih dahulu.")
