
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Configuración inicial
st.set_page_config(
    page_title="Dashboard Calidad del Aire",
    page_icon="🌎",
    layout="wide"
)

# Título
st.title("Dashboard Interactivo - Calidad del Aire en Colombia")

st.write(""" Este dashboard presenta los resultados del análisis exploratorio realizado sobre el dataset de Calidad del Aire en Colombia.
""")

# Cargar datos
df = pd.read_csv('/content/Calidad_del_Aire_en_Colombia_(Promedio_Anual)_20261118.csv')
st.write("Número de registros:", df.shape[0])
st.write("Número de columnas:", df.shape[1])

# SIDEBAR
st.sidebar.header("Filtros")

tipo_estacion = st.sidebar.selectbox(
    "Tipo de Estación",
    sorted(df["Tipo de Estación"].dropna().unique())
)

dias = st.sidebar.slider(
    "Máximo Días de Excedencias",
    0,
    int(df["Días de excedencias"].max()),
    int(df["Días de excedencias"].max())
)

df_filtrado = df[
    (df["Tipo de Estación"] == tipo_estacion) &
    (df["Días de excedencias"] <= dias)
]

# Mostrar Metricas

st.header("Indicadores Generales")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Registros",
    len(df_filtrado)
)

col2.metric(
    "Promedio Días Excedencias",
    round(df_filtrado["Días de excedencias"].mean(),2)
)

col3.metric(
    "Máximo Días Excedencias",
    round(df_filtrado["Días de excedencias"].max(),2)
)

#Mostrar datos

st.header("Datos Filtrados")

st.subheader("Información según los filtros seleccionados")

st.dataframe(df_filtrado)

#Grafico N° 1

st.header("Distribución de Días de Excedencias")

fig, ax = plt.subplots(figsize=(8,4))

sns.histplot(
    data=df_filtrado,
    x="Días de excedencias",
    bins=20,
    color="steelblue"
)

st.pyplot(fig)

# Segungo Grafico

st.header("Boxplot de Días de Excedencias")

fig2, ax2 = plt.subplots(figsize=(8,4))

sns.boxplot(
    y=df_filtrado["Días de excedencias"],
    color="lightgreen"
)

st.pyplot(fig2)

# Tercer Grafico
st.header("Relación entre Excedencias y Días")

fig3, ax3 = plt.subplots(figsize=(8,5))

sns.scatterplot(
    data=df_filtrado,
    x="Excedencias limite actual",
    y="Días de excedencias"
)

st.pyplot(fig3)

# Prueba estadistica
st.header("Validación Estadística")

st.write(""" En la Tarea 3 se realizó una prueba t para comparar Boyacá y Cundinamarca.

Resultado:

t = 0.0095

p = 0.9924

Como p > 0.05, no se encontraron diferencias estadísticamente significativas entre los grupos.""")

# Hallazgos

st.header("Narrativa Analítica para Audiencia No Técnica")

st.markdown("""
### ¿Qué analicé?

Se analizaron más de 30.000 registros relacionados con la calidad del aire en diferentes regiones de Colombia. Los datos provienen 
de estaciones de monitoreo ambiental encargadas de medir variables asociadas a la contaminación atmosférica y a los eventos donde
se superan los límites establecidos para algunos contaminantes.

### ¿Qué encontré?

Los resultados muestran que la mayoría de los registros pertenecen a estaciones fijas de monitoreo. También se observó que algunas estaciones reportan una
cantidad considerablemente mayor de días de excedencias, mientras que otras presentan pocos eventos durante el periodo analizado.
 Además, existe una relación entre la cantidad de excedencias registradas y el número de días en que estas ocurren.

### ¿Qué significa?

Estos hallazgos permiten identificar zonas donde podrían existir mayores riesgos asociados a la calidad del aire. Los lugares con más 
excedencias requieren una mayor atención por parte de las autoridades ambientales para comprender las causas de estos comportamientos
y evaluar posibles medidas de control.

### ¿Qué se recomendaría?

Se recomienda fortalecer el monitoreo en las estaciones que presentan mayores niveles de excedencias, realizar seguimientos periódicos
de las fuentes de emisión cercanas y utilizar la información obtenida como apoyo para la toma de decisiones relacionadas con la
protección de la salud pública y la gestión ambiental. También es importante mantener actualizadas las bases de datos para
facilitar futuros análisis y procesos de planeación.
""")
