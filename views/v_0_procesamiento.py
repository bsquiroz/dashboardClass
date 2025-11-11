import streamlit as st
import pandas as pd

def mostrar(df: pd.DataFrame, df_imputed: pd.DataFrame, df_final: pd.DataFrame):
    st.header("📘 Procesamiento de Datos Estudiantiles")

    # 1. Datos sin imputar
    st.subheader("✅ 1. Datos sin imputar ni columnas nuevas")
    st.dataframe(df.head(20), use_container_width=True)

    # 2. Datos imputados
    st.subheader("✅ 2. Datos con imputaciones")
    st.dataframe(df_imputed.head(20), use_container_width=True)

    # 3. Datos finales
    st.subheader("✅ 3. Datos con imputaciones + columnas nuevas")
    st.dataframe(df_final.head(20), use_container_width=True)
