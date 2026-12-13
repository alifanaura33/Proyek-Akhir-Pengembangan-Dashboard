# Analisis Performa Penjualan, Kontribusi Produk, dan Pola Pembelian pada Database ClassicModels dan Chinook

Dashboard analitik interaktif berbasis web yang dibangun menggunakan **Python**, **Streamlit**, **SQLAlchemy**, **pandas**, dan **Plotly** dengan sumber data relasional **MySQL** (`classicmodels` dan `chinook`).

## Tim Pengembang

| No | Nama Lengkap | NIM |
| :--- | :--- | :--- |
| 1 | Alifa Naura Ramadhani | 25031030035 |
| 2 | Anggun Istiqo Adiyani | 25031030039 |
| 3 | Wanda Vella Asyifa | 25031030049 |
| 4 | Nadia Aiswara Gusti D. | 25031030105 |

## Ringkasan Database
1. **ClassicModels (Model Bisnis B2B):** Data transaksi grosir replika kendaraan klasik yang mencakup 8 tabel (`orders`, `orderdetails`, `products`, `productlines`, `customers`, `employees`, `offices`, `payments`).
2. **Chinook (Model Bisnis B2C):** Data penjualan ritel musik dan media digital lintas negara yang mencakup 11 tabel (`Invoice`, `InvoiceLine`, `Track`, `Album`, `Artist`, `Genre`, `MediaType`, `Customer`, `Employee`, `Playlist`, `PlaylistTrack`).

## Fitur Utama Dashboard
* **Halaman Overview:** Identitas tim pengembang, 4 KPI gabungan lintas database, deskripsi arsitektur tabel, tombol navigasi cepat, dan grafik perbandingan pendapatan B2B vs B2C.
* **Filter Analisis Dinamis:** Filter rentang tanggal, cabang kantor / tipe media, kategori produk / genre musik, serta tombol *Reset Filter* dan *Muat Ulang DB*.
* **5 Kartu KPI & 3 Insight Otomatis:** Menghitung total pendapatan, jumlah transaksi, volume item terjual, pelanggan unik, dan rata-rata nilai transaksi secara *real-time*.
* **Visualisasi Lengkap (6 Jenis Grafik):** Tren pendapatan bulanan (*Line Chart*), perbandingan cabang/kategori (*Bar Chart*), proporsi segmen (*Donut Chart*), Top 10 negara/produk/pelanggan (*Horizontal Bar Chart*), distribusi nilai order (*Histogram*), dan korelasi volume vs belanja (*Scatter Plot*).
* **Segmentasi & Ekspor Data:** Tabel ringkasan kontribusi kategori beserta tombol unduh dataset terfilter ke format `.csv`.

## Struktur Proyek
```text
Sales Analytics Dashboard/
├── app.py                     # Halaman utama & routing multi-page
├── components/
│   ├── charts.py              # Komponen visualisasi interaktif Plotly
│   ├── insights.py            # Komponen kartu insight otomatis
│   ├── kpi_cards.py           # Komponen kartu metrik KPI
│   └── sidebar.py             # Header, navigasi, filter, & status koneksi DB
├── utils/
│   ├── database.py            # Koneksi MySQL via SQLAlchemy & python-dotenv
│   ├── helpers.py             # Konfigurasi tema & pemformatan angka
│   └── queries.py             # Ekstraksi & transformasi data SQL ke DataFrame
├── queries/
│   ├── classicmodels_queries.sql  # 10 query analitik database ClassicModels
│   └── chinook_queries.sql        # 10 query analitik database Chinook
├── .env.example               # Template konfigurasi kredensial database
├── requirements.txt           # Daftar dependensi pustaka Python
└── README.md                  # Dokumentasi proyek