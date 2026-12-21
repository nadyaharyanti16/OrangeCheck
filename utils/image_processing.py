import cv2
import numpy as np

def _stats(channels):
    output = {}
    for name, channel in channels.items():
        output[name] = {
            "mean": float(np.mean(channel)),
            "min": float(np.min(channel)),
            "max": float(np.max(channel)),
            "std": float(np.std(channel)),
        }
    return output

def analyze_image(image_rgb: np.ndarray) -> dict:
    if image_rgb is None or image_rgb.size == 0:
        raise ValueError("Citra kosong.")
    if image_rgb.ndim != 3 or image_rgb.shape[2] != 3:
        raise ValueError("Format citra harus RGB tiga kanal.")

    # Preprocessing dasar
    rgb = cv2.cvtColor(image_rgb, cv2.COLOR_RGB2BGR)
    gray = cv2.cvtColor(image_rgb, cv2.COLOR_RGB2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    edges = cv2.Canny(blurred, 50, 150)
    hsv = cv2.cvtColor(image_rgb, cv2.COLOR_RGB2HSV)

    r, g, b = cv2.split(image_rgb)
    h, s, v = cv2.split(hsv)

    # Rentang awal HSV OpenCV; perlu kalibrasi terhadap dataset jeruk.
    valid = (s >= 35) & (v >= 35)
    green_mask = valid & (h >= 35) & (h <= 85)
    yellow_mask = valid & (h >= 20) & (h < 35)
    orange_mask = valid & (h >= 5) & (h < 20)
    denominator = max(int(valid.sum()), 1)

    ratios = {
        "green": float(green_mask.sum()) / denominator,
        "yellow": float(yellow_mask.sum()) / denominator,
        "orange": float(orange_mask.sum()) / denominator,
    }

    return {
        "hsv": hsv,
        "gray": gray,
        "blurred": blurred,
        "edges": edges,
        "red": r, "green": g, "blue": b,
        "rgb_stats": _stats({"R": r, "G": g, "B": b}),
        "hsv_stats": _stats({"H": h, "S": s, "V": v}),
        "ratios": ratios,
    }
