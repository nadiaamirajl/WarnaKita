import unittest
from io import BytesIO

from PIL import Image

from app import create_app
from routes.identifier import get_color_name

from routes.identifier import identifier_bp, get_color_name


class TestColorIdentifier(unittest.TestCase):

    
    def setUp(self):
        # Menggunakan aplikasi Flask utama untuk testing
        app = create_app()
        app.config["TESTING"] = True

        self.client = app.test_client()


    def create_test_image(self):
        # Membuat gambar sederhana berukuran 2x2 berwarna merah
        image = Image.new("RGB", (2, 2), (255, 0, 0))
        image_bytes = BytesIO()
        image.save(image_bytes, format="PNG")
        image_bytes.seek(0)

        return image_bytes

    def test_get_identifier_page(self):
        # Memastikan halaman Color Identifier dapat dibuka
        response = self.client.get("/identifier")

        self.assertEqual(response.status_code, 200)

    def test_upload_image(self):
        # Menguji identifikasi warna dari gambar yang diunggah
        response = self.client.post(
            "/identifier",
            data={
                "image": (self.create_test_image(), "sample.png"),
                "x": "0",
                "y": "0"
            },
            content_type="multipart/form-data"
        )

        self.assertEqual(response.status_code, 200)

        result = response.get_json()

        self.assertEqual(result["rgb"], "(255, 0, 0)")
        self.assertEqual(result["hex"], "#FF0000")
        self.assertEqual(result["name"], "Red")

    def test_color_name(self):
        # Menguji pencarian nama warna berdasarkan RGB
        result = get_color_name((255, 0, 0))

        self.assertEqual(result, "Red")

    def test_invalid_image_format(self):
        # Memastikan format gambar yang tidak didukung ditolak
        response = self.client.post(
            "/identifier",
            data={
                "image": (BytesIO(b"dummy"), "sample.gif"),
                "x": "0",
                "y": "0"
            },
            content_type="multipart/form-data"
        )

        self.assertEqual(response.status_code, 400)

    def test_invalid_coordinates(self):
        # Memastikan koordinat di luar ukuran gambar ditolak
        response = self.client.post(
            "/identifier",
            data={
                "image": (self.create_test_image(), "sample.png"),
                "x": "10",
                "y": "10"
            },
            content_type="multipart/form-data"
        )

        self.assertEqual(response.status_code, 400)

    def test_invalid_canvas_image(self):
        # Memastikan data gambar canvas yang tidak valid ditolak
        response = self.client.post(
            "/identifier",
            data={
                "image_data": "invalid-image-data",
                "x": "0",
                "y": "0"
            }
        )

        self.assertEqual(response.status_code, 400)


if __name__ == "__main__":
    unittest.main()