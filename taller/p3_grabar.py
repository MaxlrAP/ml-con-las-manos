import csv, sys, time
import cv2
from manos import abrir_detector, buscar_mano, normalizar

GESTOS = {"1": "abierta", "2": "puno", "3": "pellizco"}
sesion = sys.argv[1]                       # ejemplo: python p3_grabar.py 1
camara, inicio = cv2.VideoCapture(0), time.monotonic()

with abrir_detector() as det, open("datos/manos.csv", "a", newline="") as f:
    salida = csv.writer(f)
    while True:
        ok, cuadro = camara.read()
        if not ok:
            break
        puntos = buscar_mano(det, cuadro, int((time.monotonic() - inicio) * 1000))
        tecla = chr(cv2.waitKey(1) & 0xFF)
        if puntos is not None:
            for x, y in puntos.astype(int):
                cv2.circle(cuadro, (int(x), int(y)), 4, (0, 255, 0), -1)
            if tecla in GESTOS:            # mantén la tecla presionada
                salida.writerow([sesion, GESTOS[tecla], *normalizar(puntos)])
        cv2.imshow("1 abierta | 2 puno | 3 pellizco | q salir", cuadro)
        if tecla == "q":
            break
camara.release()
