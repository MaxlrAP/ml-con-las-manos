"""Capítulo 4. Tu primera red neuronal."""
import torch
from sklearn.metrics import confusion_matrix, roc_auc_score
from torch import nn
from torch.utils.data import DataLoader, TensorDataset

def crear_red():
    """Entra (N, 1, 28, 28) y sale (N, 1), sin sigmoide al final."""
    # TODO 1: Dos bloques Conv2d + ReLU + MaxPool2d y luego Flatten y Linear
    raise NotImplementedError("Falta el TODO 1 de p4_radiografias.py")

def entrenar_epoca(red, datos, perdida, optim, disp):
    """Una pasada completa por los datos. Devuelve la pérdida media."""
    red.train()
    total = 0
    for x, y in datos:
        x, y = x.to(disp), y.to(disp)
        # TODO 2: Borra gradientes, calcula el error, propaga y da un paso
        raise NotImplementedError("Falta el TODO 2 de p4_radiografias.py")
        total += error.item()
    return total / len(datos)

def predecir(red, datos, disp):
    """Devuelve (etiquetas, probabilidades) (ya está hecho)."""
    red.eval()
    with torch.no_grad():
        p = torch.cat([torch.sigmoid(red(x.to(disp))).cpu() for x, _ in datos])
    return torch.cat([y for _, y in datos]).numpy().ravel(), p.numpy().ravel()

def cargar(parte):
    from medmnist import PneumoniaMNIST
    d = PneumoniaMNIST(split=parte, download=True)
    x = torch.tensor(d.imgs, dtype=torch.float32).unsqueeze(1) / 255
    return TensorDataset(x, torch.tensor(d.labels, dtype=torch.float32))

if __name__ == "__main__":
    disp = "cuda" if torch.cuda.is_available() else "cpu"
    print("Entrenando en:", disp)
    ent = DataLoader(cargar("train"), batch_size=64, shuffle=True)
    val = DataLoader(cargar("val"), batch_size=256)
    pru = DataLoader(cargar("test"), batch_size=256)
    red = crear_red().to(disp)
    perdida = nn.BCEWithLogitsLoss()
    optim = torch.optim.Adam(red.parameters(), lr=1e-3)
    mejor = 0
    for epoca in range(1, 16):
        media = entrenar_epoca(red, ent, perdida, optim, disp)
        auc = roc_auc_score(*predecir(red, val, disp))
        print(f"época {epoca:2d} | pérdida {media:.3f} | AUC validación {auc:.3f}")
        # TODO 3: Guarda la red en modelos/neumonia.pt solo si mejoró la validación
        raise NotImplementedError("Falta el TODO 3 de p4_radiografias.py")
    red.load_state_dict(torch.load("modelos/neumonia.pt"))
    y, p = predecir(red, pru, disp)
    print("AUC en prueba:", round(roc_auc_score(y, p), 3))
    print(confusion_matrix(y, p >= 0.5))
