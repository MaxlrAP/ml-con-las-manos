import time
import cv2, joblib
from manos import abrir_detector, buscar_mano, normalizar

modelo = joblib.load("modelos/manos.joblib")
camara, inicio = cv2.VideoCapture(0), time.monotonic()
with abrir_detector() as det:
    while cv2.waitKey(1) & 0xFF != ord("q"):
        ok, cuadro = camara.read()
        if not ok:
            break
        puntos = buscar_mano(det, cuadro, int((time.monotonic() - inicio) * 1000))
        texto = "sin mano"
        if puntos is not None:
            prob = modelo.predict_proba([normalizar(puntos)])[0]
            texto = f"{modelo.classes_[prob.argmax()]} {prob.max():.0%}"
        cv2.putText(cuadro, texto, (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.4,
                    (0, 255, 0), 3)
        cv2.imshow("Gestos (q para salir)", cuadro)
camara.release()
