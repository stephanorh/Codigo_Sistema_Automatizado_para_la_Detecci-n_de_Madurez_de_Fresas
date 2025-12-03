import cv2
import os
import time
from datetime import datetime
from settings import IMG_DIR, N_FOTOS, INTERVALO

def capturar_imagen():
    os.makedirs(IMG_DIR, exist_ok=True)

    cap = cv2.VideoCapture(0)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

    if not cap.isOpened():
        print("[ERROR] No se pudo abrir la cámara.")
        return None

    ret, frame = cap.read()
    if not ret:
        print("[ERROR] Fallo al capturar imagen.")
        return None

    nombre = f"captura_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
    ruta = os.path.join(IMG_DIR, nombre)
    cv2.imwrite(ruta, frame)

    print("[OK] Imagen capturada:", ruta)
    cap.release()
    return ruta
