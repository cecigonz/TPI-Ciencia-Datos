
import pandas as pd
import numpy as np

def cargar_dataset_empleos():

    csv_url = 'https://drive.google.com/uc?export=download&id=1rovAHwhYdCHz2JNNEyjS4JYrrrHOgTrj'

    df = pd.read_csv(csv_url)

    columnas_es = {
        'Entity': 'Entidad',
        'Code': 'Codigo',
        'Year': 'Anio',
        'Share of artificial intelligence jobs among all job postings':
        'Proporcion_empleos_IA'
    }

    df = df.rename(columns=columnas_es)

    entidades_es = {
    'Australia': 'Australia',
    'Austria': 'Austria',
    'Belgium': 'Bélgica',
    'Canada': 'Canadá',
    'Chile': 'Chile',
    'Croatia': 'Croacia',
    'France': 'Francia',
    'Germany': 'Alemania',
    'Hong Kong': 'Hong Kong',
    'Italy': 'Italia',
    'Luxembourg': 'Luxemburgo',
    'Mexico': 'México',
    'Netherlands': 'Países Bajos',
    'New Zealand': 'Nueva Zelanda',
    'Poland': 'Polonia',
    'Singapore': 'Singapur',
    'Spain': 'España',
    'Sweden': 'Suecia',
    'Switzerland': 'Suiza',
    'United Arab Emirates': 'Emiratos Árabes Unidos',
    'United Kingdom': 'Reino Unido',
    'United States': 'Estados Unidos'
}

    df['Entidad'] = df['Entidad'].replace(entidades_es)

    # resto de limpieza

    paises_europa = [
        'Austria',
        'Bélgica',
        'Croacia',
        'Francia',
        'Alemania',
        'Italia',
        'Luxemburgo',
        'Países Bajos',
        'Polonia',
        'España',
        'Suecia',
        'Suiza',
        'Reino Unido'
    ]

    # Mundo
    df_mundo = df.copy()
    df_mundo['Region'] = 'Mundo'

    # Europa
    df_europa = df[
        df['Entidad'].isin(paises_europa)
    ].copy()

    df_europa['Region'] = 'Europa'

    # Estados Unidos
    df_usa = df[
        df['Entidad'] == 'Estados Unidos'
    ].copy()

    df_usa['Region'] = 'Estados Unidos'

    # Unir todo
    df_segmentado = pd.concat(
        [df_mundo, df_europa, df_usa],
        ignore_index=True
    )

    # Promedios por región y año
    df_promedio_regional = (
        df_segmentado
        .groupby(
            ['Region', 'Anio'],
            as_index=False
        )['Proporcion_empleos_IA']
        .mean()
    )
    return df, df_promedio_regional

import matplotlib.pyplot as plt
import seaborn as sns

def grafico_empleos(df):

    fig, ax = plt.subplots(figsize=(12,6))

    sns.lineplot(
        data=df,
        x='Anio',
        y='Proporcion_empleos_IA',
        hue='Entidad',
        marker='o',
        ax=ax
    )

    ax.set_title('Ofertas de trabajo relacionadas con IA')
    ax.set_xlabel('Año')
    ax.set_ylabel('Proporción')

    return fig

def estadisticas_empleos(df):

    return {
        "Media": df['Proporcion_empleos_IA'].mean(),
        "Mediana": df['Proporcion_empleos_IA'].median(),
        "Varianza": df['Proporcion_empleos_IA'].var(),
        "Desvio": df['Proporcion_empleos_IA'].std()
    }

def boxplot_empleos(df):

    fig, ax = plt.subplots(figsize=(8,4))

    sns.boxplot(
        x=df['Proporcion_empleos_IA'],
        ax=ax
    )

    ax.set_title("Distribución de empleos IA")

    return fig

def tendencia_empleos(df):

    fig, ax = plt.subplots(figsize=(10,5))

    sns.lineplot(
        data=df,
        x='Anio',
        y='Proporcion_empleos_IA',
        estimator=np.mean,
        errorbar=None,
        marker='o',
        ax=ax
    )

    ax.set_title(
        'Tendencia Promedio de Empleos IA por Año'
    )

    ax.set_xlabel('Año')

    ax.set_ylabel(
        'Proporción de empleos IA'
    )

    ax.grid(True)

    return fig

def correlacion_tendencia_empleos(df):

    df_num = df[
        ['Anio', 'Proporcion_empleos_IA']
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