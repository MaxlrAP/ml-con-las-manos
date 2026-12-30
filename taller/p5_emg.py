"""Capítulo 5. Clasifica señales musculares simuladas."""
import joblib
import numpy as np
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import (GroupKFold, KFold, cross_val_predict,
                                     cross_val_score)
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from emg import GESTOS, en_ventanas, simular

def crear_datos(repeticiones=10, semilla=7):
    """Simula los gestos (ya está hecho)."""
    rng = np.random.default_rng(semilla)
    X, y, rep = [], [], []
    for r in range(repeticiones):
        for g in GESTOS:
            f = en_ventanas(simular(g, rng=rng))
            X.append(f); y += [g] * len(f); rep += [r] * len(f)
    return np.vstack(X), np.array(y), np.array(rep)

def evaluar_con_trampa(modelo, X, y):
    """Mezcla todas las ventanas al azar (ya está hecho)."""
    return cross_val_score(modelo, X, y,
                           cv=KFold(5, shuffle=True, random_state=0)).mean()

def evaluar_honesto(modelo, X, y, rep):
    """Ninguna repetición aparece a la vez en entrenamiento y en prueba."""
    # TODO 1: Mira qué hace GroupKFold con el argumento groups
    raise NotImplementedError("Falta el TODO 1 de p5_emg.py")

def crear_lda():
    """StandardScaler seguido de LDA (análisis discriminante lineal)."""
    # TODO 2: Una sola línea con make_pipeline
    raise NotImplementedError("Falta el TODO 2 de p5_emg.py")

if __name__ == "__main__":
    X, y, rep = crear_datos()
    knn = make_pipeline(StandardScaler(), KNeighborsClassifier(5))
    for nombre, m in {"LDA": crear_lda(), "KNN": knn}.items():
        print(f"{nombre} con trampa {evaluar_con_trampa(m, X, y):.1%} | "
              f"honesto {evaluar_honesto(m, X, y, rep):.1%}")
    pred = cross_val_predict(crear_lda(), X, y, cv=GroupKFold(5), groups=rep)
    print(GESTOS)
    print(confusion_matrix(y, pred, labels=GESTOS))
    joblib.dump(crear_lda().fit(X, y), "modelos/emg_lda.joblib")
