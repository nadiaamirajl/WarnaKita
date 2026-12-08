import re
from flask import Blueprint, render_template, request, flash
from utils.cvd import simulate_rgb

from utils.color_utils import (
    hex_to_rgb,
    get_color_pairs,
    rgb_distance
)
palette_bp = Blueprint("palette_checker", __name__)

# Warna awal yang ditampilkan ketika halaman pertama kali dibuka
DEFAULT_COLORS = [
    "#E87569",
    "#80B69A",
    "#6D91BD",
    "#E9C96F"
]


# Jenis simulasi CVD yang diperbolehkan
SUPPORTED_CVD = [
    "protanopia",
    "deuteranopia",
    "tritanopia"
]


# Ambang heuristik awal
DIFFICULT_THRESHOLD = 50
CAUTION_THRESHOLD = 100

# 1. VALIDASI WARNA
# ==================================================

def validate_colors(colors):

    colors = [
        color.strip().upper()
        for color in colors
        if color and color.strip()
    ]

    if len(colors) < 2:
        raise ValueError("Minimal harus memilih 2 warna.")

    if len(colors) > 6:
        raise ValueError("Maksimal hanya boleh memilih 6 warna.")

    hex_pattern = r"^#[0-9A-F]{6}$"

    for color in colors:
        if not re.fullmatch(hex_pattern, color):
            raise ValueError(f"Format warna {color} tidak valid.")

    return colors

# 2. MENGUBAH RGB MENJADI HEX
# ==================================================

def rgb_to_hex(rgb):

    channels = [
        max(0, min(255, round(float(value))))
        for value in rgb
    ]

    return "#{:02X}{:02X}{:02X}".format(*channels)

#ROUTE UTAMA
@palette_bp.route("/palette-checker", methods=["GET", "POST"])
def page():
    if request.method == "POST":
        # TODO ANGGOTA 3:
        # Ambil 2-6 warna HEX, simulasikan dengan simulate_rgb(),
        # bandingkan pasangan, lalu kirim hasil analisis ke template.
        flash("Color picker sudah tersedia. Lengkapi analisis pasangan warna di routes/palette_checker.py.")
    return render_template("palette_checker.html")


