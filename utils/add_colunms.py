import streamlit as st

import numpy as np
import pandas as pd

def add_columns(df: pd.DataFrame) -> pd.DataFrame:
    df_copy = df.copy()
    # -------------------------------
    # 1. Agregar columna EDAD (random 18–35)
    # -------------------------------
    df_copy["Edad"] = generate_age_column(len(df_copy))

    # -------------------------------
    # 2. Agregar columna IMC
    # IMC = Peso / (Estatura en metros)^2
    # Estatura está en cm, así que convertimos a metros: estatura/100
    # -------------------------------
    df_copy["IMC"] = df_copy["Peso"] / (df_copy["Estatura"] / 100)**2

    # -------------------------------
    # 3. Clasificación OMS según IMC
    # -------------------------------

    def clasificar_imc(imc):
        if imc < 18.5:
            return "Bajo peso"
        if imc <= 24.9:
            return "Adecuado"
        if imc <= 29.9:
            return "Sobrepeso"
        if imc <= 34.9:
            return "Obesidad grado 1"
        if imc <= 39.9:
            return "Obesidad grado 2"
        return "Obesidad grado 2"

    df_copy["Clasificacion_IMC"] = df_copy["IMC"].apply(clasificar_imc)

    return df_copy

@st.cache_data
def generate_age_column(n_rows):
    return np.random.randint(18, 36, size=n_rows)
