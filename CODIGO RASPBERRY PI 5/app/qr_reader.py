import cv2

def leer_qr(ruta_imagen):
    img = cv2.imread(ruta_imagen)
    if img is None:
        return None

    detector = cv2.QRCodeDetector()
    data, bbox, _ = detector.detectAndDecode(img)

    if data:
        print("[OK] QR detectado:", data)
        return data.strip()
    else:
        print("[ERROR] No se pudo detectar código QR.")
        return None

