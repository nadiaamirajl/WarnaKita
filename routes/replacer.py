from flask import Blueprint, render_template, request, flash
replacer_bp = Blueprint("replacer", __name__)

@replacer_bp.route("/replacer", methods=["GET", "POST"])
def page():
    if request.method == "POST":
        # TODO ANGGOTA 4:
        # Baca gambar, warna target/pengganti, dan toleransi.
        # Ganti piksel yang sesuai, tampilkan before-after, dan sediakan download.
        flash("Preview dan kontrol warna sudah tersedia. Lengkapi penggantian piksel di routes/replacer.py.")
    return render_template("replacer.html")
