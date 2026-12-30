"""Capítulo 1. ¿Cuánto consume un Mazda RX-7?"""
import numpy as np
import pandas as pd
from sklearn.compose import make_column_transformer
from sklearn.dummy import DummyRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

URL = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/mpg.csv"
NUMERICAS = ["cylinders", "displacement", "horsepower", "weight",
             "acceleration", "model_year"]

def a_km_por_litro(mpg):
    """Convierte millas por galón a kilómetros por litro."""
    # TODO 1: Una milla son 1.609 km y un galón son 3.785 litros
    raise NotImplementedError("Falta el TODO 1 de p1_consumo.py")

def separar_rx7(autos):
    """Devuelve dos tablas: (solo el RX-7, todos los demás)."""
    # TODO 2: Filtra la columna "name"
    raise NotImplementedError("Falta el TODO 2 de p1_consumo.py")

def error_medio(real, predicho):
    """MAE (error absoluto medio), calculado por ti, sin scikit-learn."""
    # TODO 3: Usa numpy
    raise NotImplementedError("Falta el TODO 3 de p1_consumo.py")

def preparar():
    """Escala las columnas numéricas y codifica "origin" (ya está hecho)."""
    return make_column_transformer((StandardScaler(), NUMERICAS),
                                   (OneHotEncoder(), ["origin"]))

def crear_modelos():
    """Diccionario con tres modelos: "base", "lineal" y "bosque"."""
    # TODO 4: Usa DummyRegressor, LinearRegression y RandomForestRegressor
    raise NotImplementedError("Falta el TODO 4 de p1_consumo.py")

if __name__ == "__main__":
    autos = pd.read_csv(URL).dropna()
    autos["km_l"] = a_km_por_litro(autos["mpg"])
    rx7, resto = separar_rx7(autos)
    columnas = NUMERICAS + ["origin"]
    X_ent, X_pru, y_ent, y_pru = train_test_split(
        resto[columnas], resto["km_l"], test_size=0.2, random_state=42)
    print("RX-7 real:", round(rx7["km_l"].iloc[0], 1), "km/l")
    for nombre, modelo in crear_modelos().items():
        # TODO 5: Entrena, mide el error en la prueba y predice el RX-7
        raise NotImplementedError("Falta el TODO 5 de p1_consumo.py")
        print(f"{nombre:8s} error medio {error:.2f} km/l | RX-7: {pred:.1f} km/l")
