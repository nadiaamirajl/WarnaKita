import pytest
from PIL import Image
from utils.cvd import simulate_rgb, simulate_image

@pytest.mark.parametrize("kind", ["protanopia", "deuteranopia", "tritanopia"])
def test_rgb_output_is_valid(kind):
    result = simulate_rgb((255, 0, 0), kind)
    assert len(result) == 3 and all(0 <= x <= 255 for x in result)

def test_image_size_is_preserved():
    image = Image.new("RGB", (12, 8), (255, 0, 0))
    result = simulate_image(image, "deuteranopia")
    assert result.size == image.size
    assert result.mode == "RGB"

def test_invalid_kind():
    with pytest.raises(ValueError):
        simulate_rgb((0, 0, 0), "unknown")
