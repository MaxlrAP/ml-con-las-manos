"""Capítulo 2. Detector de tumores."""
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_predict, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

def contar(y, prob, umbral):
    """Devuelve (detectados, no_detectados, falsas_alarmas). Maligno = 1."""
    # TODO 1: Se declara maligno si prob >= umbral
    raise NotImplementedError("Falta el TODO 1 de p2_tumores.py")

def sensibilidad(y, prob, umbral):
    """Parte de los malignos que se detecta, entre 0 y 1."""
    # TODO 2: Apóyate en contar()
    raise NotImplementedError("Falta el TODO 2 de p2_tumores.py")

def elegir_umbral(y, prob, minimo=0.97):
    """El umbral más alto, entre 0.01 y 0.99, que cumple la sensibilidad mínima."""
    # TODO 3: Prueba 99 umbrales con np.linspace
    raise NotImplementedError("Falta el TODO 3 de p2_tumores.py")

if __name__ == "__main__":
    datos = load_breast_cancer()
    X, y = datos.data, (datos.target == 0).astype(int)   # 1 = maligno
    X_ent, X_pru, y_ent, y_pru = train_test_split(
        X, y, test_size=0.3, stratify=y, random_state=42)
    modelo = make_pipeline(StandardScaler(), LogisticRegression(max_iter=5000))
    # TODO 4: prob_cv: probabilidad de maligno en entrenamiento, con cross_val_predict
    raise NotImplementedError("Falta el TODO 4 de p2_tumores.py")
    umbral = elegir_umbral(y_ent, prob_cv)
    prob = modelo.fit(X_ent, y_ent).predict_proba(X_pru)[:, 1]
    for u in (0.5, umbral):
        si, no, falsas = contar(y_pru, prob, u)
        print(f"umbral {u:.2f} | detectados {si}/{si + no} | "
              f"no detectados {no} | falsas alarmas {falsas}")
