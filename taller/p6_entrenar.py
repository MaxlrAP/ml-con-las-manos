"""Capítulo 6. Entrena con tus propias grabaciones."""
from pathlib import Path
import joblib
import numpy as np
from sklearn.metrics import classification_report
from sklearn.model_selection import GroupKFold, cross_val_predict
from emg import en_ventanas
from p5_emg import crear_lda

def cargar(carpeta="datos"):
    """Lee archivos como s1_r00_puno.csv. Devuelve X, y, grupo.
    Cada grabación completa debe tener su propio grupo de sesión + repetición."""
    X, y, grupo = [], [], []
    for archivo in sorted(Path(carpeta).glob("s*_r*_*.csv")):
        # TODO 1: Separa el nombre, carga con np.loadtxt y añade a X, y, grupo
        raise NotImplementedError("Falta el TODO 1 de p6_entrenar.py")
    return np.vstack(X), np.array(y), np.array(grupo)

if __name__ == "__main__":
    X, y, grupo = cargar()
    pred = cross_val_predict(crear_lda(), X, y, groups=grupo, cv=GroupKFold(5))
    print(classification_report(y, pred))
    joblib.dump(crear_lda().fit(X, y), "modelos/emg_lda.joblib")
