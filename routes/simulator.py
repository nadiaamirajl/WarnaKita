from io import BytesIO

from flask import Blueprint, jsonify, render_template, request, send_file
from PIL import Image, UnidentifiedImageError

from utils.cvd import CVD_MATRICES, simulate_image
from utils.image_io import load_image

simulator_bp = Blueprint("simulator", __name__)
MAX_UPLOAD_BYTES = 4 * 1024 * 1024
MAX_PIXELS = 12_000_000
MAX_DIMENSION = 1024


@simulator_bp.route("/simulator", methods=["GET", "POST"])
def page():
    if request.method == "GET":
        return render_template("simulator.html")

    cvd_type = request.form.get("cvd_type", "").strip().lower()
    if cvd_type not in CVD_MATRICES:
        return jsonify(error="Jenis simulasi CVD tidak valid."), 400

    uploaded = request.files.get("image")
    if not uploaded or not uploaded.filename:
        return jsonify(error="Pilih gambar terlebih dahulu."), 400

    try:
        uploaded.stream.seek(0, 2)
        size = uploaded.stream.tell()
        uploaded.stream.seek(0)
        if size > MAX_UPLOAD_BYTES:
            raise ValueError("Ukuran gambar maksimal 4 MB.")

        # Periksa dimensi sebelum membaca seluruh piksel.
        with Image.open(uploaded.stream) as probe:
            if probe.width * probe.height > MAX_PIXELS:
                raise ValueError("Resolusi gambar maksimal 12 megapiksel.")
        uploaded.stream.seek(0)

        image = load_image(uploaded)
        # Batasi ukuran keluaran agar pemrosesan dan download tetap ringan.
        image.thumbnail((MAX_DIMENSION, MAX_DIMENSION), Image.Resampling.LANCZOS)
        result = simulate_image(image, cvd_type)

        buffer = BytesIO()
        result.save(buffer, format="PNG")
        buffer.seek(0)
        return send_file(buffer, mimetype="image/png", download_name=f"warnakita-{cvd_type}.png")
    except (ValueError, OSError, UnidentifiedImageError, Image.DecompressionBombError) as exc:
        message = str(exc) if isinstance(exc, ValueError) else "File tidak dapat dibaca sebagai gambar yang valid."
        return jsonify(error=message), 400