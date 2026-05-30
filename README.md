# Automation Testing - TestDino Demo Store

## Deskripsi Project

Project ini merupakan automation testing berbasis **Regression Test** untuk website e-commerce demo [TestDino Demo Store](https://storedemo.testdino.com). Testing dilakukan menggunakan Selenium WebDriver dengan Python.

---

## Objek Testing

**Website:** https://storedemo.testdino.com

TestDino Demo Store adalah website e-commerce demo yang menjual produk elektronik dan gadget. Fitur utama yang diuji mencakup navigasi halaman, pencarian produk, halaman detail produk, dan manajemen cart belanja.

---

## Ringkasan Test

Total **28 skenario** dengan **56 test case** (setiap skenario memiliki 1 test case positif dan 1 test case negatif), dibagi menjadi 4 modul:

### 1. Navigation (7 skenario, 14 test case)
| No | Skenario |
|----|----------|
| 01 | Load halaman utama |
| 02 | Navigasi ke All Products |
| 03 | Navigasi ke About Us |
| 04 | Navigasi ke Contact Us |
| 05 | Navigasi ke Cart drawer |
| 06 | Tombol Shop Now |
| 07 | Klik kategori produk |

### 2. Search (5 skenario, 10 test case)
| No | Skenario |
|----|----------|
| 01 | Search produk dengan keyword biasa |
| 02 | Search exact match nama produk |
| 03 | Search dengan angka/alfanumerik |
| 04 | Search case-insensitive |
| 05 | Clear keyword search |

### 3. Product (3 skenario, 6 test case)
| No | Skenario |
|----|----------|
| 01 | Klik kartu produk ke halaman detail |
| 02 | Tombol Buy Now |
| 03 | URL produk case-sensitive |

### 4. Cart (13 skenario, 26 test case)
| No | Skenario |
|----|----------|
| 01 | Tambah produk ke cart |
| 02 | Nama item di cart |
| 03 | Harga item di cart |
| 04 | Tambah qty item |
| 05 | Kurangi qty item |
| 06 | Subtotal cart |
| 07 | Badge jumlah cart di navbar |
| 08 | Tombol Checkout |
| 09 | Qty terakumulasi (bukan duplikat row) |
| 10 | Cart persist setelah refresh |
| 11 | Cart reset setelah localStorage clear |
| 12 | Hapus satu item dari cart |
| 13 | Hapus beberapa item berbeda satu per satu |

> Rincian lengkap dari setiap langkah pengujian dan hasil yang diharapkan dapat dilihat pada **[test_cases.md](test_cases.md)**.

---

## Tools dan Library

| Tool / Library | Versi | Fungsi |
|----------------|-------|--------|
| Python | 3.13 | Bahasa pemrograman utama |
| Selenium | 4.44.0 | WebDriver untuk otomasi browser |
| pytest | 9.0.3 | Framework testing |
| webdriver-manager | 4.1.1 | Manajemen ChromeDriver otomatis |
| Google Chrome | latest | Browser testing |

---

## Struktur Folder

```
automation-testing-dino store/
│
├── pages/                          # Page Object Model (POM)
│   ├── base_page.py                # Base class dengan method umum (find, click, is_present)
│   ├── home_page.py                # Halaman utama (navbar, cart icon, kategori, subscribe)
│   ├── products_page.py            # Halaman daftar produk (search, filter, listing)
│   ├── product_detail_page.py      # Halaman detail produk (add to cart, buy now)
│   └── cart_page.py                # Halaman cart (qty, remove, checkout, badge)
│
├── tests/                          # File test per modul
│   ├── test_navigation.py          # 7 skenario navigasi (14 test case)
│   ├── test_search.py              # 5 skenario search (10 test case)
│   ├── test_product.py             # 3 skenario produk (6 test case)
│   └── test_cart.py                # 13 skenario cart (26 test case)
│
├── conftest.py                     # Konfigurasi fixture pytest (ChromeDriver setup)
├── requirements.txt                # Daftar dependencies
├── .gitignore                      # File yang diabaikan Git
└── README.md                       # Dokumentasi project
```

---

## Instalasi

### 1. Clone Repository

```bash
git clone https://github.com/Kylorts/automation-testing-dino-store.git
cd "automation-testing-dino store"
```

### 2. Buat Virtual Environment

```bash
python -m venv venv
```

### 3. Aktifkan Virtual Environment

**Windows:**
```bash
venv\Scripts\activate
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Cara Menjalankan Test

### Jalankan Semua Test

```bash
pytest tests/ -v
```

### Jalankan Per Modul

```bash
# Navigation
pytest tests/test_navigation.py -v

# Search
pytest tests/test_search.py -v

# Product
pytest tests/test_product.py -v

# Cart
pytest tests/test_cart.py -v
```

### Jalankan Test Case Tertentu

```bash
pytest tests/test_cart.py::test_01_add_to_cart_positive -v
```


> **Catatan:** Pastikan Google Chrome sudah terinstall. ChromeDriver akan diunduh otomatis oleh `webdriver-manager` sesuai versi Chrome yang terinstall.
