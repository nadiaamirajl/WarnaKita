# 🎨 WarnaKita
### Color Accessibility Toolkit

**WarnaKita** adalah website yang dikembangkan untuk membantu meningkatkan aksesibilitas warna bagi penyandang buta warna (Color Vision Deficiency/CVD) serta membantu pengguna membuat konten visual yang lebih mudah dipahami oleh semua orang.

**Latar Belakang Masalah**
Banyak informasi digital seperti grafik, diagram, infografis, dan materi pembelajaran menggunakan warna sebagai pembeda informasi. Namun, kombinasi warna tertentu, seperti merah dan hijau, dapat sulit dibedakan oleh penyandang buta warna (Color Vision Deficiency/CVD). Secara global, diperkirakan sekitar 350 juta orang mengalami CVD, dengan prevalensi sekitar 1 dari 12 laki-laki dan 1 dari 200 perempuan (NC State University Libraries, 2021). Di Indonesia, penelitian Tarawifa et al. (2025) terhadap 672 siswa SMA juga menemukan bahwa 3,6% responden mengalami CVD. Permasalahan ini dapat berdampak pada pemahaman informasi digital, misalnya ketika grafik, peta, atau indikator status hanya mengandalkan warna tanpa label maupun pembeda tambahan (Level Access, n.d.). Oleh karena itu, diperlukan alat bantu yang dapat membantu mengenali, mengevaluasi, menyimulasikan, dan menyesuaikan penggunaan warna pada media digital melalui WarnaKita, sebuah Color Accessibility Toolkit yang bertujuan meningkatkan aksesibilitas informasi visual bagi penyandang buta warna.

**Solusi**
- WarnaKita menyediakan empat tools yang membantu pengguna:
- Mengidentifikasi warna pada gambar.
- Melihat simulasi tampilan gambar bagi penyandang buta warna.
- Mengevaluasi kombinasi warna yang digunakan.
- Mengganti warna pada gambar agar lebih mudah dibedakan.

**Target Pengguna**
- Mahasiswa dan pelajar, khususnya penyandang buta warna.
- Dosen atau guru yang membuat materi pembelajaran.
- Desainer grafis dan pembuat konten digital.
- Pengguna yang ingin membuat media visual lebih inklusif.

## ✨ Fitur
1. **Color Identifier** — Mengidentifikasi warna pada gambar yang diunggah, termasuk nama warna, kode RGB, dan HEX.
2. **CVD Simulator** — Mensimulasikan bagaimana gambar terlihat oleh orang dengan berbagai jenis buta warna.
3. **Color Palette Checker** — Menganalisis kombinasi warna untuk mengetahui apakah terdapat warna yang berpotensi sulit dibedakan.
4. **Color Replacer** — Mengganti warna tertentu pada gambar dengan warna alternatif agar lebih mudah dibedakan.

## 🛠️ Tech Stack
- Python
- Flask
- HTML & CSS
- JavaScript
- Pillow
- NumPy

## 📁 Struktur Project
- `routes/` — Backend routes for each feature.
- `templates/` — HTML pages.
- `static/` — CSS, JavaScript, and static assets.
- `tests/` — Program testing.
- `utils/` — Shared utility functions.
- `app.py` — Main application.

## 🚀 Cara menjalankan project

1. Clone repository ini ke komputer.
2. Buka folder project melalui terminal.
3. Install seluruh library yang dibutuhkan:
pip install -r requirements.txt
4. Jalankan aplikasi:
python app.py
5. Buka alamat lokal yang muncul pada terminal melalui browser.

## 👥 Pembagian Tugas

- Jofia — Color Identifier
- Fabyan — CVD Simulator
- Jeannette — Color Palette Checker
- Lionel — Color Replacer

**WarnaKita — Colors for Everyone.**
