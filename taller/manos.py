"""Capítulo 3. Encuentra la mano y descríbela con números."""
import cv2
import mediapipe as mp
import numpy as np

vision = mp.tasks.vision

def abrir_detector():
    return vision.HandLandmarker.create_from_options(
        vision.HandLandmarkerOptions(
            base_options=mp.tasks.BaseOptions(
                model_asset_path="modelos/hand_landmarker.task"),
            running_mode=vision.RunningMode.VIDEO, num_hands=1))

def buscar_mano(detector, cuadro, ms):
    """Devuelve los 21 puntos (x, y) en píxeles, o None si no hay mano."""
    rgb = cv2.cvtColor(cuadro, cv2.COLOR_BGR2RGB)
    r = detector.detect_for_video(
        mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb), ms)
    if not r.hand_landmarks:
        return None
    alto, ancho = cuadro.shape[:2]
    return np.array([[p.x * ancho, p.y * alto] for p in r.hand_landmarks[0]])

def normalizar(puntos):
    """De 21 puntos (x, y) a 42 números que no dependen de posición ni tamaño."""
    # TODO 1: El punto 0 es la muñeca. Piensa qué restar y entre qué dividir
    raise NotImplementedError("Falta el TODO 1 de manos.py")
