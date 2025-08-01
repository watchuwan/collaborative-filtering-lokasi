# Panduan Setup dan Menjalankan Program Collaborative Filtering

Panduan ini menjelaskan langkah-langkah untuk menyiapkan dan menjalankan program rekomendasi berbasis collaborative filtering pada repository ini.

## Prasyarat

- Sistem operasi: Linux (direkomendasikan Debian/Ubuntu)
- Python 3.8 atau lebih baru
- pip (Python package manager)
- (Opsional) Jupyter Notebook untuk menjalankan file `.ipynb`

## 1. Kloning Repository

```bash
git clone https://github.com/watchuwan/ml-collaborative-filtering.git
cd ml-collaborative-filtering
```

## 2. Membuat Virtual Environment (Opsional tapi Direkomendasikan)

```bash
python3 -m venv venv
source venv/bin/activate
```



## 3. Install Dependensi

Pastikan Anda berada di direktori root project. Install semua dependensi dengan perintah berikut:

```bash
pip install -r requirements.txt
```

## 4. Menjalankan Program Rekomendasi

Jalankan script utama rekomendasi:

```bash
python rekomendasi.py
```

Pastikan file dataset (`lokasi_rating_clean.xlsx`) tersedia di folder `dataset/`.


## 5. Menjalankan Jupyter Notebook (Opsional)

Untuk eksplorasi atau pengujian di notebook:

```bash
jupyter notebook
```

Buka file `collaborative_filter_lokasi.ipynb` atau `text_processing.ipynb` melalui browser, lalu langsung jalankan sel-sel yang diinginkan.


## 5. Menjalankan Streamlit (Opsional)

Jika Anda memiliki file aplikasi Streamlit (misal: `rekomendasi.py`), jalankan dengan perintah berikut:

```bash
streamlit run rekomendasi.py
```

## 6. Struktur Folder Penting

- `rekomendasi.py` : Script utama sistem rekomendasi
- `collaborative_filter_lokasi.ipynb` : Notebook collaborative filtering
- `dataset/` : Folder dataset (file Excel)
- `images/` : Gambar-gambar lokasi
- `ui_protipe/` : Prototipe UI (gambar)

## 7. Catatan

- Jika ada error terkait dependensi, pastikan semua library sudah terinstall sesuai kebutuhan.
- Untuk menambah/mengganti dataset, letakkan file Excel baru di folder `dataset/` dan sesuaikan path pada script.

---

Jika ada pertanyaan lebih lanjut, silakan hubungi maintainer repository ini.
