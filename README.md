# 🚲 Bike Sharing Demand Prediction — Capital Bikeshare

**Capstone Project Module 3 — Machine Learning**
**By Miranda**

## 📌 Project Introduction

Capital Bikeshare adalah sistem bike sharing yang beroperasi di Washington D.C., USA, dan telah menjadi jaringan bike sharing terbesar di Amerika Serikat sejak 2012. Sistem ini menghadapi tantangan dalam memastikan ketersediaan sepeda yang cukup di setiap stasiun pada setiap jam, karena permintaan peminjaman sangat fluktuatif dan dipengaruhi oleh jam, cuaca, musim, serta status hari (kerja/libur).

Tanpa sistem prediksi yang handal, tim operasional menghadapi risiko **kelebihan sepeda** (biaya redistribusi sia-sia) maupun **kekurangan sepeda** (kehilangan revenue dan kepuasan pengguna). Dengan rata-rata 189 peminjaman per jam, kesalahan alokasi 20-30 sepeda saja dapat berdampak pada puluhan ribu transaksi yang hilang dalam satu tahun.

## 🎯 Problem Statement & Goals

**Problem Statement:**
Tim Operasional Capital Bikeshare membutuhkan estimasi jumlah peminjaman sepeda (`cnt`) per jam berdasarkan kondisi cuaca, musim, dan kalender, agar dapat melakukan pre-positioning sepeda secara proaktif sebelum jam sibuk.

**Goal:**
Membangun model **regresi machine learning** yang dapat menjawab pertanyaan:
> *"Berapa total peminjaman sepeda (`cnt`) yang diprediksi akan terjadi pada jam tertentu, berdasarkan kondisi cuaca, musim, dan kalender?"*

**Manfaat:**
- **Tim Operasional**: merencanakan distribusi armada secara proaktif
- **Pengguna**: ketersediaan sepeda lebih terjamin
- **Bisnis**: mengurangi biaya redistribusi yang tidak perlu

## 📊 Dataset

Dataset Bike Sharing Washington D.C. (2011-2012) — 12,165 baris, mencakup data historis penyewaan sepeda beserta informasi cuaca dan kalender.

- Sumber: [Capital Bikeshare System Data](http://capitalbikeshare.com/system-data)
- Referensi: [UCI Bike Sharing Dataset (Fanaee-T & Gama, 2013)](https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset)

## 🛠️ Metodologi

1. **Data Understanding & EDA** — eksplorasi pola demand, korelasi antar fitur, deteksi anomali (hum=0)
2. **Data Cleaning** — imputasi anomali, penghapusan fitur yang menyebabkan data leakage (`casual`, `registered`)
3. **Feature Engineering** — `hr_group`, `temp_diff`, `bad_weather`, `is_weekend`, `weekday`
4. **Assumption Check** — uji asumsi regresi linear (linearity, homoscedasticity, normality, multikolinearitas)
5. **Modelling** — perbandingan Linear Regression, Random Forest, Gradient Boosting
6. **Hyperparameter Tuning** — RandomizedSearchCV pada model terbaik (Random Forest)

## 📈 Hasil Model

| Metrik | Before Tuning | After Tuning |
|---|---|---|
| Test RMSE | 88.74 | **85.25** |
| Test MAE | 60.92 | **59.03** |
| Test R² | 0.737 | **0.758** |

**Model terbaik:** Random Forest Regressor (setelah tuning)

**Fitur paling berpengaruh:** jam dalam sehari (`hr_group`), hari kerja vs akhir pekan (`weekday`/`is_weekend`), suhu (`temp`), dan kelembapan/cuaca (`hum`, `weathersit`).

## 💡 Rekomendasi Bisnis

- **Tim Operasional**: pre-positioning sepeda sebelum jam sibuk pagi (07.00-09.00) dan sore (17.00-19.00), terutama hari kerja; kurangi alokasi saat `bad_weather=1`
- **Data Team**: monitoring performa model secara periodik, eksplorasi fitur event kota dan data cuaca real-time
- **Business/City Planner**: gunakan insight pola mobilitas untuk perencanaan ekspansi stasiun dan jalur sepeda baru

## 📁 Repository Contents

- `Capstone_3_Miranda.ipynb` — Notebook lengkap (EDA, cleaning, feature engineering, modelling, evaluasi)
- `best_model.pkl` — Model final (Random Forest tuned) dalam format pickle
- `README.md` — Dokumen ini

## ⚠️ Model Limitation

Model dapat dipercaya untuk prediksi jangka pendek-menengah dengan pola musiman serupa data training (2011-2012), pada level total sistem. Model **tidak** reliable untuk: cuaca ekstrem di luar rentang training, event khusus besar, atau perubahan struktural (concept drift).