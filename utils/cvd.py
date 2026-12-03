"""Helper simulasi CVD bersama. Matriks Machado et al. (2009), severity 100%.
Input/output RGB menggunakan sRGB 8-bit; transformasi dilakukan di linear RGB.
"""
import numpy as np
from PIL import Image

CVD_MATRICES = {
    "protanopia": np.array([
        [0.152286, 1.052583, -0.204868],
        [0.114503, 0.786281,  0.099216],
        [-0.003882, -0.048116, 1.051998],
    ]),
    "deuteranopia": np.array([
        [0.367322, 0.860646, -0.227968],
        [0.280085, 0.672501,  0.047413],
        [-0.011820, 0.042940, 0.968881],
    ]),
    "tritanopia": np.array([
        [1.255528, -0.076749, -0.178779],
        [-0.078411, 0.930809,  0.147602],
        [0.004733, 0.691367,  0.303900],
    ]),
}

def _to_linear(rgb):
    rgb = np.asarray(rgb, dtype=float) / 255.0
    return np.where(rgb <= 0.04045, rgb / 12.92,
                    ((rgb + 0.055) / 1.055) ** 2.4)

def _to_srgb(rgb):
    rgb = np.clip(rgb, 0.0, 1.0)
    srgb = np.where(rgb <= 0.0031308, 12.92 * rgb,
                    1.055 * (rgb ** (1 / 2.4)) - 0.055)
    return np.clip(np.rint(srgb * 255), 0, 255).astype(np.uint8)

def simulate_rgb(rgb, cvd_type):
    """Simulasikan satu warna RGB; hasil berupa tuple (R, G, B)."""
    key = cvd_type.lower()
    if key not in CVD_MATRICES:
        raise ValueError("Jenis CVD harus protanopia, deuteranopia, atau tritanopia.")
    result = _to_srgb(CVD_MATRICES[key] @ _to_linear(rgb))
    return tuple(int(x) for x in result)

def simulate_image(image, cvd_type):
    """Simulasikan seluruh gambar PIL dan kembalikan gambar RGB baru."""
    key = cvd_type.lower()
    if key not in CVD_MATRICES:
        raise ValueError("Jenis CVD harus protanopia, deuteranopia, atau tritanopia.")
    arr = np.asarray(image.convert("RGB"), dtype=float)
    linear = _to_linear(arr)
    simulated = linear @ CVD_MATRICES[key].T
    return Image.fromarray(_to_srgb(simulated), mode="RGB")
