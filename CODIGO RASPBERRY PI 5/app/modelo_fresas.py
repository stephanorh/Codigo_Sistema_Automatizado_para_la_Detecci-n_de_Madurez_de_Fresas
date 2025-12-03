from ultralytics import YOLO
import cv2
from settings import MODEL_PATH

print("[INFO] Cargando modelo YOLO...")
model = YOLO(MODEL_PATH)
model.fuse()

def predecir_fresas(ruta):
    img = cv2.imread(ruta)
    if img is None:
        return {"maduras": 0, "intermedias": 0, "inmaduras": 0, "status": "error"}

    results = model(img, conf=0.5, verbose=False)
    counts = {"maduras": 0, "intermedias": 0, "inmaduras": 0}

    for box in results[0].boxes:
        name = model.names[int(box.cls)].lower()
        if name == "ripe":
            counts["maduras"] += 1
        elif name in ["turning", "intermediate"]:
            counts["intermedias"] += 1
        elif name in ["unripe", "raw"]:
            counts["inmaduras"] += 1

    counts["status"] = "ok"
    return counts
