import sys, time
import numpy as np
import serial
from emg import FS, GESTOS

puerto, sesion = sys.argv[1], sys.argv[2]   # python p6_grabar.py /dev/ttyUSB0 1
SEGUNDOS, REPETICIONES = 3, 10

def leer(esp, n):
    filas = []
    while len(filas) < n:
        partes = esp.readline().decode(errors="ignore").strip().split(",")
        if len(partes) == 2 and all(p.isdigit() for p in partes):
            filas.append([int(p) for p in partes])
    return np.array(filas)

with serial.Serial(puerto, 921600, timeout=1) as esp:
    time.sleep(2)                           # el ESP32 se reinicia al conectar
    for rep in range(REPETICIONES):
        for gesto in GESTOS:
            print(f"[{rep + 1}/{REPETICIONES}] Prepara: {gesto.upper()}")
            time.sleep(2)
            print("   ¡YA! Mantén el gesto")
            time.sleep(0.5)                 # descarta el inicio del movimiento
            esp.reset_input_buffer()
            esp.readline()                  # descarta una línea cortada
            t = time.monotonic()
            datos = leer(esp, SEGUNDOS * FS)
            hz = len(datos) / (time.monotonic() - t)
            np.savetxt(f"datos/s{sesion}_r{rep:02d}_{gesto}.csv", datos,
                       fmt="%d", delimiter=",")
            print(f"   guardado ({hz:.0f} muestras/s). Relaja.")
