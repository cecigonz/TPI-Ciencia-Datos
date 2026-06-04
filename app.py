import streamlit as st

from data.dataset_empleos import (cargar_dataset_empleos, grafico_empleos, estadisticas_empleos, boxplot_empleos)
from data.dataset_empleos import (tendencia_empleos, correlacion_tendencia_empleos)
from data.dataset_inversiones import (cargar_dataset_inversion, grafico_inversion, estadisticas_inversion, boxplot_inversion, cuartiles_inversion, tendencia_inversion, correlacion_tendencia_inversion)
from analysis.correlaciones import (correlacion_usa,grafico_correlacion_usa, correlacion_europa, grafico_correlacion_europa, correlacion_mundo, grafico_correlacion_mundo)
from analysis.regresion import (regresion_usa, grafico_regresion, grafico_predicciones)

st.set_page_config(
    page_title="TPI Ciencia de Datos",
    layout="wide"
)

st.title("📊 TPI Ciencia de Datos")
st.subheader("Relación entre inversión privada en IA y demanda laboral")

# Cargar datos
df, df_promedio_regional = cargar_dataset_empleos()
df3 = cargar_dataset_inversion()

# Menú lateral
pagina = st.sidebar.selectbox(
    "Seleccione una sección",
    [
        "Inicio",
        "Dataset Empleos",
        "Dataset Inversión",
        "Correlaciones",
        "Regresión Lineal"
    ]
)

# Página inicio
if pagina == "Inicio":

    st.markdown("""
    ### Trabajo Práctico Integrador

    Este proyecto analiza la relación entre:

    - Inversión privada en Inteligencia Artificial
    - Demanda laboral de perfiles relacionados con IA

    Utilizando datos internacionales entre 2014 y 2025.
    """)

# Dataset empleos
elif pagina == "Dataset Empleos":

    st.header("Dataset de Empleos IA")

    st.write("Cantidad de registros:", len(df))

    st.dataframe(df.head())

    st.subheader("Gráfico")

    fig = grafico_empleos(df)

    st.pyplot(fig)
    
    st.subheader("Estadísticas")

    stats = estadisticas_empleos(df)

    st.write(stats)

    st.subheader("Cuartiles, Percentiles y Valores Atípicos")

    fig_box = boxplot_empleos(df)

    st.pyplot(fig_box)

    st.subheader("Análisis de la Tendencia")

    corr = correlacion_tendencia_empleos(df)

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Correlación Pearson",
            round(corr["Pearson"],4)
        )

    with col2:
        st.metric(
            "Correlación Spearman",
            round(corr["Spearman"],4)
        )

    fig_tendencia = tendencia_empleos(df)

    st.pyplot(fig_tendencia)
    

# Dataset inversión
elif pagina == "Dataset Inversión":

    st.header("Dataset de Inversión IA")

    st.write("Cantidad de registros:", len(df3))

    st.dataframe(df3.head())

    fig = grafico_inversion(df3)

    st.pyplot(fig)

    st.subheader("Estadísticas")

    stats = estadisticas_inversion(df3)

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Media",
            round(stats["Media"], 2)
        )

    with col2:
        st.metric(
            "Mediana",
            round(stats["Mediana"], 2)
        )

    with col3:
        st.metric(
            "Varianza",
            round(stats["Varianza"], 2)
        )

    with col4:
        st.metric(
            "Desvío",
            round(stats["Desvio"], 2)
        )

    st.subheader("Cuartiles y Valores Atípicos")

    cuartiles = cuartiles_inversion(df3)

    col0, col1, col2, col3, col4 = st.columns([1, 2, 2, 2, 1])

    with col1:
        st.metric(
            "Q1",
            round(cuartiles["Q1"],2)
        )

    with col2:
        st.metric(
            "Q3",
            round(cuartiles["Q3"],2)
        )

    with col3:
        st.metric(
            "IQR",
            round(cuartiles["IQR"],2)
        )

    fig_box = boxplot_inversion(df3)

    st.pyplot(fig_box)

    st.subheader("Análisis de Tendencia")

    corr = correlacion_tendencia_inversion(df3)

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Pearson",
            round(corr["Pearson"],4)
        )

    with col2:
        st.metric(
            "Spearman",
            round(corr["Spearman"],4)
        )

    fig_tendencia = tendencia_inversion(df3)

    st.pyplot(fig_tendencia)


# Correlaciones
elif pagina == "Correlaciones":

    st.header("Análisis de Correlación")

    st.subheader("Caso Estados Unidos")
    resultado = correlacion_usa(df, df3)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Correlación de Pearson",
            round(resultado["Pearson"], 4)
        )

    with col2:
        st.metric(
            "Correlación de Spearman",
            round(resultado["Spearman"], 4)
        )

    with col3:
        st.metric(
            "Distancia Euclidiana",
            round(resultado["Distancia Euclidiana"], 4)
        )

    fig = grafico_correlacion_usa(df, df3)

    st.pyplot(fig)
    st.info(
    "El gráfico compara la evolución de la inversión privada en IA "
    "y la proporción de ofertas laborales relacionadas con IA en Estados Unidos."
    )

    st.divider()

    st.subheader("Caso Europeo")

    resultado_europa = correlacion_europa(
    df_promedio_regional,
    df3
)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Correlación de Pearson",
            round(resultado_europa["Pearson"], 4)
        )

    with col2:
        st.metric(
            "Correlación de Spearman",
            round(resultado_europa["Spearman"], 4)
        )

    with col3:
        st.metric(
            "Distancia Euclidiana",
            round(
                resultado_europa["Distancia Euclidiana"],
                4
            )
        )

        fig = grafico_correlacion_europa(
        df_promedio_regional,
        df3
    )

    st.pyplot(fig)

    st.info(
    "El gráfico compara la evolución de la inversión privada en IA "
    "y la proporción de ofertas laborales relacionadas con IA en Europa."
    )

    st.divider()

    st.subheader("Mundo")

    resultado_mundo = correlacion_mundo(
        df_promedio_regional,
        df3
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Correlación de Pearson",
            round(resultado_mundo["Pearson"], 4)
        )

    with col2:
        st.metric(
            "Correlación de Spearman",
            round(resultado_mundo["Spearman"], 4)
        )

    with col3:
        st.metric(
            "Distancia Euclidiana",
            round(
                resultado_mundo["Distancia Euclidiana"],
                4
            )
        )

    fig = grafico_correlacion_mundo(
    df_promedio_regional,
    df3
)

    st.pyplot(fig)
    st.info(
    "El gráfico compara la evolución de la inversión privada en IA "
    "y la proporción de ofertas laborales relacionadas con IA en Resto del Mundo."
    )


elif pagina == "Regresión Lineal":

    st.header("📈 Regresión Lineal - Estados Unidos")

    st.markdown("""
    Se utiliza una regresión lineal simple para analizar la relación entre:

    - Variable independiente (X): Inversión privada en IA
    - Variable dependiente (Y): Proporción de empleos relacionados con IA

    El objetivo es determinar en qué medida la inversión privada puede explicar
    el crecimiento de la demanda laboral vinculada a Inteligencia Artificial.
    """)

    resultado = regresion_usa(df, df3)

    st.subheader("Métricas del modelo")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "R²",
            round(resultado["R2"], 4)
        )

    with col2:
        st.metric(
            "MAE",
            round(resultado["MAE"], 4)
        )

    with col3:
        st.metric(
            "MSE",
            round(resultado["MSE"], 4)
        )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Intercepto (β₀)",
            round(resultado["Intercepto"], 4)
        )

    with col2:
        st.metric(
            "Pendiente (β₁)",
            round(resultado["Pendiente"], 10)
        )

    st.divider()

    st.subheader("Recta de Regresión")

    fig_regresion = grafico_regresion(resultado)

    st.pyplot(fig_regresion)

    st.info(
        "La línea roja representa la recta de regresión ajustada a los datos observados."
    )

    st.divider()

    st.subheader("Valores Reales vs Predichos")

    fig_pred = grafico_predicciones(resultado)

    st.pyplot(fig_pred)

    st.info(
        "Cuanto más cerca se encuentren los puntos de la línea ideal, "
        "mejor será el ajuste del modelo."
    )

    st.divider()

    st.subheader("Interpretación")

    st.markdown(f"""
    - El modelo obtuvo un coeficiente de determinación **R² = {resultado['R2']:.4f}**.
    - Esto indica qué proporción de la variabilidad de la demanda laboral puede explicarse mediante la inversión privada en IA.
    - La pendiente positiva sugiere que existe una relación directa entre ambas variables.
    - Los indicadores obtenidos respaldan la hipótesis de que el aumento de la inversión privada en Inteligencia Artificial está asociado con un incremento en la demanda laboral relacionada con esta tecnología.
    """)
    