"""Funciones compartidas por los capítulos 5 a 8."""
import numpy as np

FS = 1000                  # muestras por segundo
VENTANA, PASO = 200, 50    # 200 ms de ventana, una nueva cada 50 ms
GESTOS = ["reposo", "puno", "abrir", "pellizco"]

def caracteristicas(v):
    """v: ventana de forma (muestras, canales). Con 2 canales devuelve 8 números:
    MAV_A, MAV_B, RMS_A, RMS_B, WL_A, WL_B, ZC_A, ZC_B.
    """
    # TODO 1: Resta la media y calcula, en este orden: MAV, RMS, WL, ZC
    raise NotImplementedError("Falta el TODO 1 de emg.py")

def en_ventanas(senal):
    """Una fila de características por ventana."""
    # TODO 2: Recorre la señal de PASO en PASO, sin salirte del final
    raise NotImplementedError("Falta el TODO 2 de emg.py")

def simular(gesto, segundos=3, rng=None):
    """EMG (electromiografía) falsa de 2 canales, en cuentas del ESP32."""
    rng = rng or np.random.default_rng()
    fuerza = {"reposo": (8, 8), "puno": (240, 110),
              "abrir": (90, 230), "pellizco": (130, 80)}[gesto]
    n = segundos * FS
    ruido = rng.normal(size=(n, 2))
    suave = (ruido + np.roll(ruido, 1, axis=0)) / np.sqrt(2)
    # cada repetición sale con distinta fuerza, como en la vida real
    amplitud = np.array(fuerza) * rng.normal(1, 0.22, size=2).clip(0.4)
    return 1900 + suave * amplitud + rng.normal(0, 6, size=(n, 2))
