"""Capítulo 7. Pasa el modelo a un archivo de C++."""
import joblib

def pesos(modelo):
    """Devuelve W (4 x 8) y b (4) para usar características SIN escalar."""
    escala, lda = modelo[0], modelo[-1]
    # TODO 1: Despeja: coef * (x - media) / desviación + intercepto = W * x + b
    raise NotImplementedError("Falta el TODO 1 de p7_exportar.py")

def escribir(modelo, ruta="protesis/modelo.h"):
    """Escribe el archivo para el ESP32 (ya está hecho)."""
    W, b = pesos(modelo)
    fila = lambda v: "{" + ", ".join(f"{x:.8e}f" for x in v) + "}"
    nombres = ", ".join(f'"{c}"' for c in modelo.classes_)
    with open(ruta, "w") as f:
        f.write("#pragma once\n"
                f"const int N_CLASES = {W.shape[0]}, N_CARACT = {W.shape[1]};\n"
                f"const char* const CLASES[N_CLASES] = {{{nombres}}};\n"
                "const float W[N_CLASES][N_CARACT] = {\n  "
                + ",\n  ".join(fila(w) for w in W) + "};\n"
                f"const float B[N_CLASES] = {fila(b)};\n")

if __name__ == "__main__":
    escribir(joblib.load("modelos/emg_lda.joblib"))
    print("protesis/modelo.h listo")
