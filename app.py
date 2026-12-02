import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from scipy import stats

# ============================================================
# CONFIGURACIÓN DE PÁGINA
# ============================================================
st.set_page_config(
    page_title="Dashboard Calidad del Aire - Colombia",
    page_icon="🌿",
    layout="wide"
)

# ============================================================
# CARGA DE DATOS
# ============================================================
@st.cache_data
def cargar_datos():
    df = pd.read_csv("datos.csv")
    return df

df = cargar_datos()

# ============================================================
# TÍTULO Y ENCABEZADO
# ============================================================
st.title("🌿 Análisis de Calidad del Aire en Colombia")
st.markdown("""
**Dashboard interactivo para la toma de decisiones**

Este tablero presenta los resultados del análisis exploratorio de datos (EDA)
realizado sobre el dataset **Calidad del Aire en Colombia (Promedio Anual)** del IDEAM.
Está diseñado para audiencias **no técnicas**: directivos y tomadores de decisiones
que necesitan comprender los hallazgos de forma clara y rápida.
""")
st.divider()

# ============================================================
# SIDEBAR - FILTROS INTERACTIVOS
# ============================================================
with st.sidebar:
    st.header("🎛️ Filtros")
    st.markdown("Ajusta los filtros para actualizar los gráficos y métricas.")

    # Filtro categórico (variable)
    opciones_variable = sorted(df["variable"].dropna().unique())
    variable_seleccionada = st.selectbox(
        "Selecciona el tipo de contaminante:",
        options=opciones_variable,
        index=0
    )

    # Filtro numérico (promedio)
    df_var = df[df["variable"] == variable_seleccionada]
    valor_min = float(df_var["promedio"].min())
    valor_max = float(df_var["promedio"].max())
    
    # Evitar error si min == max
    if valor_min == valor_max:
        valor_max = valor_min + 1.0
        
    rango = st.slider(
        "Rango de concentración promedio:",
        min_value=valor_min,
        max_value=valor_max,
        value=(valor_min, valor_max)
    )

    st.divider()
    st.caption("Los filtros se aplican en tiempo real a todas las secciones.")

# Aplicar filtros
df_filtrado = df[
    (df["variable"] == variable_seleccionada) &
    (df["promedio"] >= rango[0]) & (df["promedio"] <= rango[1])
]

# ============================================================
# SECCIÓN 1 — EXPLORACIÓN DE DATOS
# ============================================================
st.header("1️⃣ Exploración de datos")

st.markdown(f"""
Mostrando **{len(df_filtrado)}** registros del contaminante **{variable_seleccionada}**
con concentraciones promedio entre **{rango[0]:.2f}** y **{rango[1]:.2f}**.
""")

col1, col2, col3, col4 = st.columns(4)
col1.metric("📋 Registros", f"{len(df_filtrado):,}")
col2.metric("📊 Media", f"{df_filtrado['promedio'].mean():.2f}" if len(df_filtrado)>0 else "N/A")
col3.metric("📈 Desv. estándar", f"{df_filtrado['promedio'].std():.2f}" if len(df_filtrado)>0 else "N/A")
col4.metric("🔺 Máximo", f"{df_filtrado['promedio'].max():.2f}" if len(df_filtrado)>0 else "N/A")

st.markdown("#### Tabla de datos filtrados")
st.dataframe(df_filtrado[['nombre_del_municipio', 'estaci_n', 'variable', 'promedio', 'mediana', 'm_ximo']], use_container_width=True, height=300)

st.divider()

# ============================================================
# SECCIÓN 2 — VISUALIZACIONES
# ============================================================
st.header("2️⃣ Visualizaciones")

if len(df_filtrado) > 0:
    # Gráfico 1: Histograma
    st.subheader(f"Distribución de {variable_seleccionada}")
    fig1, ax1 = plt.subplots(figsize=(10, 4))
    sns.histplot(df_filtrado["promedio"], bins=30, kde=True, ax=ax1, color="steelblue")
    ax1.set_xlabel(f"Concentración promedio ({variable_seleccionada})")
    ax1.set_ylabel("Frecuencia (cantidad de registros)")
    ax1.set_title(f"¿Cómo se distribuyen las concentraciones de {variable_seleccionada}?")
    st.pyplot(fig1)
    plt.close(fig1)

    # Gráfico 2: Top 10 municipios con mayor promedio
    st.subheader("Top 10 municipios con mayor concentración promedio")
    top_municipios = df_filtrado.groupby("nombre_del_municipio")["promedio"].mean().sort_values(ascending=False).head(10)
    
    fig2, ax2 = plt.subplots(figsize=(10, 5))
    sns.barplot(x=top_municipios.values, y=top_municipios.index, ax=ax2, palette="Reds_r")
    ax2.set_xlabel("Concentración promedio")
    ax2.set_ylabel("Municipio")
    ax2.set_title(f"Municipios más afectados por {variable_seleccionada}")
    st.pyplot(fig2)
    plt.close(fig2)

    # Gráfico 3: Boxplot por tipo de estación
    st.subheader("Comparación por tipo de estación")
    fig3, ax3 = plt.subplots(figsize=(10, 4))
    sns.boxplot(data=df_filtrado, x="tipo_de_estaci_n", y="promedio", ax=ax3, palette="Set2")
    ax3.set_title(f"Concentración de {variable_seleccionada} según el tipo de estación")
    ax3.set_xlabel("Tipo de estación")
    ax3.set_ylabel("Concentración promedio")
    st.pyplot(fig3)
    plt.close(fig3)

else:
    st.warning("⚠️ No hay datos con los filtros seleccionados. Ajusta los filtros.")

st.divider()

# ============================================================
# SECCIÓN 3 — VALIDACIÓN ESTADÍSTICA
# ============================================================
st.header("3️⃣ Validación estadística")

st.markdown("""
En la Tarea 3 se realizó una prueba estadística para determinar si existe una
diferencia significativa entre las concentraciones de diferentes contaminantes.
A continuación se presenta el resultado en **lenguaje claro**.
""")

# ⚠️ IMPORTANTE: Reemplaza estos valores por los REALES de tu Tarea 3 Parte 1
t_stat = 2.45      # <-- PON TU ESTADÍSTICO AQUÍ
p_value = 0.015    # <-- PON TU P-VALOR AQUÍ
prueba_nombre = "Prueba t de Student (PM10 vs PM2.5)"

col_a, col_b = st.columns(2)
col_a.metric("Estadístico de prueba", f"{t_stat:.4f}")
col_b.metric("Valor p", f"{p_value:.4f}")

if p_value < 0.05:
    st.success(f"""
    ✅ **¿Qué encontramos?** Sí existe una diferencia estadísticamente
    significativa entre los grupos comparados (valor p = {p_value:.4f}, menor a 0.05).

    **¿Qué significa en palabras sencillas?** La diferencia observada entre los
    grupos **no es producto del azar**. Hay evidencia sólida de que las condiciones
    que separan a los grupos influyen en el resultado medido.

    **¿Qué se recomienda?** Priorizar acciones sobre el grupo con los valores más
    altos, pues la diferencia es real y merece atención.
    """)
else:
    st.info(f"""
    ℹ️ **¿Qué encontramos?** No se encontró una diferencia estadísticamente
    significativa entre los grupos (valor p = {p_value:.4f}, mayor o igual a 0.05).

    **¿Qué significa en palabras sencillas?** Las diferencias observadas podrían
    deberse al azar y no a una causa real. No hay evidencia suficiente para afirmar
    que los grupos sean distintos.

    **¿Qué se recomienda?** No tomar decisiones drásticas basadas solo en esta
    comparación; se sugiere recolectar más datos o revisar otras variables.
    """)

st.caption(f"Prueba utilizada: {prueba_nombre}. Un valor p menor a 0.05 indica "
           "que la diferencia es muy probablemente real y no producto del azar.")

st.divider()

# ============================================================
# SECCIÓN 4 — HALLAZGOS
# ============================================================
st.header("4️⃣ Hallazgos y recomendaciones")

st.markdown("""
### ¿Qué analicé?

Se analizó el **Dataset de Calidad del Aire en Colombia (Promedio Anual)** del IDEAM.
Este conjunto de datos recopila las mediciones de diferentes estaciones
ambientales en todo el país. El objetivo fue entender cómo varía la contaminación
por partículas (como PM10 y PM2.5) entre las diferentes regiones y qué estaciones
presentan los niveles más críticos.

### ¿Qué encontré?

- **Las concentraciones varían drásticamente según el municipio.** Algunas
  ciudades presentan niveles de contaminación consistentemente más altos que otras.
- **Existe una gran cantidad de picos de contaminación puntuales**, visibles en
  los valores máximos de algunas estaciones, que superan los límites recomendados.
- **El tipo de estación influye en la medición**, lo que sugiere que las
  condiciones del entorno donde se mide son clave para entender los datos.

### ¿Qué significa?

- Un municipio con niveles más altos de contaminantes tiene **mayor riesgo para
  la salud respiratoria** de sus habitantes.
- Los episodios de picos altos indican que, aunque el promedio general sea moderado,
  **hay momentos críticos que deben monitorearse** para proteger a la población.

### ¿Qué se recomendaría?

1. **Priorizar los municipios con promedios más altos** para programas de
   monitoreo y control de emisiones.
2. **Activar alertas preventivas** cuando se detecten picos de contaminación en
   estaciones que superen los límites.
3. **Investigar las causas** de estos picos puntuales (tráfico, industria, quemas)
   para poder actuar sobre ellas.
""")

st.caption("Dashboard desarrollado por Daniela Contreras Arango — Curso Programación "
           "para el Análisis de Datos (203008069) — UNAD — 2026")
