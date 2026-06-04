import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker

from sklearn.linear_model import LinearRegression
from sklearn.metrics import (
    r2_score,
    mean_absolute_error,
    mean_squared_error
)

def regresion_usa(df, df3):

    us_inversion = df3[
        df3['Entidad'] == 'Estados Unidos'
    ][['Anio', 'Inversion_privada_IA']]

    us_empleo = df[
        df['Entidad'] == 'Estados Unidos'
    ][['Anio', 'Proporcion_empleos_IA']]

    df_final = pd.merge(
        us_inversion,
        us_empleo,
        on='Anio'
    ).dropna()

    X = df_final[['Inversion_privada_IA']]
    Y = df_final['Proporcion_empleos_IA']

    modelo = LinearRegression()

    modelo.fit(X, Y)

    Y_pred = modelo.predict(X)

    return {
        "modelo": modelo,
        "df_final": df_final,
        "Y_pred": Y_pred,
        "R2": r2_score(Y, Y_pred),
        "MAE": mean_absolute_error(Y, Y_pred),
        "MSE": mean_squared_error(Y, Y_pred),
        "Intercepto": modelo.intercept_,
        "Pendiente": modelo.coef_[0]
    }

def grafico_regresion(resultado):

    df_final = resultado["df_final"]

    Y_pred = resultado["Y_pred"]

    fig, ax = plt.subplots(figsize=(10,5))

    ax.scatter(
        df_final['Inversion_privada_IA'],
        df_final['Proporcion_empleos_IA']
    )

    ax.plot(
        df_final['Inversion_privada_IA'],
        Y_pred,
        color='red'
    )

    ax.set_title(
        'Regresión Lineal: Inversión vs Empleo IA'
    )

    ax.set_xlabel(
        'Inversión Privada IA'
    )

    ax.set_ylabel(
        'Proporción Empleos IA'
    )

    ax.xaxis.set_major_formatter(
        ticker.FuncFormatter(
            lambda x, pos: f'${x/1e9:.1f}B'
        )
    )

    return fig

def grafico_predicciones(resultado):

    df_final = resultado["df_final"]

    Y_real = df_final['Proporcion_empleos_IA']

    Y_pred = resultado["Y_pred"]

    fig, ax = plt.subplots(figsize=(7,5))

    ax.scatter(
        Y_real,
        Y_pred
    )

    ax.plot(
        [Y_real.min(), Y_real.max()],
        [Y_real.min(), Y_real.max()],
        color='red'
    )

    ax.set_title(
        'Valores Reales vs Predichos'
    )

    ax.set_xlabel('Valores Reales')

    ax.set_ylabel('Valores Predichos')

    return fig