import streamlit as st
import pandas as pd

# ============================
#  IMPORTAR SECCIONES
# ============================
from views import (
    v_0_procesamiento,
    v_1_estadisticas,
    v_2_graficas,
)

# ============================
#  IMPORTAR UTILIDADES
# ============================
from utils.data_inputations import data_imputation
from utils.add_colunms import add_columns

# ============================
# 🔧 CONFIGURACIÓN INICIAL
# ============================
st.set_page_config(
    page_title="🎒 Dashboard Estudiantil",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ============================
# 💅 ESTILOS PERSONALIZADOS
# ============================
st.markdown(
    """
    <style>
    .block-container {
        max-width: 70%;
        margin: auto;
        padding-top: 2rem;
    }
    h1, h2, h3 {
        text-align: center;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ============================
# 📂 CARGA DE DATOS
# ============================
@st.cache_data
def load_data(path: str) -> pd.DataFrame:
    return pd.read_excel(path)

df = load_data('./students.xlsx')
df_inputation = data_imputation(df)
df_final = add_columns(df_inputation)

# ============================
# 🧭 NAVEGACIÓN
# ============================
pages = {
    "📘 Procesamiento de Datos": lambda: v_0_procesamiento.mostrar(df, df_inputation, df_final),
    "📊 Estadísticas Básicas": lambda: v_1_estadisticas.mostrar(df_final),
    "📈 Gráficas": lambda: v_2_graficas.mostrar(df_final),
}

st.sidebar.title("🔍 Navegación")
selected_page = st.sidebar.radio("Selecciona una sección:", list(pages.keys()))

st.title("🎒 Dashboard Estudiantil")

pages[selected_page]()