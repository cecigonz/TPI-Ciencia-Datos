import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

def cargar_dataset_inversion():

    csv_url2 = 'https://drive.google.com/uc?export=download&id=1UlpmSkLHkRRSpOaWkZhfr6G-l39ECwh8'

    df3 = pd.read_csv(csv_url2)

    columnas_es3 = {
        'Entity': 'Entidad',
        'Code': 'Codigo',
        'Year': 'Anio',
        'Private investment in AI by region': 'Inversion_privada_IA'
    }

    df3 = df3.rename(columns=columnas_es3)
    entidades_es3 = {
    'Europe': 'Europa',
    'United States': 'Estados Unidos',
    'World': 'Mundo'
}

    df3['Entidad'] = df3['Entidad'].replace(entidades_es3)

    return df3

def grafico_inversion(df3):

    fig, ax = plt.subplots(figsize=(12,6))

    sns.lineplot(
        data=df3,
        x='Anio',
        y='Inversion_privada_IA',
        hue='Entidad',
        marker='o',
        ax=ax
    )

    return fig

def estadisticas_inversion(df3):

    return {
        "Media": df3['Inversion_privada_IA'].mean(),
        "Mediana": df3['Inversion_privada_IA'].median(),
        "Varianza": df3['Inversion_privada_IA'].var(),
        "Desvio": df3['Inversion_privada_IA'].std()
    }

def boxplot_inversion(df3):

    fig, ax = plt.subplots(figsize=(10,5))

    sns.boxplot(
        x=df3['Inversion_privada_IA'],
        ax=ax
    )

    ax.set_title(
        'Distribución de la Inversión Privada en IA'
    )

    return fig

def cuartiles_inversion(df3):

    q1 = df3['Inversion_privada_IA'].quantile(0.25)

    q3 = df3['Inversion_privada_IA'].quantile(0.75)

    iqr = q3 - q1

    return {
        "Q1": q1,
        "Q3": q3,
        "IQR": iqr
    }

def tendencia_inversion(df3):

    fig, ax = plt.subplots(figsize=(10,5))

    sns.lineplot(
        data=df3,
        x='Anio',
        y='Inversion_privada_IA',
        estimator=np.mean,
        errorbar=None,
        marker='o',
        ax=ax
    )

    ax.set_title(
        'Tendencia Promedio de la Inversión en IA'
    )

    ax.set_xlabel('Año')

    ax.set_ylabel(
        'Inversión Privada IA'
    )

    ax.grid(True)

    return fig

def correlacion_tendencia_inversion(df3):

    df_num = df3[
        ['Anio', 'Inversion_privada_IA']
    ]

    return {
        "Pearson":
            df_num.corr(
                method='pearson'
            ).iloc[0,1],

        "Spearman":
            df_num.corr(
                method='spearman'
            ).iloc[0,1]
    }