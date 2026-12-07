# WarnaKita
### Color Accessibility Toolkit

**WarnaKita** adalah website yang dikembangkan untuk membantu meningkatkan aksesibilitas warna bagi penyandang buta warna (Color Vision Deficiency/CVD) serta membantu pengguna membuat konten visual yang lebih mudah dipahami oleh semua orang.


<img width="1315" height="695" alt="Screenshot 2026-12-07 at 14 19 14" src="https://github.com/user-attachments/assets/323bd1f5-2466-43fc-8a64-0e0197947553" />

## Latar Belakang Masalah

Banyak informasi digital seperti grafik, diagram, infografis, dan materi pembelajaran menggunakan warna sebagai pembeda informasi. Namun, kombinasi warna tertentu, seperti merah dan hijau, dapat sulit dibedakan oleh penyandang buta warna (Color Vision Deficiency/CVD).

Secara global, diperkirakan sekitar 350 juta orang mengalami CVD, dengan prevalensi sekitar 1 dari 12 laki-laki dan 1 dari 200 perempuan (NC State University Libraries, 2021). Di Indonesia, penelitian Tarawifa et al. (2025) terhadap 672 siswa SMA juga menemukan bahwa 3,6% responden mengalami CVD.

Permasalahan ini dapat berdampak pada pemahaman informasi digital, misalnya ketika grafik, peta, atau indikator status hanya mengandalkan warna tanpa label maupun pembeda tambahan (Level Access, n.d.).

Oleh karena itu, diperlukan alat bantu untuk mengenali, mengevaluasi, menyimulasikan, dan menyesuaikan penggunaan warna pada media digital melalui WarnaKita, sebuah Color Accessibility Toolkit yang bertujuan meningkatkan aksesibilitas informasi visual bagi penyandang buta warna.

## Solusi

WarnaKita menyediakan empat fitur utama yang membantu pengguna:

- Mengidentifikasi warna pada gambar.
- Melihat simulasi tampilan gambar bagi penyandang buta warna.
- Mengevaluasi kombinasi warna yang digunakan.
- Mengganti warna pada gambar agar lebih mudah dibedakan.

Keempat fitur dapat digunakan secara mandiri sesuai dengan kebutuhan pengguna.

## Target Pengguna

- Mahasiswa dan pelajar, khususnya penyandang buta warna.
- Dosen atau guru yang membuat materi pembelajaran.
- Desainer grafis dan pembuat konten digital.
- Pengguna yang ingin membuat media visual lebih inklusif.

## Fitur Utama

### 1. Color Identifier

Membantu pengguna mengidentifikasi warna pada gambar berdasarkan titik yang dipilih.

**Fungsionalitas:**
- Mengunggah gambar atau menggunakan gambar contoh.
- Mengidentifikasi warna berdasarkan piksel yang dipilih.
- Menampilkan perkiraan nama warna, kode RGB, dan HEX.
- Menyalin kode RGB dan HEX.

**Cara penggunaan:**
1. Buka fitur Color Identifier.
2. Unggah gambar atau gunakan gambar contoh yang tersedia.
3. Klik bagian gambar yang ingin diketahui warnanya.
4. Lihat informasi nama warna, RGB, dan HEX pada panel hasil.
5. Salin kode warna apabila diperlukan.

### 2. CVD Simulator

Membantu pengguna memahami bagaimana warna dapat terlihat bagi penyandang gangguan penglihatan warna.

**Fungsionalitas:**
- Mengunggah gambar untuk disimulasikan.
- Memilih jenis gangguan penglihatan warna, yaitu Protanopia, Deuteranopia, dan Tritanopia.
- Membandingkan gambar asli dengan hasil simulasi.

**Cara penggunaan:**
1. Buka fitur CVD Simulator.
2. Unggah gambar yang ingin disimulasikan.
3. Pilih jenis gangguan penglihatan warna.
4. Jalankan simulasi.
5. Bandingkan gambar asli dengan hasil simulasi.

### 3. Palette Checker

Membantu pengguna mengevaluasi kombinasi warna yang berpotensi sulit dibedakan oleh penyandang gangguan penglihatan warna.

**Fungsionalitas:**
- Memilih kombinasi 2–6 warna.
- Menambahkan atau menghapus warna pada palet.
- Memilih jenis gangguan penglihatan warna untuk pemeriksaan.
- Mengidentifikasi pasangan warna yang berpotensi sulit dibedakan.
- Menampilkan hasil analisis palet warna.

**Cara penggunaan:**
1. Buka fitur Palette Checker.
2. Tentukan kombinasi warna yang ingin diperiksa.
3. Pilih jenis gangguan penglihatan warna.
4. Jalankan analisis palet.
5. Perhatikan hasil pemeriksaan dan pasangan warna yang berpotensi sulit dibedakan.

### 4. Color Replacer

Membantu pengguna mengganti warna tertentu pada gambar dengan warna alternatif yang sesuai dengan kebutuhan.

**Fungsionalitas:**
- Mengunggah gambar yang ingin disesuaikan.
- Menentukan warna asal dan warna pengganti.
- Mengatur toleransi kemiripan warna.
- Membandingkan gambar sebelum dan sesudah perubahan.
- Mengunduh gambar hasil perubahan.

**Cara penggunaan:**
1. Buka fitur Color Replacer.
2. Unggah gambar yang ingin disesuaikan.
3. Pilih warna asal yang ingin diganti.
4. Tentukan warna pengganti.
5. Atur tingkat toleransi kemiripan warna.
6. Jalankan proses penggantian warna.
7. Bandingkan hasil perubahan dan unduh gambar apabila diperlukan.

## Fitur Pendukung

Selain empat fitur utama, WarnaKita menyediakan beberapa fitur pendukung untuk meningkatkan pengalaman pengguna:

- **Landing Page** — Memperkenalkan WarnaKita dan membantu pengguna menemukan fitur yang sesuai dengan kebutuhannya.
- **How It Works** — Panduan penggunaan setiap fitur melalui tab interaktif yang berisi langkah-langkah penggunaan.
- **Frequently Asked Questions (FAQ)** — Menyediakan jawaban atas pertanyaan umum mengenai WarnaKita, gangguan penglihatan warna, dan batasan aplikasi.
- **Responsive Design** — Tampilan website yang menyesuaikan ukuran layar desktop, tablet, dan perangkat seluler.
- **Interactive UI** — Antarmuka interaktif dengan animasi dan transisi untuk meningkatkan pengalaman pengguna.
- **Reduced Motion Support** — Mendukung preferensi pengguna yang ingin mengurangi animasi pada perangkatnya.

## Tech Stack

| Teknologi | Kegunaan |
|---|---|
| Python | Bahasa pemrograman utama untuk logika aplikasi dan pengolahan data. |
| Flask | Framework backend untuk mengatur routing dan komunikasi antara frontend dan backend. |
| HTML | Membangun struktur halaman website. |
| CSS | Mengatur desain, layout, animasi, dan tampilan responsif. |
| JavaScript | Menangani interaksi pengguna dan pembaruan tampilan secara dinamis. |
| Pillow | Memproses gambar dan informasi warna pada piksel. |
| NumPy | Mendukung operasi numerik dalam pengolahan gambar dan warna. |
| Jinja2 | Menghubungkan data backend dengan template HTML. |
| Git & GitHub | Version control dan kolaborasi pengembangan project. |

## Struktur Project

```text
WarnaKita/
├── routes/              # Routing dan logika backend setiap fitur
├── templates/           # Template HTML halaman website
├── static/
│   ├── css/             # Styling dan responsive design
│   ├── js/              # Interaksi frontend
│   └── images/          # Ikon dan aset visual
├── tests/               # Pengujian fungsionalitas aplikasi
├── utils/               # Fungsi pendukung pengolahan data
├── app.py               # Entry point aplikasi Flask
├── requirements.txt     # Daftar dependensi
└── README.md            # Dokumentasi project
```

## Cara Menjalankan Project

### Prasyarat

Pastikan perangkat telah memiliki:

- Python 3
- pip
- Git
- Web browser

### Instalasi

**1. Clone repository**

```bash
git clone https://github.com/nadiaamirajl/WarnaKita.git
```

**2. Masuk ke direktori project**

```bash
cd WarnaKita
```

**3. Buat virtual environment**

```bash
python3 -m venv .venv
```

**4. Aktifkan virtual environment**

macOS/Linux:

```bash
source .venv/bin/activate
```

Windows (Command Prompt):

```bash
.venv\Scripts\activate
```

**5. Install seluruh dependensi**

```bash
pip install -r requirements.txt
```

**6. Jalankan aplikasi**

```bash
python app.py
```

**7. Buka aplikasi melalui browser**

Akses alamat lokal berikut:

```text
http://127.0.0.1:5000/
```

## Testing

Pengujian dilakukan untuk memastikan fitur aplikasi dapat berjalan sesuai dengan fungsinya, termasuk pemrosesan gambar, validasi input, pengolahan warna, dan respons aplikasi terhadap input yang tidak valid.

Untuk menjalankan pengujian berbasis `unittest`, gunakan perintah berikut:

```bash
python -m unittest discover -s tests -v
```

## Batasan Aplikasi

- WarnaKita merupakan alat bantu aksesibilitas warna, bukan alat diagnosis medis untuk mendeteksi buta warna.
- Nama warna yang ditampilkan oleh Color Identifier merupakan hasil pendekatan berdasarkan kemiripan nilai RGB.
- Hasil CVD Simulator merupakan representasi simulasi dan tidak sepenuhnya menggambarkan pengalaman visual setiap individu.
- Hasil Palette Checker merupakan referensi awal dan tidak menjamin bahwa suatu palet telah memenuhi seluruh standar aksesibilitas.
- Hasil Color Replacer bergantung pada warna asal, warna pengganti, dan tingkat toleransi yang dipilih pengguna.
- Penggunaan warna sebaiknya tetap didukung dengan teks, label, simbol, pola, dan kontras yang memadai untuk meningkatkan aksesibilitas informasi visual.

## Pembagian Tugas

| Anggota | Tanggung Jawab |
|---|---|
| Jofia | Color Identifier & landing page. |
| Fabyan | CVD Simulator. |
| Jeannette | Palette Checker. |
| Lionel | Color Replacer. |

## Referensi

- NC State University Libraries. (2021).
- Tarawifa et al. (2025).
- Level Access. (n.d.).

---

**WarnaKita — Colors for Everyone.**

*Color should include everyone.*
