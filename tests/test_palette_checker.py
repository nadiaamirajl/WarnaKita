
import pytest

from routes.palette_checker import (
    validate_colors,
    evaluate_distance,
    simulate_palette,
    analyze_pairs
)


# ========================================
# 1. PENGUJIAN VALIDASI JUMLAH WARNA
# ========================================

def test_valid_colors():

    colors = [
        "#FF0000",
        "#00FF00"
    ]

    result = validate_colors(colors)

    assert len(result) == 2


def test_minimum_colors():

    colors = ["#FF0000"]

    with pytest.raises(ValueError):
        validate_colors(colors)


def test_maximum_colors():

    colors = [
        "#FF0000",
        "#00FF00",
        "#0000FF",
        "#FFFF00",
        "#FF00FF",
        "#00FFFF",
        "#FFFFFF"
    ]

    with pytest.raises(ValueError):
        validate_colors(colors)


def test_invalid_hex():

    colors = [
        "#FF0000",
        "WRONG"
    ]

    with pytest.raises(ValueError):
        validate_colors(colors)


# ========================================
# 2. PENGUJIAN JUMLAH PASANGAN
# ========================================

@pytest.mark.parametrize(
    "number_of_colors, expected_pairs",
    [
        (2, 1),
        (3, 3),
        (4, 6),
        (5, 10),
        (6, 15)
    ]
)

def test_pair_count(number_of_colors, expected_pairs):

    from utils.color_utils import get_color_pairs

    colors = list(range(number_of_colors))

    pairs = get_color_pairs(colors)

    assert len(pairs) == expected_pairs


# ========================================
# 3. PENGUJIAN EVALUASI JARAK RGB
# ========================================

def test_difficult_distance():

    result = evaluate_distance(30)

    assert result["level"] == "danger"


def test_caution_distance():

    result = evaluate_distance(75)

    assert result["level"] == "warning"


def test_distinguishable_distance():

    result = evaluate_distance(150)

    assert result["level"] == "success"


# ========================================
# 4. PENGUJIAN SIMULASI WARNA
# ========================================

@pytest.mark.parametrize(
    "kind",
    [
        "protanopia",
        "deuteranopia",
        "tritanopia"
    ]
)

def test_simulate_palette(kind):

    colors = [
        "#FF0000",
        "#00FF00",
        "#0000FF"
    ]

    result = simulate_palette(colors, kind)

    assert len(result) == 3

    for color in result:

        rgb = color["simulated_rgb"]

        assert len(rgb) == 3

        assert all(
            0 <= x <= 255 for x in rgb
        )


# ========================================
# 5. PENGUJIAN JUMLAH HASIL PERBANDINGAN
# ========================================

def test_analyze_pairs():

    colors = [
        "#FF0000",
        "#00FF00",
        "#0000FF",
        "#FFFF00"
    ]

    simulated = simulate_palette(
        colors,
        "deuteranopia"
    )

    results = analyze_pairs(colors, simulated)

    # 4 warna harus menghasilkan 6 pasangan
    assert len(results) == 6

    for result in results:

        assert "color1" in result
        assert "color2" in result

        assert "distance" in result
        assert "label" in result

        assert result["distance"] >= 0
