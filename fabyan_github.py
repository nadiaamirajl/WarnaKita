import base64
from io import BytesIO

from flask import Blueprint, jsonify, render_template, request
from PIL import Image

from utils.cvd import simulate_image
from utils.image_io import load_image

simulator_bp = Blueprint("simulator", __name__)

VALID_CVD_TYPES = {"protanopia", "deuteranopia", "tritanopia"}
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg"}
MAX_FILE_SIZE_BYTES = 5 * 1024 * 1024  # 5 MB


def _has_allowed_extension(filename: str) -> bool:
    if not filename or "." not in filename:
        return False
    ext = filename.rsplit(".", 1)[1].lower()
    return ext in ALLOWED_EXTENSIONS


def _image_to_data_url(img: Image.Image, fmt: str = "PNG") -> str:
    buffer = BytesIO()
    save_format = "PNG" if fmt.upper() not in {"PNG", "JPEG", "JPG"} else ("JPEG" if fmt.upper() == "JPG" else fmt.upper())
    if save_format == "JPEG" and img.mode in ("RGBA", "P"):
        img = img.convert("RGB")
    img.save(buffer, format=save_format)
    encoded = base64.b64encode(buffer.getvalue()).decode("utf-8")
    mime = "image/jpeg" if save_format == "JPEG" else "image/png"
    return f"data:{mime};base64,{encoded}"


def process_cvd_simulation(file_storage, cvd_type: str) -> dict:
    """
    Membaca gambar input, menjalankan simulasi CVD tanpa mengubah ukuran gambar,
    dan mengembalikan data URL gambar asli serta hasil simulasi.
    """
    orig_img = load_image(file_storage)
    if not isinstance(orig_img, Image.Image):
        orig_img = Image.open(file_storage)

    orig_size = orig_img.size  # (width, height)
    sim_img = simulate_image(orig_img.copy(), cvd_type)
    if not isinstance(sim_img, Image.Image):
        sim_img = Image.fromarray(sim_img)

    # Pastikan ukuran gambar hasil simulasi tetap sama dengan gambar asli
    if sim_img.size != orig_size:
        sim_img = sim_img.resize(orig_size, Image.Resampling.NEAREST)

    return {
        "cvd_type": cvd_type,
        "width": orig_size[0],
        "height": orig_size[1],
        "original_image": _image_to_data_url(orig_img, "PNG"),
        "simulated_image": _image_to_data_url(sim_img, "PNG"),
    }


@simulator_bp.route("/simulator", methods=["GET"])
def simulator_page():
    return render_template("simulator.html")


@simulator_bp.route("/api/simulator/simulate", methods=["POST"])
def simulate_cvd():
    if "image" not in request.files:
        return jsonify({"error": "File gambar wajib diunggah."}), 400

    file = request.files["image"]
    if not file or file.filename == "":
        return jsonify({"error": "Nama file gambar tidak valid."}), 400

    if not _has_allowed_extension(file.filename):
        return jsonify({"error": "Format gambar harus PNG, JPG, atau JPEG."}), 400

    # Cek ukuran file maksimal 5 MB
    file.stream.seek(0, 2)
    file_size = file.stream.tell()
    file.stream.seek(0)
    if file_size > MAX_FILE_SIZE_BYTES:
        return jsonify({"error": "Ukuran gambar maksimal 5 MB."}), 400

    cvd_type = (request.form.get("cvd_type") or "").strip().lower()
    if cvd_type not in VALID_CVD_TYPES:
        return jsonify({
            "error": "Jenis simulasi CVD tidak valid. Pilih protanopia, deuteranopia, atau tritanopia."
        }), 400

    try:
        result = process_cvd_simulation(file, cvd_type)
        return jsonify(result), 200
    except Exception as exc:
        return jsonify({"error": f"Gagal memproses simulasi gambar: {exc}"}), 500