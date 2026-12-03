# WarnaKita — Starter Project Rev. 2

Starter project Flask dengan tampilan yang sudah disesuaikan dengan UI concept WarnaKita. Homepage, navbar, layout empat halaman fitur, preview upload, dan interaksi dasar sudah disiapkan. **Fungsi pemrosesan utama pada empat fitur masih perlu dilengkapi anggota masing-masing.**

## Cara menjalankan di Mac

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python app.py
```

Buka `http://127.0.0.1:5000`.

Jalankan test awal:
```bash
pytest
```

## Pembagian tugas

| Anggota | File utama |
|---|---|
| 1 — Color Identifier | `routes/identifier.py`, `templates/identifier.html`, `static/js/identifier.js` |
| 2 — CVD Simulator | `routes/simulator.py`, `templates/simulator.html`, `static/js/simulator.js` |
| 3 — Palette Checker | `routes/palette_checker.py`, `templates/palette_checker.html`, `static/js/palette_checker.js` |
| 4 — Color Replacer | `routes/replacer.py`, `templates/replacer.html`, `static/js/replacer.js` |

Masing-masing anggota menyelesaikan backend, output hasil, validasi input, dan testing fiturnya. Struktur HTML/CSS serta interaksi preview awal sudah disediakan sebagai fondasi.

## Helper yang sudah tersedia

### Membaca upload gambar
```python
from utils.image_io import load_image
image = load_image(request.files["image"])
```

### Simulasi satu warna — A3
```python
from utils.cvd import simulate_rgb
result = simulate_rgb((255, 0, 0), "deuteranopia")
```

### Simulasi satu gambar — A2
```python
from utils.cvd import simulate_image
result = simulate_image(image, "protanopia")
```

Jenis CVD: `protanopia`, `deuteranopia`, `tritanopia`.

### Helper warna — A3
```python
from utils.color_utils import hex_to_rgb, get_color_pairs, rgb_distance
red = hex_to_rgb("#FF0000")
pairs = get_color_pairs([red, (0, 255, 0), (0, 0, 255)])
distance = rgb_distance(pairs[0][0], pairs[0][1])
```

`rgb_distance` adalah heuristik RGB sederhana untuk prototype, bukan standar aksesibilitas resmi.

## Tugas per anggota

### A1 — Color Identifier
- Preview upload dan klik piksel sudah disiapkan di `identifier.js`.
- Lengkapi route untuk membaca upload dan koordinat piksel.
- Tampilkan nama warna terdekat, RGB, dan HEX. Saat ini JavaScript menampilkan RGB/HEX sementara di browser; backend perlu divalidasi dan dihubungkan agar hasil final berasal dari proses server.
- Tambahkan validasi koordinat dan format file.

### A2 — CVD Simulator
- Preview gambar asli dan pilihan CVD sudah tersedia.
- Hubungkan route dengan `load_image()` dan `simulate_image()`.
- Tampilkan gambar hasil simulasi, idealnya berdampingan dengan gambar asli.
- Tambahkan tombol download PNG.

### A3 — Palette Checker
- Empat color picker awal dan tombol tambah warna (maksimal enam) sudah tersedia.
- Ambil nilai HEX dari form.
- Buat pasangan dengan `get_color_pairs()`.
- Simulasikan warna dengan `simulate_rgb()`.
- Bandingkan hasilnya dengan `rgb_distance()` dan tampilkan hasil analisis.
- Tentukan ambang heuristik setelah pengujian; jangan mengklaim sebagai standar WCAG atau jaminan aksesibilitas.

### A4 — Color Replacer
- Upload preview, input warna target/pengganti, dan slider toleransi sudah tersedia.
- Hubungkan route dengan helper upload.
- Gunakan NumPy untuk mencari piksel dalam toleransi.
- Tampilkan hasil before-after dan sediakan download PNG.

## File bersama — jangan diedit tanpa koordinasi

- `app.py`: aplikasi utama dan pendaftaran Blueprint.
- `templates/base.html`: navbar dan kerangka semua halaman.
- `templates/index.html`: homepage.
- `static/css/style.css`: desain visual global.
- `utils/cvd.py`: fungsi transformasi CVD untuk A2 dan A3.
- `utils/image_io.py`: helper upload gambar.
- `utils/color_utils.py`: helper HEX/RGB dan pasangan warna.

## GitHub workflow

1. Buat branch masing-masing:
   - `feature/color-identifier`
   - `feature/cvd-simulator`
   - `feature/palette-checker`
   - `feature/color-replacer`
2. Kerjakan file sesuai pembagian.
3. Commit dan push ke branch masing-masing.
4. Buat Pull Request ke `main`.
5. Hindari mengubah file bersama tanpa koordinasi.

## Batasan prototype

- Format gambar: PNG, JPG, JPEG.
- Maksimal upload: 5 MB.
- Tidak ada login, database, atau penyimpanan permanen.
- Simulasi CVD adalah perkiraan visual, bukan diagnosis medis.
- Palette Checker menggunakan metrik heuristik sederhana, bukan sertifikasi aksesibilitas.

## Checklist selesai

- [ ] Semua halaman bisa dibuka.
- [ ] Setiap fitur menerima input dengan benar.
- [ ] Fungsi utama berjalan dan output tampil.
- [ ] Input tidak valid ditangani dengan pesan yang jelas.
- [ ] Hasil dapat diunduh jika relevan.
- [ ] Testing fitur selesai.
- [ ] Seluruh fitur berhasil diintegrasikan.
- [ ] README dan video demo selesai.
