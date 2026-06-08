# 🌾 Klasifikasi Varietas Beras Menggunakan K-Nearest Neighbors (KNN)

## Deskripsi Proyek

Proyek ini merupakan implementasi algoritma **K-Nearest Neighbors (KNN)** untuk mengklasifikasikan varietas beras berdasarkan karakteristik fisik butiran beras.

Sistem dibangun menggunakan **Python**, **Scikit-Learn**, dan **Flask**, kemudian diimplementasikan dalam bentuk aplikasi web sehingga pengguna dapat melakukan prediksi secara langsung melalui browser.

Dataset yang digunakan berasal dari Kaggle dan terdiri dari dua kelas varietas beras:

* Jasmine (Label 1)
* Gonen (Label 0)

---

## Tujuan

* Mengimplementasikan algoritma K-Nearest Neighbors (KNN).
* Melakukan klasifikasi varietas beras berdasarkan fitur fisik.
* Membangun aplikasi web menggunakan Flask.
* Menampilkan hasil prediksi beserta tingkat keyakinan model.

---

## Dataset

Dataset yang digunakan:

Rice Classification Dataset

Fitur yang digunakan:

1. Area
2. MajorAxisLength
3. MinorAxisLength
4. Eccentricity
5. ConvexArea
6. EquivDiameter
7. Extent
8. Perimeter
9. Roundness
10. AspectRation

Jumlah data: 18.185 baris

Jumlah kelas: 2

---

## Teknologi yang Digunakan

### Backend

* Python
* Flask

### Machine Learning

* Scikit-Learn
* NumPy
* Pandas

### Frontend

* HTML5
* CSS3
* Bootstrap 5
* Font Awesome

---

## Tahapan Penelitian

1. Pengumpulan Dataset
2. Data Preprocessing
3. Feature Scaling menggunakan StandardScaler
4. Split Data Training dan Testing
5. Pelatihan Model KNN
6. Pemilihan Nilai K Terbaik
7. Evaluasi Model
8. Implementasi Flask
9. Deployment Aplikasi

---

## Hasil Pengujian

Hasil evaluasi model:

* Algoritma : K-Nearest Neighbors (KNN)
* Nilai K Terbaik : 13
* Accuracy : 99.20%

Confusion Matrix:

| Aktual | Prediksi 0 | Prediksi 1 |
| ------ | ---------- | ---------- |
| 0      | 1621       | 19         |
| 1      | 10         | 1987       |

Classification Report:

* Precision : 99%
* Recall : 99%
* F1-Score : 99%

---

## Struktur Folder

```text
project/
│
├── app.py
├── model.pkl
├── scaler.pkl
├── requirements.txt
│
├── static/
│   └── css/
│       └── style.css
│
└── templates/
    └── index.html
```

---

## Cara Menjalankan Project

### Clone Repository

```bash
git clone https://github.com/ReidOates/AI9.git
cd repository
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Jalankan Flask

```bash
python app.py
```

Aplikasi akan berjalan pada:

```text
http://127.0.0.1:7860
```

---

## Tampilan Aplikasi

Fitur aplikasi:

* Input karakteristik fisik beras
* Tombol isi data contoh
* Prediksi varietas beras
* Tingkat keyakinan model
* Antarmuka modern menggunakan Bootstrap 5

---

## Pengembangan Selanjutnya

Beberapa pengembangan yang dapat dilakukan:

* Menambahkan lebih banyak varietas beras
* Visualisasi data dan grafik evaluasi
* Perbandingan dengan algoritma lain
* Deployment ke cloud agar dapat diakses publik

---

## Lisensi

Proyek ini dibuat untuk keperluan pembelajaran, penelitian, dan tugas akademik.
