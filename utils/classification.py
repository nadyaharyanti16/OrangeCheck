def classify_ripeness(green_ratio, yellow_ratio, orange_ratio):
    total = green_ratio + yellow_ratio + orange_ratio
    if total <= 0:
        return "Tidak dapat ditentukan", "Warna yang terdeteksi belum cukup untuk klasifikasi."
    g, y, o = green_ratio/total, yellow_ratio/total, orange_ratio/total
    if g >= 0.45:
        return "Belum matang", "Proporsi warna hijau terdeteksi dominan."
    if g >= 0.15 or (y >= 0.35 and o < 0.55):
        return "Setengah matang", "Terdapat campuran warna hijau dan kuning/oranye."
    return "Matang", "Warna kuning-oranye/oranye terdeteksi dominan."
