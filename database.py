import sqlite3
import pandas as pd

DB_NAME = 'skripsi_4tabel.db'

def connect_db():
    return sqlite3.connect(DB_NAME)

def init_db():
    conn = connect_db()
    c = conn.cursor()

    # 1. Tabel AKUN_PENGGUNA
    c.execute('''
        CREATE TABLE IF NOT EXISTS AKUN_PENGGUNA (
            id_akun INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    ''')

    # 2. Tabel PROFIL_RESPONDEN
    c.execute('''
        CREATE TABLE IF NOT EXISTS PROFIL_RESPONDEN (
            id_profil INTEGER PRIMARY KEY AUTOINCREMENT,
            id_akun INTEGER,
            nama_lengkap TEXT NOT NULL,
            usia INTEGER,
            jenis_kelamin TEXT,
            FOREIGN KEY(id_akun) REFERENCES AKUN_PENGGUNA(id_akun)
        )
    ''')

    # 3. Tabel RIWAYAT_KLASIFIKASI
    c.execute('''
        CREATE TABLE IF NOT EXISTS RIWAYAT_KLASIFIKASI (
            id_riwayat INTEGER PRIMARY KEY AUTOINCREMENT,
            id_akun INTEGER,
            hasil_knn TEXT,
            hasil_nb TEXT,
            tanggal TEXT,
            FOREIGN KEY(id_akun) REFERENCES AKUN_PENGGUNA(id_akun)
        )
    ''')

    # 4. Tabel DETAIL_PARAMETER
    c.execute('''
        CREATE TABLE IF NOT EXISTS DETAIL_PARAMETER (
            id_detail INTEGER PRIMARY KEY AUTOINCREMENT,
            id_riwayat INTEGER,
            durasi_layar REAL, jam_tidur REAL, skor_akademik INTEGER,
            interaksi_sosial INTEGER, jam_olahraga REAL, skor_kecemasan INTEGER,
            skor_depresi INTEGER, percaya_diri INTEGER, kontrol_ortu INTEGER,
            layar_sblm_tidur REAL, cek_hp_perhari INTEGER, jumlah_aplikasi INTEGER,
            waktu_medsos REAL, waktu_game REAL, waktu_edukasi REAL,
            komunikasi_keluarga INTEGER, layar_akhir_pekan REAL,
            FOREIGN KEY(id_riwayat) REFERENCES RIWAYAT_KLASIFIKASI(id_riwayat)
        )
    ''')

    # Buat akun default ID=1 jika belum ada agar foreign key tetap valid
    c.execute("SELECT id_akun FROM AKUN_PENGGUNA WHERE id_akun = 1")
    if not c.fetchone():
        c.execute("INSERT INTO AKUN_PENGGUNA (id_akun, username, password) VALUES (1, 'publik', 'publik')")
        c.execute("INSERT INTO PROFIL_RESPONDEN (id_akun, nama_lengkap, usia, jenis_kelamin) VALUES (1, 'Pengguna Umum', 18, '-')")

    conn.commit()
    conn.close()

def save_prediction(knn_res, nb_res, waktu, parameter_tuple, id_akun=1):
    conn = connect_db()
    c = conn.cursor()
    c.execute(
        'INSERT INTO RIWAYAT_KLASIFIKASI (id_akun, hasil_knn, hasil_nb, tanggal) VALUES (?,?,?,?)',
        (id_akun, knn_res, nb_res, waktu)
    )
    id_riwayat = c.lastrowid

    query_detail = '''INSERT INTO DETAIL_PARAMETER 
                     (id_riwayat, durasi_layar, jam_tidur, skor_akademik, interaksi_sosial, jam_olahraga, 
                      skor_kecemasan, skor_depresi, percaya_diri, kontrol_ortu, layar_sblm_tidur, 
                      cek_hp_perhari, jumlah_aplikasi, waktu_medsos, waktu_game, waktu_edukasi, 
                      komunikasi_keluarga, layar_akhir_pekan) 
                     VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)'''

    c.execute(query_detail, (id_riwayat,) + parameter_tuple)
    conn.commit()
    conn.close()

def get_user_history(id_akun=1):
    conn = connect_db()
    query = f"SELECT tanggal, hasil_knn, hasil_nb FROM RIWAYAT_KLASIFIKASI WHERE id_akun={id_akun} ORDER BY id_riwayat DESC"
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df