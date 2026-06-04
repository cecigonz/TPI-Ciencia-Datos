from scipy.stats import pearsonr, spearmanr
from scipy.spatial.distance import euclidean
from sklearn.preprocessing import MinMaxScaler


import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker


def correlacion_usa(df, df3):

    us_inversion = df3[df3['Entidad'] == 'Estados Unidos'][['Anio', 'Inversion_privada_IA']]

    us_empleo = df[df['Entidad'] == 'Estados Unidos'][['Anio', 'Proporcion_empleos_IA']]

    df_final = pd.merge(
        us_inversion,
        us_empleo,
        on='Anio'
    ).dropna()

    x_jobs = df_final['Proporcion_empleos_IA'].values
    y_invest = df_final['Inversion_privada_IA'].values

    print(df_final)
    print(df_final.shape)

    pearson_corr, _ = pearsonr(x_jobs, y_invest)

    spearman_corr, _ = spearmanr(x_jobs, y_invest)

    scaler = MinMaxScaler()

    df_norm = pd.DataFrame(
        scaler.fit_transform(
            df_final[
                ['Proporcion_empleos_IA',
                 'Inversion_privada_IA']
            ]
        ),
        columns=['Jobs_Norm', 'Invest_Norm']
    )

    distancia = euclidean(
        df_norm['Jobs_Norm'],
        df_norm['Invest_Norm']
    )

    return {
        "Pearson": pearson_corr,
        "Spearman": spearman_corr,
        "Distancia Euclidiana": distancia
    }

def grafico_correlacion_usa(df, df3):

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

    fig, ax1 = plt.subplots(figsize=(12,6))

    # Eje izquierdo (Inversión)
    color_inv = 'tab:blue'

    ax1.set_xlabel('Año')
    ax1.set_ylabel(
        'Inversión Privada en IA (USD)',
        color=color_inv
    )

    ax1.plot(
        df_final['Anio'],
        df_final['Inversion_privada_IA'],
        color=color_inv,
        marker='o',
        linewidth=2,
        label='Inversión Privada'
    )

    ax1.tick_params(
        axis='y',
        labelcolor=color_inv
    )

    ax1.yaxis.set_major_formatter(
        ticker.FuncFormatter(
            lambda x, pos: f'${x/1e9:.1f}B'
        )
    )

    # Eje derecho (Empleos)
    ax2 = ax1.twinx()

    color_jobs = 'tab:orange'

    ax2.set_ylabel(
        'Proporción de Empleos IA (%)',
        color=color_jobs
    )

    ax2.plot(
        df_final['Anio'],
        df_final['Proporcion_empleos_IA'],
        color=color_jobs,
        marker='s',
        linestyle='--',
        linewidth=2,
        label='Empleos IA'
    )

    ax2.tick_params(
        axis='y',
        labelcolor=color_jobs
    )

    plt.title(
        'Relación entre Inversión Privada y Demanda Laboral en IA (Estados Unidos)'
    )

    plt.xticks(df_final['Anio'].unique())

    fig.tight_layout()

    return fig

def correlacion_europa(df_promedio_regional, df3):

    eur_inversion = df3[
        df3['Entidad'] == 'Europa'
    ][['Anio', 'Inversion_privada_IA']]

    eur_empleo = df_promedio_regional[
        df_promedio_regional['Region'] == 'Europa'
    ][['Anio', 'Proporcion_empleos_IA']]

    df_final = pd.merge(
        eur_inversion,
        eur_empleo,
        on='Anio'
    ).dropna()

    x_jobs = df_final['Proporcion_empleos_IA'].values
    y_invest = df_final['Inversion_privada_IA'].values

    pearson_corr, _ = pearsonr(x_jobs, y_invest)

    spearman_corr, _ = spearmanr(x_jobs, y_invest)

    scaler = MinMaxScaler()

    df_norm = pd.DataFrame(
        scaler.fit_transform(
            df_final[
                ['Proporcion_empleos_IA',
                 'Inversion_privada_IA']
            ]
        ),
        columns=['Jobs_Norm', 'Invest_Norm']
    )

    distancia = euclidean(
        df_norm['Jobs_Norm'],
        df_norm['Invest_Norm']
    )

    return {
        "Pearson": pearson_corr,
        "Spearman": spearman_corr,
        "Distancia Euclidiana": distancia
    }

def grafico_correlacion_europa(
    df_promedio_regional,
    df3
):

    eur_inversion = df3[
        df3['Entidad'] == 'Europa'
    ][['Anio', 'Inversion_privada_IA']]

    eur_empleo = df_promedio_regional[
        df_promedio_regional['Region'] == 'Europa'
    ][['Anio', 'Proporcion_empleos_IA']]

    df_final = pd.merge(
        eur_inversion,
        eur_empleo,
        on='Anio'
    ).dropna()

    fig, ax1 = plt.subplots(figsize=(12,6))

    color_inv = 'tab:blue'

    ax1.set_xlabel('Año')

    ax1.set_ylabel(
        'Inversión Privada IA (USD)',
        color=color_inv
    )

    ax1.plot(
        df_final['Anio'],
        df_final['Inversion_privada_IA'],
        color=color_inv,
        marker='o',
        linewidth=2
    )

    ax1.tick_params(
        axis='y',
        labelcolor=color_inv
    )

    ax1.yaxis.set_major_formatter(
        ticker.FuncFormatter(
            lambda x, pos: f'${x/1e9:.1f}B'
        )
    )

    ax2 = ax1.twinx()

    color_jobs = 'tab:orange'

    ax2.set_ylabel(
        'Proporción Empleos IA (%)',
        color=color_jobs
    )

    ax2.plot(
        df_final['Anio'],
        df_final['Proporcion_empleos_IA'],
        color=color_jobs,
        marker='s',
        linestyle='--',
        linewidth=2
    )

    ax2.tick_params(
        axis='y',
        labelcolor=color_jobs
    )

    plt.title(
        'Relación entre Inversión Privada y Empleos IA en Europa'
    )

    fig.tight_layout()

    return fig

def correlacion_mundo(df_promedio_regional, df3):

    world_inversion = df3[
        df3['Entidad'] == 'Mundo'
    ][['Anio', 'Inversion_privada_IA']]

    world_empleo = df_promedio_regional[
        df_promedio_regional['Region'] == 'Mundo'
    ][['Anio', 'Proporcion_empleos_IA']]

    df_final = pd.merge(
        world_inversion,
        world_empleo,
        on='Anio'
    ).dropna()

    x_jobs = df_final['Proporcion_empleos_IA'].values
    y_invest = df_final['Inversion_privada_IA'].values

    pearson_corr, _ = pearsonr(x_jobs, y_invest)

    spearman_corr, _ = spearmanr(x_jobs, y_invest)

    scaler = MinMaxScaler()

    df_norm = pd.DataFrame(
        scaler.fit_transform(
            df_final[
                ['Proporcion_empleos_IA',
                 'Inversion_privada_IA']
            ]
        ),
        columns=['Jobs_Norm', 'Invest_Norm']
    )

    distancia = euclidean(
        df_norm['Jobs_Norm'],
        df_norm['Invest_Norm']
    )

    return {
        "Pearson": pearson_corr,
        "Spearman": spearman_corr,
        "Distancia Euclidiana": distancia
    }

def grafico_correlacion_mundo(
    df_promedio_regional,
    df3
):

    world_inversion = df3[
        df3['Entidad'] == 'Mundo'
    ][['Anio', 'Inversion_privada_IA']]

    world_empleo = df_promedio_regional[
        df_promedio_regional['Region'] == 'Mundo'
    ][['Anio', 'Proporcion_empleos_IA']]

    df_final = pd.merge(
        world_inversion,
        world_empleo,
        on='Anio'
    ).dropna()

    fig, ax1 = plt.subplots(figsize=(12,6))

    color_inv = 'tab:green'

    ax1.set_xlabel('Año')

    ax1.set_ylabel(
        'Inversión Privada IA (USD)',
        color=color_inv
    )

    ax1.plot(
        df_final['Anio'],
        df_final['Inversion_privada_IA'],
        color=color_inv,
        marker='o',
        linewidth=2
    )

    ax1.tick_params(
        axis='y',
        labelcolor=color_inv
    )

    ax1.yaxis.set_major_formatter(
        ticker.FuncFormatter(
            lambda x, pos: f'${x/1e9:.1f}B'
        )
    )

    ax2 = ax1.twinx()

    color_jobs = 'tab:red'

    ax2.set_ylabel(
        'Proporción Empleos IA (%)',
        color=color_jobs
    )

    ax2.plot(
        df_final['Anio'],
        df_final['Proporcion_empleos_IA'],
        color=color_jobs,
        marker='s',
        linestyle='--',
        linewidth=2
    )

    ax2.tick_params(
        axis='y',
        labelcolor=color_jobs
    )

    plt.title(
        'Relación entre Inversión Privada y Empleos IA en el Mundo'
    )

    fig.tight_layout()

    return fig