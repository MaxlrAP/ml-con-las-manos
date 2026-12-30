"""Capítulo 8. Tu clasificador como página web."""
import joblib
import numpy as np
import pandas as pd
import streamlit as st
from emg import FS, GESTOS, PASO, en_ventanas, simular

st.title("Lector de gestos por EMG")
st.caption("EMG = electromiografía, la actividad eléctrica del músculo. "
           "Demostración educativa, no es un equipo médico.")

archivo = st.file_uploader("Sube una grabación (CSV de 2 columnas)", type="csv")
gesto = st.selectbox("O simula un gesto", GESTOS, index=1)
# TODO 1: senal: el archivo si existe (np.loadtxt); si no, simular(gesto)
raise NotImplementedError("Falta el TODO 1 de app.py")
# TODO 2: Dibuja la señal con st.line_chart
raise NotImplementedError("Falta el TODO 2 de app.py")
# TODO 3: Carga modelos/emg_lda.joblib y muestra el gesto ganador con st.metric
raise NotImplementedError("Falta el TODO 3 de app.py")
