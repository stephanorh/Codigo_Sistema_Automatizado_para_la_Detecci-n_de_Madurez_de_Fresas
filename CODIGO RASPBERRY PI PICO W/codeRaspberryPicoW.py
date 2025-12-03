from machine import UART, Pin
import time

# UART0: TX=GP0, RX=GP1 (coincide con tu hardware)
uart = UART(0, baudrate=9600, tx=Pin(0), rx=Pin(1))

print("Pico listo; esperando 0/1 desde el Arduino...")

while True:
    if uart.any():
        line = uart.readline()
        if not line:
            continue

        try:
            text = line.decode('utf-8', 'ignore').strip()
        except:
            continue

        if text == "0":
            print("RX: 0 -> BLANCO -> Carrito AVANZA")
        elif text == "1":
            print("RX: 1 -> NEGRO -> Carrito SE DETIENE")
        elif text != "":
            # Cualquier otro mensaje (ej. ARDUINO_LISTO)
            print("RX (otro):", repr(text))

    time.sleep(0.01)

#CODIGO DE RASPBERRY CONEXION!!!