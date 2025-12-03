import os
from datetime import datetime
from supabase import create_client
from settings import SUPABASE_URL, SUPABASE_KEY, SUPABASE_BUCKET

def get_supabase():
    return create_client(SUPABASE_URL, SUPABASE_KEY)

def calcular_recomendacion(m, i, n):
    total = m + i + n
    if total == 0:
        return "Sin frutos detectados."

    proporcion = m / total

    if total < 3 and m <= 1:
        return "Pocas fresas detectadas, revisar manualmente."
    if proporcion >= 0.6:
        return "Listo para cosecha en 24-48 horas."
    elif proporcion >= 0.3:
        return "Cosecha parcial o revisar en 2-3 días."
    else:
        return "Planta inmadura, revisar en 4-5 días."

def obtener_planta_id_por_qr(codigo_qr):
    db = get_supabase()
    res = db.table("plantas").select("id").eq("codigo_qr", codigo_qr).single().execute()
    if not res.data:
        print("[ERROR] Código QR no encontrado en plantas")
        return None
    return res.data["id"]

def subir_imagen_y_registrar(planta_id, ruta_local, conteos):
    supabase = get_supabase()

    nombre = os.path.basename(ruta_local)
    fecha = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
    storage_path = f"planta_{planta_id}/{fecha}_{nombre}"

    with open(ruta_local, "rb") as f:
        supabase.storage.from_(SUPABASE_BUCKET).upload(
            path=storage_path,
            file=f,
            file_options={"content-type": "image/jpeg"}
        )

    url_publica = supabase.storage.from_(SUPABASE_BUCKET).get_public_url(storage_path)

    m = conteos["maduras"]
    i = conteos["intermedias"]
    n = conteos["inmaduras"]
    total = m + i + n
    porcentaje = (m * 100 / total) if total > 0 else 0

    payload = {
        "planta_id": planta_id,
        "maduras": m,
        "intermedias": i,
        "inmaduras": n,
        "total": total,
        "porcentaje_maduras": porcentaje,
        "imagen_url": url_publica,
        "recomendacion_cosecha": calcular_recomendacion(m, i, n),
        "fecha": datetime.utcnow().isoformat()
    }

    resp = supabase.table("detecciones").insert(payload).execute()
    print("[OK] Registro insertado:", resp)
