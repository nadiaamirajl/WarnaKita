import re
from flask import Blueprint, render_template, request, flash
from utils.cvd import simulate_rgb

from utils.color_utils import (
    hex_to_rgb,
    get_color_pairs,
    rgb_distance
)
palette_bp = Blueprint("palette_checker", __name__)


#ROUTE UTAMA
@palette_bp.route("/palette-checker", methods=["GET", "POST"])
def page():
    if request.method == "POST":
        # TODO ANGGOTA 3:
        # Ambil 2-6 warna HEX, simulasikan dengan simulate_rgb(),
        # bandingkan pasangan, lalu kirim hasil analisis ke template.
        flash("Color picker sudah tersedia. Lengkapi analisis pasangan warna di routes/palette_checker.py.")
    return render_template("palette_checker.html")


