import streamlit as st
import pandas as pd

def mostrar(df_original):

    st.header("📊 Estadísticas Básicas")

    # ------------------------------------------------------------------
    # 1. Filtros Multiselect (vacíos por defecto)
    # ------------------------------------------------------------------
    col1, col2, col3 = st.columns(3)

    with col1:
        filtro_rh = st.multiselect(
            "Tipo de Sangre (RH)",
            options=df_original["RH"].unique(),
            default=[],
            key="filtro_rh"
        )

    with col2:
        filtro_cabello = st.multiselect(
            "Color de Cabello",
            options=df_original["Color_Cabello"].unique(),
            default=[],
            key="filtro_cabello"
        )

    with col3:
        filtro_barrio = st.multiselect(
            "Barrio de Residencia",
            options=df_original["Barrio_Residencia"].unique(),
            default=[],
            key="filtro_barrio"
        )

    # ------------------------------------------------------------------
    # 2. Sliders (basados SIEMPRE en df_original)
    # ------------------------------------------------------------------
    edad_min = int(df_original["Edad"].min())
    edad_max = int(df_original["Edad"].max())

    est_min = int(df_original["Estatura"].min())
    est_max = int(df_original["Estatura"].max())

    rango_edad = st.slider(
        "Rango de Edad",
        min_value=edad_min,
        max_value=edad_max,
        value=(edad_min, edad_max),
        key="slider_edad"
    )

    rango_estatura = st.slider(
        "Rango de Estatura (cm)",
        min_value=est_min,
        max_value=est_max,
        value=(est_min, est_max),
        key="slider_estatura"
    )

    # ------------------------------------------------------------------
    # 3. Copia del DF original y aplicación de filtros
    # ------------------------------------------------------------------
    df_filtrado = df_original.copy()

    if filtro_rh:
        df_filtrado = df_filtrado[df_filtrado["RH"].isin(filtro_rh)]

    if filtro_cabello:
        df_filtrado = df_filtrado[df_filtrado["Color_Cabello"].isin(filtro_cabello)]

    if filtro_barrio:
        df_filtrado = df_filtrado[df_filtrado["Barrio_Residencia"].isin(filtro_barrio)]

    # Sliders SIEMPRE aplican, pero como inician en rango total no filtran al inicio
    df_filtrado = df_filtrado[
        (df_filtrado["Edad"].between(rango_edad[0], rango_edad[1])) &
        (df_filtrado["Estatura"].between(rango_estatura[0], rango_estatura[1]))
    ]

    # df resultados generales y específicos
    df_resumen_general = pd.DataFrame({
        "Total Estudiantes": [df_original.shape[0]],
        "Edad Promedio": [df_original["Edad"].mean()],
        "Estatura Promedio": [df_original["Estatura"].mean()],
        "Peso Promedio": [df_original["Peso"].mean()],
        "IMC Promedio": [df_original["IMC"].mean()]
    })

    # df top estatura y peso
    df_top_estatura = df_original.nlargest(5, "Estatura")[["Nombre_Estudiante", "Estatura"]]
    df_top_peso = df_original.nlargest(5, "Peso")[["Nombre_Estudiante", "Peso"]]

    # df resumen estadístico
    df_resumen_estadistico = df_original[["Estatura", "Peso", "IMC"]].describe()

    # ------------------------------------------------------------------
    # 4. Mostrar resultados
    # ------------------------------------------------------------------
    st.subheader("📄 Datos Filtrados")
    st.dataframe(df_filtrado)

    st.subheader("📌 Resumen General")
    st.dataframe(df_resumen_general)

    st.subheader("🏆 Top 5 Mayor Estatura")
    st.dataframe(df_top_estatura)

    st.subheader("🏋️ Top 5 Mayor Peso")
    st.dataframe(df_top_peso)

    st.subheader("📊 Resumen Estadístico (Estatura, Peso, IMC)")
    st.dataframe(df_resumen_estadistico)
