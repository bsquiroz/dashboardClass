import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns

def mostrar(df):

    st.header("📈 Visualizaciones")

    # ============================
    # 1️⃣ PRIMERA FILA DE GRÁFICOS
    # ============================
    col1, col2 = st.columns(2)

    # ---- Distribución por edad (Barras) ----
    with col1:
        st.subheader("📊 Distribución por Edad")
        fig, ax = plt.subplots()
        sns.histplot(df["Edad"], bins=15, kde=False, ax=ax)
        ax.set_xlabel("Edad")
        ax.set_ylabel("Cantidad de Estudiantes")
        st.pyplot(fig)

    # ---- Distribución por tipo de sangre (Torta) ----
    with col2:
        st.subheader("🩸 Distribución por Tipo de Sangre")
        fig, ax = plt.subplots()
        df["RH"].value_counts().plot(
            kind="pie",
            autopct="%1.1f%%",
            ax=ax,
            ylabel=""
        )
        ax.set_title("Distribución por RH")
        st.pyplot(fig)

    # ============================
    # 2️⃣ SEGUNDA FILA DE GRÁFICOS
    # ============================
    col3, col4 = st.columns(2)

    # ---- Scatter Estatura vs Peso ----
    with col3:
        st.subheader("📍 Estatura vs Peso")
        fig, ax = plt.subplots()
        sns.scatterplot(
            data=df,
            x="Estatura",
            y="Peso",
            hue="RH",
            ax=ax
        )
        ax.set_xlabel("Estatura (cm)")
        ax.set_ylabel("Peso (kg)")
        st.pyplot(fig)

    # ---- Barras Color de Cabello ----
    with col4:
        st.subheader("💇 Distribución por Color de Cabello")
        fig, ax = plt.subplots()
        sns.countplot(
            data=df,
            x="Color_Cabello",
            order=df["Color_Cabello"].value_counts().index,
            ax=ax
        )
        ax.set_xlabel("Color de Cabello")
        ax.set_ylabel("Cantidad")
        plt.xticks(rotation=45)
        st.pyplot(fig)

    # ============================
    # 3️⃣ TERCERA FILA DE GRÁFICOS
    # ============================
    col5, col6 = st.columns(2)

    # ---- Línea Tallas de Zapatos ----
    with col5:
        st.subheader("👟 Distribución de Tallas de Zapatos")
        tallas = df["Talla_Zapato"].value_counts().sort_index()
        fig, ax = plt.subplots()
        ax.plot(tallas.index, tallas.values, marker="o")
        ax.set_xlabel("Talla")
        ax.set_ylabel("Cantidad")
        st.pyplot(fig)

    # ---- Top 10 Barrios ----
    with col6:
        st.subheader("🏘️ Top 10 Barrios")
        barrios = df["Barrio_Residencia"].value_counts().head(10)
        fig, ax = plt.subplots()
        sns.barplot(
            x=barrios.values,
            y=barrios.index,
            ax=ax
        )
        ax.set_xlabel("Cantidad")
        ax.set_ylabel("Barrio")
        st.pyplot(fig)
