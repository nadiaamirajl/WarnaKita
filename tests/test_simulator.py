from io import BytesIO

import pytest
from PIL import Image
from app import create_app
from utils.cvd import simulate_rgb


@pytest.fixture
def client():
    app = create_app()
    app.config['TESTING'] = True
    return app.test_client()


def image_upload():
    buffer = BytesIO()
    Image.new('RGB', (20, 10), (255, 0, 0)).save(buffer, format='PNG')
    buffer.seek(0)
    return (buffer, 'test.png')


def test_page(client):
    assert client.get('/simulator').status_code == 200


@pytest.mark.parametrize('kind', ['protanopia', 'deuteranopia', 'tritanopia'])
def test_simulation(client, kind):
    response = client.post('/simulator', data={'image': image_upload(), 'cvd_type': kind})
    assert response.status_code == 200
    assert response.mimetype == 'image/png'
    with Image.open(BytesIO(response.data)) as image:
        assert image.size == (20, 10)
        assert image.getpixel((0, 0)) == simulate_rgb((255, 0, 0), kind)


def test_invalid_kind(client):
    assert client.post('/simulator', data={'image': image_upload(), 'cvd_type': 'unknown'}).status_code == 400


def test_missing_image(client):
    assert client.post('/simulator', data={'cvd_type': 'protanopia'}).status_code == 400


def test_invalid_image(client):
    response = client.post('/simulator', data={'image': (BytesIO(b'not image'), 'test.png'), 'cvd_type': 'protanopia'})
    assert response.status_code == 400
