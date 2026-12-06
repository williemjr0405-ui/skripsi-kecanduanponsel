import os
import pandas as pd
import streamlit as st
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler
from sklearn.neighbors import KNeighborsClassifier

FITUR_UTAMA = [
    'Daily_Usage_Hours', 'Sleep_Hours', 'Academic_Performance', 'Social_Interactions',
    'Exercise_Hours', 'Anxiety_Level', 'Depression_Level', 'Self_Esteem',
    'Parental_Control', 'Screen_Time_Before_Bed', 'Phone_Checks_Per_Day',
    'Apps_Used_Daily', 'Time_on_Social_Media', 'Time_on_Gaming',
    'Time_on_Education', 'Family_Communication', 'Weekend_Usage_Hours'
]

KOLOM_INTEGER = {
    'Academic_Performance', 'Social_Interactions', 'Anxiety_Level',
    'Depression_Level', 'Self_Esteem', 'Parental_Control',
    'Phone_Checks_Per_Day', 'Apps_Used_Daily', 'Family_Communication'
}

def _load_and_prepare():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(base_dir, 'teen_phone_addiction_dataset.csv')

    df = pd.read_csv(csv_path, sep=None, engine='python')
    df['Kelas_Kecanduan'] = df['Addiction_Level'].apply(
        lambda x: 'Rendah' if x <= 4 else ('Sedang' if x <= 7 else 'Tinggi')
    )

    X = df[FITUR_UTAMA]
    y = df['Kelas_Kecanduan']

    scaler = MinMaxScaler()
    X_scaled = scaler.fit_transform(X)

    X_train, X_test, y_train, y_test, idx_train, idx_test = train_test_split(
        X_scaled, y, df.index, test_size=0.2, random_state=42
    )

    knn = KNeighborsClassifier(n_neighbors=9, metric='euclidean')
    knn.fit(X_train, y_train)

    return df, X_scaled, y, X_test, y_test, idx_test, knn, scaler

@st.cache_resource
def get_trained_models():
    _, _, _, _, _, _, knn, scaler = _load_and_prepare()
    return knn, None, scaler

@st.cache_resource
def get_contoh_data_uji():
    df, X_scaled, y, X_test, y_test, idx_test, knn, _ = _load_and_prepare()

    def format_baris(orig_idx):
        row = df.loc[orig_idx, FITUR_UTAMA]
        return [int(row[col]) if col in KOLOM_INTEGER else float(row[col]) for col in FITUR_UTAMA]

    contoh_uji = {}
    y_pred_test = knn.predict(X_test)

    # 1. Ambil sampel dari 20% data uji (X_test) yang hasil prediksinya sesuai kelas
    for kelas in ['Rendah', 'Sedang', 'Tinggi']:
        for i, orig_idx in enumerate(idx_test):
            if y_test.iloc[i] == kelas and y_pred_test[i] == kelas:
                contoh_uji[kelas] = format_baris(orig_idx)
                break

    # 2. Cadangan jika kelas minoritas belum terwakili di X_test
    if len(contoh_uji) < 3:
        y_pred_all = knn.predict(X_scaled)
        for kelas in ['Rendah', 'Sedang', 'Tinggi']:
            if kelas not in contoh_uji:
                for orig_idx in df.index:
                    if y.iloc[orig_idx] == kelas and y_pred_all[orig_idx] == kelas:
                        contoh_uji[kelas] = format_baris(orig_idx)
                        break

    return contoh_uji
