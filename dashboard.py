import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime
import database as db
import ml_model as ml
import pdf_generator as pdf_gen

try:
    import telegram_bot as tb
    HAS_TELEGRAM = True
except ImportError:
    HAS_TELEGRAM = False

def tampilkan_dashboard():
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
        padding: 20px;
        border-radius: 10px;
        margin-top: 15px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05);
    }
    .result-card-nb {
        background-color: #fcf3cf;
        border-left: 6px solid #f39c12;
        padding: 20px;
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

    knn, nb, scaler = ml.get_trained_models()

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
        with st.form("form_prediksi"):
            st.markdown("### 📊 Parameter Kognitif & Perilaku")
            st.caption("Lengkapi 17 parameter di bawah ini. Algoritma akan menambang pola perilaku berdasarkan masukan Anda.")

            nama_pengguna = st.text_input("Nama / Inisial Anda (Opsional, untuk cetak laporan PDF)", value="Pengguna Umum")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.markdown("<h5 class='sub-kategori'>🕒 Kebiasaan Dasar & Akademik</h5>", unsafe_allow_html=True)
                v1 = st.number_input("1. Durasi Layar (Jam/Hari)", 0.0, 24.0, 5.0, help="Rata-rata jam menatap layar HP dalam sehari")
                v2 = st.number_input("2. Durasi Tidur (Jam/Hari)", 0.0, 24.0, 7.0)
                v3 = st.number_input("3. Skor Akademik (0-100)", 0, 100, 80)
                v4 = st.slider("4. Kualitas Interaksi Sosial", 1, 10, 5, help="1 = Sangat Buruk, 10 = Sangat Baik")
                v5 = st.number_input("5. Olahraga (Jam/Hari)", 0.0, 10.0, 1.0)
                v6 = st.slider("6. Tingkat Kecemasan", 1, 10, 5)

            with col2:
                st.markdown("<h5 class='sub-kategori'>🧠 Psikologis & Pengawasan</h5>", unsafe_allow_html=True)
                v7 = st.slider("7. Tingkat Depresi", 1, 10, 3)
                v8 = st.slider("8. Kepercayaan Diri", 1, 10, 7)
                v9 = st.selectbox("9. Kontrol/Pengawasan Ortu", [0, 1], format_func=lambda x: "Ya, Diawasi (1)" if x == 1 else "Tidak Bebas (0)")
                v10 = st.number_input("10. Layar Sebelum Tidur (Jam)", 0.0, 5.0, 1.0)
                v11 = st.number_input("11. Cek HP (Kali/Hari)", 0, 500, 50)
                v12 = st.number_input("12. Jumlah Aplikasi Aktif", 1, 50, 10)

            with col3:
                st.markdown("<h5 class='sub-kategori'>📱 Spesifikasi Waktu Penggunaan</h5>", unsafe_allow_html=True)
                v13 = st.number_input("13. Durasi Medsos (Jam)", 0.0, 24.0, 2.0)
                v14 = st.number_input("14. Durasi Game (Jam)", 0.0, 24.0, 1.0)
                v15 = st.number_input("15. Durasi Edukasi via HP (Jam)", 0.0, 24.0, 2.0)
                v16 = st.slider("16. Komunikasi Keluarga", 1, 10, 7)
                v17 = st.number_input("17. Penggunaan Akhir Pekan (Jam)", 0.0, 24.0, 8.0)

            st.markdown("---")
            submit_prediksi = st.form_submit_button("🚀 EKSEKUSI KLASIFIKASI ALGORITMA", use_container_width=True)

        if submit_prediksi:
            st.session_state['nama_aktif'] = nama_pengguna.strip() if nama_pengguna.strip() else "Pengguna Umum"

            with st.spinner("Mesin sedang mengekstraksi data dengan K-NN dan Naive Bayes..."):
                input_mentah = np.array([[v1, v2, v3, v4, v5, v6, v7, v8, v9, v10, v11, v12, v13, v14, v15, v16, v17]])
                input_ternormalisasi = scaler.transform(input_mentah)

                prediksi_knn = knn.predict(input_ternormalisasi)[0]
                prediksi_nb = nb.predict(input_ternormalisasi)[0]

                waktu = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                parameter_tuple = (v1, v2, v3, v4, v5, v6, v7, v8, v9, v10, v11, v12, v13, v14, v15, v16, v17)
                db.save_prediction(prediksi_knn, prediksi_nb, waktu, parameter_tuple)

                status_telegram = False
                if HAS_TELEGRAM:
                    try:
                        status_telegram = tb.kirim_notifikasi(st.session_state['nama_aktif'], prediksi_knn, prediksi_nb)
                    except Exception:
                        status_telegram = False

            st.success("✅ Proses Knowledge Discovery (KDD) Selesai! Data rekam jejak diamankan.")

            if HAS_TELEGRAM:
                if status_telegram:
                    st.toast("📲 Laporan sukses disiarkan ke bot Telegram!", icon="✅")
                else:
                    st.toast("Notifikasi Telegram dilewati (periksa koneksi/token).", icon="⚠️")

            st.markdown("### 🎯 Hasil Diagnosis Sistem")
            h1, h2 = st.columns(2)

            with h1:
                st.markdown(f"""
                <div class="result-card-knn">
                    <h4 style='color: #2980b9; margin-top: 0;'>K-Nearest Neighbor (K-NN)</h4>
                    <p style='font-size: 1.1rem; color: #7f8c8d; margin-bottom: 0;'>Klasifikasi Tingkat Kecanduan:</p>
                    <h2 style='color: #2c3e50; margin-top: 5px;'>{prediksi_knn}</h2>
                </div>
                """, unsafe_allow_html=True)

            with h2:
                st.markdown(f"""
                <div class="result-card-nb">
                    <h4 style='color: #d35400; margin-top: 0;'>Naive Bayes Classifier</h4>
                    <p style='font-size: 1.1rem; color: #7f8c8d; margin-bottom: 0;'>Klasifikasi Tingkat Kecanduan:</p>
                    <h2 style='color: #2c3e50; margin-top: 5px;'>{prediksi_nb}</h2>
                </div>
                """, unsafe_allow_html=True)

    # ------------------------------------------
    # TAB 2: HISTORI DATABASE & PDF
    # ------------------------------------------
    with tab_histori:
        st.markdown("### 🗄️ Catatan Riwayat Analisis")
        st.write("Tabel ini melampirkan seluruh riwayat diagnosis yang tersimpan di dalam database SQLite.")

        df_history = db.get_user_history()

        if not df_history.empty:
            st.dataframe(df_history, use_container_width=True, hide_index=True)

            st.markdown("---")
            st.markdown("#### 📥 Ekspor Laporan Akademis")
            st.write("Unduh laporan rekam jejak dalam format PDF (*Portable Document Format*).")

            nama_cetak = st.session_state.get('nama_aktif', 'Pengguna Umum')
            file_pdf = pdf_gen.export_to_pdf(df_history, nama_cetak)

            with open(file_pdf, "rb") as file:
                st.download_button(
                    label="📄 UNDUH DOKUMEN PDF (RESMI)",
                    data=file,
                    file_name="Riwayat_Diagnosis_Kecanduan_HP.pdf",
                    mime="application/pdf",
                    type="primary"
                )
        else:
            st.info("Belum ada riwayat analisis. Silakan jalankan eksekusi algoritma di tab sebelah terlebih dahulu.")