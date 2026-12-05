import base64
import io
import os
import numpy as np
from flask import Blueprint, flash, render_template, request
from PIL import Image

from utils.color_utils import hex_to_rgb
from utils.image_io import load_image

replacer_bp = Blueprint("replacer", __name__)

MAX_FILE_SIZE_BYTES = 5 * 1024 * 1024  # 5 MB


def replace_color(image, target_rgb, replacement_rgb, tolerance=25):
    """Mengganti piksel yang jarak warnanya <= tolerance dengan warna pengganti."""
    if not (0 <= tolerance <= 100):
        raise ValueError("Toleransi warna harus bernilai antara 0 hingga 100.")

    rgb_image = image.convert("RGB")
    pixels = np.array(rgb_image, dtype=np.uint8)

    # Gunakan int32 agar perhitungan kuadrat selisih warna tidak overflow
    diff = pixels.astype(np.int32) - np.array(target_rgb, dtype=np.int32)
    distances = np.sqrt(np.sum(diff * diff, axis=2))
    mask = distances <= tolerance

    result = pixels.copy()
    result[mask] = np.array(replacement_rgb, dtype=np.uint8)
    replaced_count = int(np.count_nonzero(mask))

    return Image.fromarray(result, mode="RGB"), replaced_count


def image_to_data_url(image):
    """Mengubah PIL Image menjadi data URL PNG base64 di memori (tanpa simpan ke disk)."""
    buffer = io.BytesIO()
    image.save(buffer, format="PNG")
    encoded = base64.b64encode(buffer.getvalue()).decode("ascii")
    return f"data:image/png;base64,{encoded}"


def _check_file_size(file_storage):
    """Validasi ukuran file maksimal 5 MB."""
    if file_storage is None or not file_storage.filename:
        return
    stream = file_storage.stream
    current_pos = stream.tell()
    stream.seek(0, os.SEEK_END)
    size = stream.tell()
    stream.seek(current_pos)
    if size > MAX_FILE_SIZE_BYTES:
        raise ValueError("Ukuran gambar melebihi batas maksimal 5 MB.")


@replacer_bp.route("/replacer", methods=["GET", "POST"])
def page():
    old_color = "#E53935"
    new_color = "#2457E6"
    tolerance = 25

    before_image = None
    after_image = None
    download_name = "warnakita-replaced.png"
    replaced_pixels = None
    total_pixels = None
    replaced_percent = None

    if request.method == "POST":
        old_color = request.form.get("old_color", "#E53935").strip().upper()
        new_color = request.form.get("new_color", "#2457E6").strip().upper()
        raw_tolerance = request.form.get("tolerance", "25").strip()

        try:
            try:
                tolerance = int(raw_tolerance)
            except ValueError:
                raise ValueError("Toleransi warna harus berupa angka bulat 0 hingga 100.")

            file_storage = request.files.get("image")
            _check_file_size(file_storage)

            original_img = load_image(file_storage)
            target_rgb = hex_to_rgb(old_color)
            replacement_rgb = hex_to_rgb(new_color)

            result_img, replaced_pixels = replace_color(
                original_img,
                target_rgb,
                replacement_rgb,
                tolerance=tolerance,
            )

            total_pixels = original_img.width * original_img.height
            replaced_percent = round((replaced_pixels / total_pixels) * 100, 2) if total_pixels else 0.0

            before_image = image_to_data_url(original_img)
            after_image = image_to_data_url(result_img)

            base_name = os.path.splitext(file_storage.filename)[0]
            download_name = f"{base_name}_replaced.png"

        except ValueError as exc:
            flash(str(exc))

    return render_template(
        "replacer.html",
        old_color=old_color,
        new_color=new_color,
        tolerance=tolerance,
        before_image=before_image,
        after_image=after_image,
        download_name=download_name,
        replaced_pixels=replaced_pixels,
        total_pixels=total_pixels,
        replaced_percent=replaced_percent,
    )