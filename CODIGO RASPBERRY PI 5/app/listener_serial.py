import serial
import time
# Se necesita 'os' para interactuar con la ruta de la imagen
import os 

from capture import capturar_imagen
from qr_reader import leer_qr
from modelo_fresas import predecir_fresas
from supabase_client import subir_imagen_y_registrar, obtener_planta_id_por_qr
from settings import SERIAL_PORT, SERIAL_BAUD

# Definición del máximo de intentos
MAX_REINTENTOS = 5 
ACTIVACION_TRIGGER = "RX: 1 -> NEGRO -> Carrito SE DETIENE"

def main():
    print("[INFO] Iniciando listener serial...")

    try:
        # Nota: El timeout debe ser suficiente para no bloquear la lectura, 1 es un buen valor.
        ser = serial.Serial(SERIAL_PORT, SERIAL_BAUD, timeout=1) 
        print(f"[OK] Puerto serial abierto: {SERIAL_PORT}")
    except Exception as e:
        print(f"[ERROR] No se pudo abrir el puerto {SERIAL_PORT}: {e}")
        return

    print("[INFO] Esperando señal del Pico W...")

    while True:
        linea = ser.readline().decode("utf-8", "ignore").strip()

        if not linea:
            # Aseguramos que el script no se active si la línea está vacía
            continue

        print("[SERIAL] Recibido:", linea)

        if linea == ACTIVACION_TRIGGER:
            print("[EVENTO] Señal de DETENCIÓN recibida: Iniciando proceso con reintentos...")
            
            # Inicializamos variables para el bucle de reintentos
            ruta_final = None
            qr_final = None

            # BUCLE DE REINTENTOS PARA QR
            for intento in range(1, MAX_REINTENTOS + 1):
                print(f"[INTENTO {intento}/{MAX_REINTENTOS}] Capturando y buscando QR...")

                # 1. Capturar foto
                ruta = capturar_imagen()
                if not ruta:
                    print(f"[ERROR] Falló la captura de imagen en el intento {intento}.")
                    time.sleep(0.2) # Pequeña espera antes de reintentar la captura
                    continue

                # 2. Leer QR
                qr = leer_qr(ruta)

                if qr:
                    print(f"[OK] QR detectado: {qr} (Intento {intento})")
                    ruta_final = ruta
                    qr_final = qr
                    break  # Éxito: Salir del bucle de reintentos
                else:
                    print(f"[ERROR] QR no detectado en el intento {intento}. Reintentando...")
                    # Opcional: Eliminar la foto que falló el QR si solo quieres guardar la exitosa
                    # os.remove(ruta)
                    time.sleep(0.5) # Espera un poco más antes de tomar la siguiente foto
            
            # LÓGICA POST-REINTENTOS
            if not qr_final:
                print(f"[FALLO CRÍTICO] QR no detectado después de {MAX_REINTENTOS} intentos. Saltando este ciclo.")
                # El bucle termina aquí y se vuelve al inicio del 'while True'
                continue 

            # Si el QR fue detectado (qr_final tiene valor), continuamos con el resto del pipeline
            
            # 2.b Obtener Planta ID (ya tenemos el QR)
            planta_id = obtener_planta_id_por_qr(qr_final)
            if not planta_id:
                print("[ERROR] No se pudo obtener planta ID. Saltando este ciclo.")
                continue

            # 3. Detección de Fresas (se usa la ruta_final)
            conteos = predecir_fresas(ruta_final)
            print("[OK] Resultados detección:", conteos)

            # 4. Subir a Supabase
            subir_imagen_y_registrar(planta_id, ruta_final, conteos)
            print("[OK] Registro insertado en Supabase.")

        time.sleep(0.1)

if __name__ == "__main__":
    main()
