import os
import pandas as pd
import streamlit as st
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB

@st.cache_resource
def get_trained_models():
    # 1. Menentukan lokasi file CSV secara dinamis agar aman di Streamlit Cloud
    base_dir = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(base_dir, 'teen_phone_addiction_dataset.csv')

    # 2. Baca Data (otomatis mendeteksi pemisah titik koma ';' atau koma ',')
    df = pd.read_csv(csv_path, sep=None, engine='python')

    # 3. Diskritisasi Target Kelas Kecanduan
    df['Kelas_Kecanduan'] = df['Addiction_Level'].apply(
        lambda x: 'Rendah' if x <= 4 else ('Sedang' if x <= 7 else 'Tinggi')
    )

    # 4. Seleksi 17 Fitur Utama
    fitur = [
        'Daily_Usage_Hours', 'Sleep_Hours', 'Academic_Performance', 'Social_Interactions',
        'Exercise_Hours', 'Anxiety_Level', 'Depression_Level', 'Self_Esteem',
        'Parental_Control', 'Screen_Time_Before_Bed', 'Phone_Checks_Per_Day',
        'Apps_Used_Daily', 'Time_on_Social_Media', 'Time_on_Gaming',
        'Time_on_Education', 'Family_Communication', 'Weekend_Usage_Hours'
    ]

    X = df[fitur]
    y = df['Kelas_Kecanduan']

    # 5. Normalisasi Skala Min-Max (0 sampai 1)
    scaler = MinMaxScaler()
    X_scaled = scaler.fit_transform(X)

    # 6. Pembagian Data Latih (80%) dan Data Uji (20%)
    X_train, X_test, y_train, y_test = train_test_split(
        X_scaled, y, test_size=0.2, random_state=42
    )

    # 7. Pelatihan Model K-Nearest Neighbor (K=9, Euclidean)
    knn = KNeighborsClassifier(n_neighbors=9, metric='euclidean')
    knn.fit(X_train, y_train)

    # 8. Pelatihan Model Gaussian Naive Bayes
    nb = GaussianNB()
    nb.fit(X_train, y_train)

    return knn, nb, scaler