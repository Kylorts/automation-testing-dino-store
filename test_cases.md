# TEST CASES

## Website: https://storedemo.testdino.com

Total: **28 skenario / 56 test case**

---

## 1. Navigation Module

| No | Test Scenario | TestCase_ID | Test Case Description | Pre-Condition | Test Case Step | Expected Result | Actual Result | Status |
|----|--------------|-------------|----------------------|---------------|----------------|-----------------|---------------|--------|
| 1 | Load Homepage | TC_NAV_01_POS | Memastikan halaman utama berhasil dimuat dengan title yang benar | Browser terbuka dan terhubung internet | 1. Buka https://storedemo.testdino.com | Title halaman = "TestDino Demo Store - Premium Electronics & Gadgets Online" | Sesuai ekspektasi | Passed |
| 2 | Load Homepage | TC_NAV_01_NEG | Memastikan halaman tidak valid menampilkan title berbeda | Browser terbuka | 1. Buka URL tidak valid `/nonexistent-page` | Title halaman tidak sama dengan title toko | Sesuai ekspektasi | Passed |
| 3 | Navigate All Products | TC_NAV_02_POS | Memastikan klik nav All Products mengarahkan ke halaman produk | Berada di homepage | 1. Buka homepage 2. Klik nav "All Products" | URL berubah menjadi `/products` | Sesuai ekspektasi | Passed |
| 4 | Navigate All Products | TC_NAV_02_NEG | Memastikan URL produk yang salah menampilkan halaman not found | Browser terbuka | 1. Buka URL `/products-wrong` | Halaman menampilkan teks "Page not found" | Sesuai ekspektasi | Passed |
| 5 | Navigate About Us | TC_NAV_03_POS | Memastikan klik nav About Us mengarahkan ke halaman yang benar | Berada di homepage | 1. Buka homepage 2. Klik nav "About Us" | URL berubah menjadi `/about-us` | Sesuai ekspektasi | Passed |
| 6 | Navigate About Us | TC_NAV_03_NEG | Memastikan URL about yang salah menampilkan halaman not found | Browser terbuka | 1. Buka URL `/about` | Halaman menampilkan teks "Page not found" | Sesuai ekspektasi | Passed |
| 7 | Navigate Contact Us | TC_NAV_04_POS | Memastikan klik nav Contact Us mengarahkan ke halaman yang benar | Berada di homepage | 1. Buka homepage 2. Klik nav "Contact Us" | URL berubah menjadi `/contact-us` | Sesuai ekspektasi | Passed |
| 8 | Navigate Contact Us | TC_NAV_04_NEG | Memastikan URL contact yang salah menampilkan halaman not found | Browser terbuka | 1. Buka URL `/contact` | Halaman menampilkan teks "Page not found" | Sesuai ekspektasi | Passed |
| 9 | Navigate Cart | TC_NAV_05_POS | Memastikan klik ikon cart membuka drawer cart | Berada di homepage | 1. Buka homepage 2. Klik ikon cart di navbar | Cart drawer terbuka dan tampil | Sesuai ekspektasi | Passed |
| 10 | Navigate Cart | TC_NAV_05_NEG | Memastikan URL cart yang salah menampilkan halaman not found | Browser terbuka | 1. Buka URL `/shopping-cart` | Halaman menampilkan teks "Page not found" | Sesuai ekspektasi | Passed |
| 11 | Shop Now Button | TC_NAV_06_POS | Memastikan tombol Shop Now mengarahkan ke halaman produk | Berada di homepage | 1. Buka homepage 2. Klik tombol "Shop Now" | URL berubah menjadi `/products` | Sesuai ekspektasi | Passed |
| 12 | Shop Now Button | TC_NAV_06_NEG | Memastikan tombol Shop Now tidak ada di halaman produk | Berada di halaman `/products` | 1. Buka halaman `/products` | Tombol Shop Now tidak ditemukan | Sesuai ekspektasi | Passed |
| 13 | Category Click | TC_NAV_07_POS | Memastikan klik tombol Explore More mengarahkan ke halaman produk | Berada di homepage | 1. Buka homepage 2. Klik tombol Explore More pada salah satu kategori | URL berubah menjadi `/products` | Sesuai ekspektasi | Passed |
| 14 | Category Click | TC_NAV_07_NEG | Memastikan URL kategori tidak valid tidak menampilkan produk | Browser terbuka | 1. Buka URL `/category/nonexistent` | Tidak ada harga produk yang ditampilkan | Sesuai ekspektasi | Passed |

---

## 2. Search Module

| No | Test Scenario | TestCase_ID | Test Case Description | Pre-Condition | Test Case Step | Expected Result | Actual Result | Status |
|----|--------------|-------------|----------------------|---------------|----------------|-----------------|---------------|--------|
| 15 | Search Product | TC_SCH_01_POS | Memastikan search dengan keyword valid menampilkan produk | Berada di halaman `/products` | 1. Buka halaman `/products` 2. Ketik "Rode" di kolom search | Produk "Rode NT1-A" muncul di hasil pencarian | Sesuai ekspektasi | Passed |
| 16 | Search Product | TC_SCH_01_NEG | Memastikan search dengan keyword tidak ada tidak menampilkan produk | Berada di halaman `/products` | 1. Buka halaman `/products` 2. Ketik keyword tidak valid | Tidak ada produk yang ditampilkan | Sesuai ekspektasi | Passed |
| 17 | Search Exact Match | TC_SCH_02_POS | Memastikan search nama produk persis menemukan produk tersebut | Berada di halaman `/products` | 1. Buka halaman `/products` 2. Ketik "Rode NT1-A" | Produk "Rode NT1-A" muncul di hasil pencarian | Sesuai ekspektasi | Passed |
| 18 | Search Exact Match | TC_SCH_02_NEG | Memastikan search nama dibalik tidak menemukan produk | Berada di halaman `/products` | 1. Buka halaman `/products` 2. Ketik "A-1TN edoR" | Produk "Rode NT1-A" tidak muncul | Sesuai ekspektasi | Passed |
| 19 | Search Keyword Number | TC_SCH_03_POS | Memastikan search dengan angka/alfanumerik menemukan produk | Berada di halaman `/products` | 1. Buka halaman `/products` 2. Ketik "NT1" | Produk "Rode NT1-A" muncul di hasil pencarian | Sesuai ekspektasi | Passed |
| 20 | Search Keyword Number | TC_SCH_03_NEG | Memastikan search angka tidak relevan tidak menampilkan produk | Berada di halaman `/products` | 1. Buka halaman `/products` 2. Ketik "99999" | Tidak ada produk yang ditampilkan | Sesuai ekspektasi | Passed |
| 21 | Search Case Insensitive | TC_SCH_04_POS | Memastikan search huruf kapital tetap menemukan produk | Berada di halaman `/products` | 1. Buka halaman `/products` 2. Ketik "RODE" (kapital semua) | Produk "Rode NT1-A" muncul di hasil pencarian | Sesuai ekspektasi | Passed |
| 22 | Search Case Insensitive | TC_SCH_04_NEG | Memastikan search kapital tidak relevan tidak menampilkan produk | Berada di halaman `/products` | 1. Buka halaman `/products` 2. Ketik "XXXXNONEXISTENT" | Tidak ada produk yang ditampilkan | Sesuai ekspektasi | Passed |
| 23 | Search Clear Keyword | TC_SCH_05_POS | Memastikan menghapus keyword mengembalikan semua produk | Berada di halaman `/products` | 1. Buka halaman `/products` 2. Ketik "Rode NT1-A" 3. Hapus keyword dari kolom search | Semua produk kembali ditampilkan (lebih dari 1 produk) | Sesuai ekspektasi | Passed |
| 24 | Search Clear Keyword | TC_SCH_05_NEG | Memastikan keyword tidak valid menghasilkan 0 produk | Berada di halaman `/products` | 1. Buka halaman `/products` 2. Ketik keyword tidak valid | Jumlah produk yang tampil = 0 | Sesuai ekspektasi | Passed |

---

## 3. Product Module

| No | Test Scenario | TestCase_ID | Test Case Description | Pre-Condition | Test Case Step | Expected Result | Actual Result | Status |
|----|--------------|-------------|----------------------|---------------|----------------|-----------------|---------------|--------|
| 25 | Product Card Click | TC_PRD_01_POS | Memastikan klik kartu produk mengarahkan ke halaman detail produk | Berada di halaman `/products` | 1. Buka halaman `/products` 2. Klik kartu produk pertama | URL mengandung `/product/` | Sesuai ekspektasi | Passed |
| 26 | Product Card Click | TC_PRD_01_NEG | Memastikan URL produk tidak valid tidak menampilkan halaman detail | Browser terbuka | 1. Buka URL `/product/nonexistent-product-xyz` | Tombol ADD TO CART tidak ditemukan | Sesuai ekspektasi | Passed |
| 27 | Buy Now Button | TC_PRD_02_POS | Memastikan tombol Buy Now berfungsi mengarahkan ke cart atau login | Berada di halaman detail produk | 1. Buka halaman `/products` 2. Klik produk pertama 3. Klik tombol BUY NOW | URL berubah ke `/cart` atau `/login` | Sesuai ekspektasi | Passed |
| 28 | Buy Now Button | TC_PRD_02_NEG | Memastikan tombol Buy Now tidak ada di halaman produk listing | Berada di halaman `/products` | 1. Buka halaman `/products` | Tombol BUY NOW tidak ditemukan di halaman | Sesuai ekspektasi | Passed |
| 29 | Product URL Case Sensitive | TC_PRD_03_POS | Memastikan URL slug huruf kecil yang benar menampilkan detail produk | Browser terbuka | 1. Buka halaman `/products` 2. Klik produk "Rode NT1-A" | Tombol ADD TO CART tampil di halaman detail | Sesuai ekspektasi | Passed |
| 30 | Product URL Case Sensitive | TC_PRD_03_NEG | Memastikan URL slug huruf kapital tidak menampilkan detail produk | Browser terbuka | 1. Buka URL `/product/RODE-NT1-A` (kapital semua) | Tombol ADD TO CART tidak ditemukan | Sesuai ekspektasi | Passed |

---

## 4. Cart Module

| No | Test Scenario | TestCase_ID | Test Case Description | Pre-Condition | Test Case Step | Expected Result | Actual Result | Status |
|----|--------------|-------------|----------------------|---------------|----------------|-----------------|---------------|--------|
| 31 | Add to Cart | TC_CRT_01_POS | Memastikan produk berhasil ditambahkan ke cart | Berada di halaman detail produk | 1. Buka halaman `/products` 2. Klik produk pertama 3. Klik ADD TO CART 4. Buka `/cart` | Halaman cart tidak menampilkan pesan cart kosong | Sesuai ekspektasi | Passed |
| 32 | Add to Cart | TC_CRT_01_NEG | Memastikan cart kosong jika belum ada produk ditambahkan | Browser baru tanpa riwayat cart | 1. Buka halaman `/cart` langsung | Pesan "Your cart is empty" ditampilkan | Sesuai ekspektasi | Passed |
| 33 | Cart Item Name | TC_CRT_02_POS | Memastikan nama produk yang ditambahkan tampil di cart | Produk ditambahkan ke cart | 1. Tambahkan "Rode NT1-A" ke cart 2. Buka `/cart` | Nama "Rode NT1-A" tampil di halaman cart | Sesuai ekspektasi | Passed |
| 34 | Cart Item Name | TC_CRT_02_NEG | Memastikan produk yang tidak ditambahkan tidak tampil di cart | Produk "Rode NT1-A" ada di cart | 1. Tambahkan "Rode NT1-A" ke cart 2. Buka `/cart` | Nama "Dell XPS 13" tidak tampil di cart | Sesuai ekspektasi | Passed |
| 35 | Cart Item Price | TC_CRT_03_POS | Memastikan harga produk tampil dengan format benar di cart | Produk ditambahkan ke cart | 1. Tambahkan produk ke cart 2. Buka `/cart` | Harga item ditampilkan dengan format `$XX` | Sesuai ekspektasi | Passed |
| 36 | Cart Item Price | TC_CRT_03_NEG | Memastikan tidak ada harga tampil di cart kosong | Browser baru tanpa riwayat cart | 1. Buka halaman `/cart` | Pesan cart kosong tampil, tidak ada harga | Sesuai ekspektasi | Passed |
| 37 | Cart Qty Increase | TC_CRT_04_POS | Memastikan klik tombol + menambah jumlah item di cart | Produk ada di cart dengan qty 1 | 1. Tambahkan produk ke cart 2. Buka `/cart` 3. Klik tombol `+` | Qty berubah menjadi 2 | Sesuai ekspektasi | Passed |
| 38 | Cart Qty Increase | TC_CRT_04_NEG | Memastikan tombol checkout tidak ada di cart kosong | Browser baru tanpa riwayat cart | 1. Buka halaman `/cart` | Tombol Checkout tidak ditemukan | Sesuai ekspektasi | Passed |
| 39 | Cart Qty Decrease | TC_CRT_05_POS | Memastikan klik tombol - mengurangi jumlah item di cart | Produk ada di cart dengan qty 2 | 1. Tambahkan produk ke cart 2. Buka `/cart` 3. Klik `+` 4. Klik `-` | Qty kembali menjadi 1 | Sesuai ekspektasi | Passed |
| 40 | Cart Qty Decrease | TC_CRT_05_NEG | Memastikan tombol - disabled saat qty sudah 1 (batas minimum) | Produk ada di cart dengan qty 1 | 1. Tambahkan produk ke cart 2. Buka `/cart` | Tombol `-` dalam keadaan disabled | Sesuai ekspektasi | Passed |
| 41 | Cart Subtotal | TC_CRT_06_POS | Memastikan subtotal menampilkan total harga yang benar | Produk "Rode NT1-A" ada di cart | 1. Tambahkan "Rode NT1-A" ke cart 2. Buka `/cart` | Subtotal mengandung nilai $240 | Sesuai ekspektasi | Passed |
| 42 | Cart Subtotal | TC_CRT_06_NEG | Memastikan subtotal berubah sesuai qty yang ditambah | Produk "Rode NT1-A" ada di cart dengan qty 2 | 1. Tambahkan "Rode NT1-A" ke cart 2. Buka `/cart` 3. Klik `+` | Subtotal mengandung nilai $480 | Sesuai ekspektasi | Passed |
| 43 | Cart Badge Navbar | TC_CRT_07_POS | Memastikan badge cart di navbar menampilkan jumlah item | Produk ditambahkan ke cart | 1. Buka halaman `/products` 2. Klik produk 3. Klik ADD TO CART | Badge navbar menampilkan angka "1" | Sesuai ekspektasi | Passed |
| 44 | Cart Badge Navbar | TC_CRT_07_NEG | Memastikan badge cart tidak tampil saat cart kosong | Browser baru tanpa riwayat cart | 1. Buka halaman `/cart` | Badge cart tidak tampil di navbar | Sesuai ekspektasi | Passed |
| 45 | Checkout Button | TC_CRT_08_POS | Memastikan tombol Checkout tampil saat cart memiliki item | Produk ada di cart | 1. Tambahkan produk ke cart 2. Buka `/cart` | Tombol Checkout tampil di halaman | Sesuai ekspektasi | Passed |
| 46 | Checkout Button | TC_CRT_08_NEG | Memastikan tombol Checkout tidak tampil saat cart kosong | Browser baru tanpa riwayat cart | 1. Buka halaman `/cart` | Tombol Checkout tidak ditemukan | Sesuai ekspektasi | Passed |
| 47 | Cart Qty Accumulated | TC_CRT_09_POS | Memastikan qty terakumulasi dalam satu baris bukan duplikat row | Produk ada di cart | 1. Tambahkan produk ke cart 2. Buka `/cart` 3. Klik `+` | Qty = 2 dalam satu baris yang sama | Sesuai ekspektasi | Passed |
| 48 | Cart Qty Accumulated | TC_CRT_09_NEG | Memastikan qty awal setelah add to cart adalah 1 | Produk baru ditambahkan ke cart | 1. Tambahkan produk ke cart 2. Buka `/cart` | Qty item = 1 | Sesuai ekspektasi | Passed |
| 49 | Cart Persist After Refresh | TC_CRT_10_POS | Memastikan cart tidak kosong setelah halaman di-refresh | Produk ada di cart | 1. Tambahkan produk ke cart 2. Buka `/cart` 3. Refresh halaman | Cart masih menampilkan item setelah refresh | Sesuai ekspektasi | Passed |
| 50 | Cart Persist After Refresh | TC_CRT_10_NEG | Memastikan cart tetap kosong setelah refresh jika belum ada item | Browser baru tanpa riwayat cart | 1. Buka `/cart` 2. Refresh halaman | Pesan "Your cart is empty" tetap tampil | Sesuai ekspektasi | Passed |
| 51 | Cart localStorage Clear | TC_CRT_11_POS | Memastikan cart menampilkan item yang telah ditambahkan | Produk ditambahkan ke cart | 1. Tambahkan produk ke cart 2. Buka `/cart` | Cart tidak kosong, item tampil | Sesuai ekspektasi | Passed |
| 52 | Cart localStorage Clear | TC_CRT_11_NEG | Memastikan cart kosong setelah localStorage dihapus | Produk ada di cart | 1. Tambahkan produk ke cart 2. Hapus localStorage 3. Buka `/cart` | Pesan "Your cart is empty" tampil | Sesuai ekspektasi | Passed |
| 53 | Remove Item | TC_CRT_12_POS | Memastikan item berhasil dihapus dari cart | Produk ada di cart | 1. Tambahkan produk ke cart 2. Buka `/cart` 3. Klik tombol hapus (🗑️) | Pesan "Your cart is empty" tampil | Sesuai ekspektasi | Passed |
| 54 | Remove Item | TC_CRT_12_NEG | Memastikan tombol hapus tidak ada saat cart kosong | Browser baru tanpa riwayat cart | 1. Buka halaman `/cart` | Tombol hapus tidak ditemukan | Sesuai ekspektasi | Passed |
| 55 | Delete Multiple Items | TC_CRT_13_POS | Memastikan setelah hapus 1 dari 2 produk cart masih memiliki sisa | 2 produk berbeda ada di cart | 1. Tambahkan 2 produk berbeda ke cart 2. Buka `/cart` 3. Klik tombol hapus pada produk pertama | Cart masih menampilkan 1 item | Sesuai ekspektasi | Passed |
| 56 | Delete Multiple Items | TC_CRT_13_NEG | Memastikan cart kosong setelah semua produk dihapus satu per satu | 2 produk berbeda ada di cart | 1. Tambahkan 2 produk berbeda ke cart 2. Buka `/cart` 3. Hapus produk pertama 4. Hapus produk kedua | Pesan "Your cart is empty" tampil | Sesuai ekspektasi | Passed |
