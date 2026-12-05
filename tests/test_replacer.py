import io
import pytest
from PIL import Image

from app import app
from routes.replacer import replace_color


def _make_sample_image():
    """Membuat gambar 3x1: merah murni, merah mendekati, dan hijau murni."""
    img = Image.new("RGB", (3, 1))
    img.putpixel((0, 0), (255, 0, 0))    # Target persis
    img.putpixel((1, 0), (240, 10, 10))  # Mendekati target (jarak ~20.6)
    img.putpixel((2, 0), (0, 255, 0))    # Di luar toleransi (jarak ~360.6)
    return img


def test_replace_exact_color_zero_tolerance():
    original = _make_sample_image()
    result, count = replace_color(original, (255, 0, 0), (0, 0, 255), tolerance=0)

    assert count == 1
    assert result.getpixel((0, 0)) == (0, 0, 255)
    assert result.getpixel((1, 0)) == (240, 10, 10)
    assert result.getpixel((2, 0)) == (0, 255, 0)
    # Pastikan gambar asli tidak ikut berubah
    assert original.getpixel((0, 0)) == (255, 0, 0)


def test_replace_color_with_tolerance():
    original = _make_sample_image()
    result, count = replace_color(original, (255, 0, 0), (0, 0, 255), tolerance=25)

    assert count == 2
    assert result.size == original.size
    assert result.getpixel((0, 0)) == (0, 0, 255)
    assert result.getpixel((1, 0)) == (0, 0, 255)
    assert result.getpixel((2, 0)) == (0, 255, 0)


def test_replace_color_invalid_tolerance():
    original = _make_sample_image()
    with pytest.raises(ValueError):
        replace_color(original, (255, 0, 0), (0, 0, 255), tolerance=150)


def test_replacer_route_get_and_post():
    client = app.test_client()

    get_resp = client.get("/replacer")
    assert get_resp.status_code == 200

    img_bytes = io.BytesIO()
    _make_sample_image().save(img_bytes, format="PNG")
    img_bytes.seek(0)

    post_resp = client.post(
        "/replacer",
        data={
            "image": (img_bytes, "sample.png"),
            "old_color": "#FF0000",
            "new_color": "#0000FF",
            "tolerance": "25",
        },
        content_type="multipart/form-data",
    )
    assert post_resp.status_code == 200
    assert b"data:image/png;base64," in post_resp.data
    assert b"sample_replaced.png" in post_resp.data