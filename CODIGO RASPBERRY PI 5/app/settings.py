# app/settings.py (VERSIÓN FINAL)

import os
from dotenv import load_dotenv

# BASE_DIR
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ENV_PATH = os.path.join(BASE_DIR, ".env")

# Cargar archivo .env local o en contenedor
if os.path.exists(ENV_PATH):
    load_dotenv(ENV_PATH)
elif os.path.exists("/app/.env"):
    load_dotenv("/app/.env")
else:
    raise RuntimeError(f"No se encuentra archivo .env en {ENV_PATH}")

# RUTAS
IMG_DIR = os.path.join(BASE_DIR, "imgs")
MODEL_PATH = os.path.join(BASE_DIR, "best_fresas.pt")

# SUPABASE
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
SUPABASE_BUCKET = os.getenv("SUPABASE_BUCKET", "fresas")

if not SUPABASE_URL or not SUPABASE_KEY:
    raise RuntimeError("SUPABASE_URL o SUPABASE_KEY no configuradas.")

# SERIAL
SERIAL_PORT = os.getenv("SERIAL_PORT", "/dev/ttyACM0")
SERIAL_BAUD = int(os.getenv("SERIAL_BAUD", "9600"))

# CAPTURA
N_FOTOS = int(os.getenv("N_FOTOS", "1"))
INTERVALO = float(os.getenv("INTERVALO", "1.0"))
