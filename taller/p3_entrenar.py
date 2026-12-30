"""Capítulo 3. Entrena con tus gestos."""
import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import LeaveOneGroupOut, cross_val_score

def evaluar_por_sesion(modelo, X, y, sesion):
    """Un acierto por sesión, entrenando siempre con las demás sesiones."""
    # TODO 1: Combina cross_val_score con LeaveOneGroupOut
    raise NotImplementedError("Falta el TODO 1 de p3_entrenar.py")

if __name__ == "__main__":
    d = pd.read_csv("datos/manos.csv", header=None)
    # TODO 2: Columna 0 = sesión, columna 1 = gesto, el resto = números
    raise NotImplementedError("Falta el TODO 2 de p3_entrenar.py")
    modelo = RandomForestClassifier(200, random_state=0)
    print(y.value_counts())
    print("Acierto en cada sesión no vista:",
          evaluar_por_sesion(modelo, X, y, sesion).round(3))
    joblib.dump(modelo.fit(X, y), "modelos/manos.joblib")
