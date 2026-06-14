import streamlit as st
import pickle
import numpy as np
import pandas as pd

# Load model
with open('best_model.pkl', 'rb') as f:
    model = pickle.load(f)

st.title("🚲 Bike Sharing Demand Prediction")
st.markdown("Prediksi jumlah peminjaman sepeda per jam berdasarkan kondisi cuaca dan waktu.")

st.header("Masukkan Kondisi Input")

col1, col2 = st.columns(2)

with col1:
    season = st.selectbox("Musim (season)", 
        options=[1, 2, 3, 4],
        format_func=lambda x: {1: "Spring", 2: "Summer", 3: "Fall", 4: "Winter"}[x])
    
    weathersit = st.selectbox("Kondisi Cuaca (weathersit)",
        options=[1, 2, 3, 4],
        format_func=lambda x: {
            1: "Clear / Few Clouds",
            2: "Mist / Cloudy",
            3: "Light Snow / Rain",
            4: "Heavy Rain / Storm"
        }[x])
    
    holiday = st.selectbox("Hari Libur?", options=[0, 1],
        format_func=lambda x: "Ya (Holiday)" if x == 1 else "Tidak")
    
    is_weekend = st.selectbox("Akhir Pekan?", options=[0, 1],
        format_func=lambda x: "Ya (Weekend)" if x == 1 else "Tidak (Weekday)")

with col2:
    temp = st.slider("Suhu (temp, normalized 0-1)", min_value=0.0, max_value=1.0, value=0.5, step=0.01)
    
    hum = st.slider("Kelembapan (hum, normalized 0-1)", min_value=0.01, max_value=1.0, value=0.6, step=0.01)
    
    weekday = st.selectbox("Hari dalam Seminggu (weekday)",
        options=[0, 1, 2, 3, 4, 5, 6],
        format_func=lambda x: ["Senin","Selasa","Rabu","Kamis","Jumat","Sabtu","Minggu"][x])
    
    hr = st.slider("Jam (hour)", min_value=0, max_value=23, value=8)

# Derived features
# hr_group: sesuai notebook (sesuaikan dengan engineer yang kamu pakai)
def get_hr_group(hr):
    if hr in range(7, 10):
        return "morning_rush"
    elif hr in range(17, 20):
        return "evening_rush"
    elif hr in range(10, 17):
        return "daytime"
    elif hr in range(20, 24):
        return "night"
    else:
        return "early_morning"

hr_group = get_hr_group(hr)
bad_weather = 1 if weathersit >= 3 else 0

# temp_diff: perlu atemp — pakai approx atau minta atemp dari user
# Cek apakah notebook-mu memakai atemp - temp atau yang lain
# Di sini kita beri nilai default 0 atau bisa tambah input atemp
atemp = st.sidebar.slider("Feels-like Temp (atemp, normalized 0-1)", 
    min_value=0.0, max_value=1.0, value=temp, step=0.01,
    help="Suhu yang dirasakan. Jika tidak tahu, biarkan sama dengan temp.")
temp_diff = atemp - temp

st.subheader("Preview Derived Features")
st.write({
    "hr_group": hr_group,
    "bad_weather": bad_weather,
    "temp_diff": round(temp_diff, 3)
})

# Prediction
if st.button("🔮 Prediksi Jumlah Peminjaman", type="primary"):
    input_data = pd.DataFrame([{
        "hum": hum,
        "temp": temp,
        "temp_diff": temp_diff,
        "weekday": weekday,
        "season": season,
        "weathersit": weathersit,
        "holiday": holiday,
        "is_weekend": is_weekend,
        "hr_group": hr_group,
        "bad_weather": bad_weather
    }])
    
    prediction = model.predict(input_data)[0]
    prediction = max(0, round(prediction))
    
    st.success(f"### 🚲 Prediksi Jumlah Peminjaman: **{prediction} sepeda/jam**")
    
    if prediction < 50:
        st.info("📉 Demand rendah — tidak perlu banyak sepeda di stasiun.")
    elif prediction < 200:
        st.info("📊 Demand sedang — alokasi normal.")
    else:
        st.warning("📈 Demand tinggi! Pastikan stok sepeda cukup di stasiun.")