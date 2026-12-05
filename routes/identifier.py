# Library untuk membaca dan mengolah gambar
import base64
import binascii
from io import BytesIO

from flask import Blueprint, render_template, request, jsonify
from PIL import Image, ImageColor, UnidentifiedImageError

# Menggunakan helper 
from utils.image_io import load_image
from utils.color_utils import rgb_to_hex, rgb_distance


# Membuat Blueprint untuk fitur Color Identifier
identifier_bp = Blueprint("identifier", __name__)


def get_color_name(rgb):
    """Mencari nama warna standar yang paling dekat dengan RGB."""

    # Menyiapkan variabel untuk menyimpan warna dengan jarak terkecil
    closest_name = None
    smallest_distance = float("inf")

    # Membandingkan RGB piksel dengan seluruh warna standar CSS
    for name, value in ImageColor.colormap.items():
        named_rgb = ImageColor.getrgb(value)[:3]

        # Menghitung jarak RGB menggunakan Euclidean Distance
        distance = rgb_distance(rgb, named_rgb)

        # Menyimpan warna yang memiliki jarak paling kecil
        if distance < smallest_distance:
            smallest_distance = distance
            closest_name = name

    # Mengembalikan nama warna dalam format yang lebih rapi
    return closest_name.replace("grey", "gray").title()


def load_canvas_image(data_url):
    """Membaca gambar dari canvas dalam bentuk data URL."""

    # Memisahkan informasi format gambar dan data Base64
    header, separator, encoded = data_url.partition(",")

    # Memastikan format gambar adalah PNG atau JPEG
    if not separator or not header.lower().startswith(
        ("data:image/png;base64", "data:image/jpeg;base64")
    ):
        raise ValueError("Gambar tidak valid.")

    try:
        # Mengubah data Base64 menjadi bytes
        image_bytes = base64.b64decode(encoded, validate=True)

        # Membaca gambar menggunakan Pillow
        image = Image.open(BytesIO(image_bytes))
        image.load()

        # Mengubah gambar ke format RGB
        return image.convert("RGB")

    except (binascii.Error, UnidentifiedImageError, OSError, ValueError):
        raise ValueError("Gambar tidak dapat dibaca.")


@identifier_bp.route("/identifier", methods=["GET", "POST"])
def page():

    # GET: Menampilkan halaman Color Identifier
    if request.method == "GET":
        return render_template("identifier.html")

    try:
        # Mengambil file gambar yang diunggah pengguna
        uploaded_file = request.files.get("image")

        if uploaded_file and uploaded_file.filename:
            # Membaca gambar upload menggunakan helper image_io
            image = load_image(uploaded_file)

        else:
            # Jika tidak ada upload, membaca gambar dari canvas
            image_data = request.form.get("image_data", "")
            image = load_canvas_image(image_data)

        # Mengambil koordinat piksel yang dipilih pengguna
        x = int(request.form.get("x", ""))
        y = int(request.form.get("y", ""))

        # Memastikan koordinat berada di dalam ukuran gambar
        if not (0 <= x < image.width and 0 <= y < image.height):
            raise ValueError("Titik warna berada di luar gambar.")

        # Mengambil nilai RGB dari piksel yang dipilih
        rgb = image.getpixel((x, y))

        # Menyusun hasil identifikasi warna
        result = {
            "name": get_color_name(rgb),
            "rgb": f"({rgb[0]}, {rgb[1]}, {rgb[2]})",
            "hex": rgb_to_hex(rgb)
        }

        # Mengirim hasil ke frontend dalam format JSON
        return jsonify(result)

    except (ValueError, TypeError) as error:
        # Mengirim pesan error jika proses identifikasi gagal
        return jsonify({"error": str(error)}), 400