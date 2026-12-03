from flask import Blueprint, render_template, request, flash
palette_bp = Blueprint("palette_checker", __name__)

@palette_bp.route("/palette-checker", methods=["GET", "POST"])
def page():
    if request.method == "POST":
        # TODO ANGGOTA 3:
        # Ambil 2-6 warna HEX, simulasikan dengan simulate_rgb(),
        # bandingkan pasangan, lalu kirim hasil analisis ke template.
        flash("Color picker sudah tersedia. Lengkapi analisis pasangan warna di routes/palette_checker.py.")
    return render_template("palette_checker.html")
