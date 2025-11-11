import pandas as pd
import numpy as np

def data_imputation(df: pd.DataFrame) -> pd.DataFrame:

    df_copy = df.copy()
    # -------------------------------
    # 1. Fecha de nacimiento
    # Imputar por la fecha que más se repite (moda)
    # -------------------------------
    moda_fecha = df_copy['Fecha_Nacimiento'].mode()
    if len(moda_fecha) > 0:
        df_copy['Fecha_Nacimiento'] = df_copy['Fecha_Nacimiento'].fillna(moda_fecha[0])

    # Convertir a tipo fecha AAAA-MM-DD
    df_copy["Fecha_Nacimiento"] = pd.to_datetime(df_copy["Fecha_Nacimiento"]).dt.date

    # -------------------------------
    # 2. Estatura
    # Promedio
    # -------------------------------
    prom_estatura = df_copy['Estatura'].mean()
    df_copy['Estatura'] = df_copy['Estatura'].fillna(prom_estatura)

    # -------------------------------
    # 3. Peso
    # Promedio
    # -------------------------------
    prom_peso = df_copy['Peso'].mean()
    df_copy['Peso'] = df_copy['Peso'].fillna(prom_peso)

    # -------------------------------
    # 4. RH
    # Pasar todo a minúscula
    # Imputar por la moda
    # -------------------------------
    df_copy['RH'] = df_copy['RH'].astype(str).str.lower().replace('nan', np.nan)
    moda_rh = df_copy['RH'].mode()
    if len(moda_rh) > 0:
        df_copy['RH'] = df_copy['RH'].fillna(moda_rh[0])

    # -------------------------------
    # 5. Color de cabello
    # Minúsculas + moda
    # -------------------------------
    df_copy['Color_Cabello'] = df_copy['Color_Cabello'].astype(str).str.lower().replace('nan', np.nan)
    moda_cabello = df_copy['Color_Cabello'].mode()
    if len(moda_cabello) > 0:
        df_copy['Color_Cabello'] = df_copy['Color_Cabello'].fillna(moda_cabello[0])

    # -------------------------------
    # 6. Talla de zapato
    # Promedio
    # -------------------------------
    prom_talla = df_copy['Talla_Zapato'].mean()
    df_copy['Talla_Zapato'] = df_copy['Talla_Zapato'].fillna(prom_talla)

    # -------------------------------
    # 7. Barrio de residencia
    # Minúsculas + moda
    # -------------------------------
    df_copy['Barrio_Residencia'] = df_copy['Barrio_Residencia'].astype(str).str.lower().replace('nan', np.nan)
    moda_barrio = df_copy['Barrio_Residencia'].mode()
    if len(moda_barrio) > 0:
        df_copy['Barrio_Residencia'] = df_copy['Barrio_Residencia'].fillna(moda_barrio[0])
    
    return df_copy