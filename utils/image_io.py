from PIL import Image, UnidentifiedImageError

ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg"}

def load_image(file_storage):
    """Membaca upload gambar menjadi PIL Image RGB tanpa menyimpan permanen."""
    if file_storage is None or not file_storage.filename:
        raise ValueError("Pilih gambar terlebih dahulu.")
    extension = file_storage.filename.rsplit(".", 1)[-1].lower()
    if extension not in ALLOWED_EXTENSIONS:
        raise ValueError("Format yang didukung hanya PNG, JPG, dan JPEG.")
    try:
        image = Image.open(file_storage.stream)
        image.load()
        return image.convert("RGB")
    except (UnidentifiedImageError, OSError, ValueError):
        raise ValueError("File tidak dapat dibaca sebagai gambar yang valid.")
