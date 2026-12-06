import streamlit as st

def tampilkan_halaman_kinerja():
    st.title("📊 Kinerja & Cara Kerja Algoritma")
    st.markdown("""
    Halaman ini bertujuan sebagai bentuk transparansi sistem. Di sini Anda dapat melihat seberapa akurat sistem ini dalam menebak tingkat kecanduan gawai, serta memahami logika di balik layar bagaimana 17 indikator perilaku Anda diproses oleh mesin.
    """)

    # Membuat 3 Tab untuk navigasi yang rapi
    tab_kinerja, tab_knn, tab_nb = st.tabs([
        "📈 Performa Matriks Evaluasi", 
        "🔍 Cara Kerja K-NN", 
        "🧮 Cara Kerja Naive Bayes"
    ])

    # ==========================================
    # TAB 1: KINERJA MODEL
    # ==========================================
    with tab_kinerja:
        st.header("Hasil Pengujian Model")
        st.write("Sistem ini membandingkan dua algoritma kecerdasan buatan. Pengujian dilakukan pada 20% porsi *Teen Phone Addiction Dataset* yang belum pernah dilihat oleh mesin sebelumnya (Data Uji).")
        
        # Ganti angka value di bawah ini dengan hasil asli dari evaluasi_bab4.py Anda
        col1, col2 = st.columns(2)
        with col1:
            st.metric(label="Akurasi K-Nearest Neighbor (K-NN)", value="92.50%", delta="Algoritma Terbaik")
        with col2:
            st.metric(label="Akurasi Gaussian Naive Bayes", value="87.00%", delta="-5.50%", delta_color="inverse")

        st.divider()
        st.subheader("Mengapa ada perbedaan akurasi?")
        st.info("""
        **K-NN lebih unggul** karena dataset perilaku manusia memiliki hubungan sebab-akibat (misal: durasi main HP tinggi menyebabkan jam tidur berkurang). K-NN sangat baik dalam membaca kedekatan pola yang saling berkaitan ini. 
        Di sisi lain, **Naive Bayes mengasumsikan setiap kebiasaan berdiri sendiri (independen)**, sehingga tebakannya menjadi sedikit kurang akurat pada kasus perilaku manusia yang saling memengaruhi.
        """)

    # ==========================================
    # TAB 2: CARA KERJA K-NN
    # ==========================================
    with tab_knn:
        st.header("Bagaimana K-Nearest Neighbor (K-NN) Bekerja?")
        st.image("https://upload.wikimedia.org/wikipedia/commons/e/e7/KnnClassification.svg", width=400, caption="Ilustrasi Algoritma K-NN (Sumber: Wikipedia)")
        
        st.markdown("""
        K-NN bekerja dengan logika **"Mencari Tetangga Terdekat"**. 
        
        **Langkah-langkah yang dilakukan sistem saat Anda menekan tombol prediksi:**
        1. **Menyamakan Skala (Normalisasi):** Sistem menyamakan skala angka input Anda (misalnya skor 0-100 dan durasi 0-24 jam) menjadi seragam (0 hingga 1) agar seimbang.
        2. **Menghitung Jarak:** Sistem mengukur jarak kemiripan 17 kebiasaan Anda dengan ratusan data pasien historis yang sudah ada di *database*.
        3. **Mencari 9 Orang Termirip (K=9):** Sistem memilih 9 orang historis yang pola hidupnya paling identik dengan Anda.
        4. **Pemungutan Suara (Voting):** Jika dari 9 orang termirip tersebut sebagian besar memiliki label "Kecanduan Tinggi", maka sistem akan memvonis Anda dengan tingkat "Kecanduan Tinggi".
        """)

    # ==========================================
    # TAB 3: CARA KERJA NAIVE BAYES
    # ==========================================
    with tab_nb:
        st.header("Bagaimana Gaussian Naive Bayes Bekerja?")
        st.markdown("""
        Berbeda dengan K-NN yang mengukur jarak fisik antar data, Naive Bayes bekerja menggunakan **Ilmu Peluang (Probabilitas Statistik)**.
        
        **Langkah-langkah yang dilakukan sistem:**
        1. **Pemetaan Kurva Normal (Gaussian):** Mesin mempelajari bentuk kurva lonceng statistik (rata-rata dan varians) dari kebiasaan orang-orang di masa lalu berdasarkan kelompok kecanduannya (Rendah, Sedang, Tinggi).
        2. **Kalkulasi Peluang Input Anda:** Saat Anda memasukkan data (misalnya: Jam Tidur = 4 jam), sistem akan bertanya pada rumus statistik: *"Seberapa besar peluang seseorang masuk kelas Kecanduan Tinggi jika ia hanya tidur 4 jam?"*
        3. **Penggabungan 17 Peluang:** Sistem mengalikan seluruh probabilitas dari ke-17 jawaban formulir Anda.
        4. **Keputusan Akhir:** Sistem membandingkan skor probabilitas akhir. Kategori kecanduan yang memiliki persentase peluang paling besar akan dipilih sebagai hasil akhir diagnosis Anda.
        """)