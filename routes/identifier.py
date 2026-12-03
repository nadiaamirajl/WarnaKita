from flask import Blueprint, render_template, request, flash
identifier_bp = Blueprint("identifier", __name__)

@identifier_bp.route("/identifier", methods=["GET", "POST"])
def page():
    if request.method == "POST":
        # TODO ANGGOTA 1:
        # Ambil file + koordinat x/y, baca piksel dengan Pillow,
        # lalu kirim hasil nama warna, RGB, dan HEX ke template.
        flash("Preview dan pemilihan piksel sudah tersedia. Lengkapi pembacaan piksel di routes/identifier.py.")
    return render_template("identifier.html")
