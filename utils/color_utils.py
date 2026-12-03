from itertools import combinations
import re
import numpy as np

def hex_to_rgb(value):
    value = value.strip().lstrip("#")
    if not re.fullmatch(r"[0-9a-fA-F]{6}", value):
        raise ValueError("Gunakan format HEX enam digit, contoh #FF0000.")
    return tuple(int(value[i:i+2], 16) for i in (0, 2, 4))

def rgb_to_hex(rgb):
    return "#{:02X}{:02X}{:02X}".format(*rgb)

def get_color_pairs(colors):
    return list(combinations(colors, 2))

def rgb_distance(color1, color2):
    """Jarak Euclidean RGB sederhana untuk prototype, bukan standar aksesibilitas resmi."""
    return float(np.linalg.norm(np.asarray(color1, float) - np.asarray(color2, float)))
