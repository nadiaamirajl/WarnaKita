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

# 3. SIMULASI SETIAP WARNA
# ==================================================

def simulate_palette(colors, cvd_type):

    simulated_colors = []

    for color in colors:

        # HEX menjadi RGB
        rgb = hex_to_rgb(color)

        # Simulasi CVD
        simulated_rgb = tuple(
            simulate_rgb(rgb, cvd_type)
        )

        simulated_colors.append({
            "original_hex": color,
            "original_rgb": rgb,
            "simulated_rgb": simulated_rgb,
            "simulated_hex": rgb_to_hex(simulated_rgb)
        })

    return simulated_colors

# 4. EVALUASI JARAK RGB
# ==================================================

def evaluate_distance(distance):

    if distance < DIFFICULT_THRESHOLD:

        return {
            "level": "danger",
            "label": "Berpotensi sulit dibedakan",
            "message": (
                "Kedua warna memiliki jarak RGB yang kecil "
                "setelah simulasi CVD."
            )
        }

    elif distance < CAUTION_THRESHOLD:

        return {
            "level": "warning",
            "label": "Perlu diperhatikan",
            "message": (
                "Kedua warna mungkin masih sulit dibedakan "
                "dalam kondisi tertentu."
            )
        }

    else:

        return {
            "level": "success",
            "label": "Relatif lebih mudah dibedakan",
            "message": (
                "Kedua warna memiliki jarak RGB yang lebih besar "
                "setelah simulasi CVD."
            )
        }

# 5. MEMBANDINGKAN SETIAP PASANGAN WARNA
# ==================================================

def analyze_pairs(colors, simulated_colors):

    # Mengambil RGB hasil simulasi
    rgb_values = [
        item["simulated_rgb"]
        for item in simulated_colors
    ]

    # Memberikan indeks pada setiap warna
    indexed_colors = list(enumerate(rgb_values))

    # Membuat seluruh kombinasi pasangan warna
    pairs = get_color_pairs(indexed_colors)

    pair_results = []

    for (index1, rgb1), (index2, rgb2) in pairs:

        # Menghitung jarak RGB hasil simulasi
        distance = rgb_distance(rgb1, rgb2)

        # Menentukan evaluasi
        evaluation = evaluate_distance(distance)

        pair_results.append({

            "color1": colors[index1],
            "color2": colors[index2],

            "simulated_hex1":
                simulated_colors[index1]["simulated_hex"],

            "simulated_hex2":
                simulated_colors[index2]["simulated_hex"],

            "distance": round(distance, 2),

            **evaluation
        })

    return pair_results

#ROUTE UTAMA
@palette_bp.route("/palette-checker", methods=["GET", "POST"])
def page():

    if request.method == "POST":

        # Mengambil semua warna dari form
        raw_colors = request.form.getlist("colors")

        # Mengambil jenis CVD
        cvd_type = request.form.get(
            "cvd_type",
            "deuteranopia"
        ).lower()

        try:

            # Validasi jumlah dan format warna
            colors = validate_colors(raw_colors)

            # Validasi jenis CVD
            if cvd_type not in SUPPORTED_CVD:
                raise ValueError("Jenis simulasi CVD tidak valid.")

            # Simulasi semua warna
            simulated_colors = simulate_palette(
                colors,
                cvd_type
            )

            # Membandingkan semua pasangan
            pair_results = analyze_pairs(
                colors,
                simulated_colors
            )

            # Mengirim hasil ke HTML
            return render_template(
                "palette_checker.html",

                selected_colors=colors,
                selected_cvd=cvd_type,

                simulated_colors=simulated_colors,
                pair_results=pair_results,

                analyzed=True
            )

        except ValueError as error:

            flash(str(error), "error")

            return render_template(
                "palette_checker.html",

                selected_colors=DEFAULT_COLORS,
                selected_cvd=cvd_type,

                analyzed=False
            )

    # Tampilan pertama kali halaman dibuka
    return render_template(
        "palette_checker.html",

        selected_colors=DEFAULT_COLORS,
        selected_cvd="deuteranopia",

        analyzed=False
    )

