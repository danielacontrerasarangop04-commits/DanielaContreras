
# 🌿 Dashboard EDA — Calidad del Aire en Colombia

![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)

## Descripción del proyecto

Este proyecto transforma el análisis exploratorio de datos (EDA) realizado en la Tarea 3 del curso **Programación para el Análisis de Datos (203008069)** de la UNAD en un **dashboard interactivo** publicado en internet con Streamlit.

El dataset utilizado es el de **Calidad del Aire en Colombia (Promedio Anual)**, recopilado por el IDEAM, que contiene mediciones de contaminantes atmosféricos (PM10, PM2.5, etc.) en diferentes estaciones y municipios del país. El objetivo es comunicar los hallazgos a una **audiencia no técnica** (directivos, tomadores de decisiones) mediante visualizaciones claras, filtros interactivos y una narrativa analítica accesible.

El dashboard incluye: exploración de datos con métricas clave, tres visualizaciones interactivas, la validación estadística de la Tarea 3 explicada en lenguaje claro, y una sección de hallazgos y recomendaciones.

## 🔗 Dashboard publicado

👉 **[Ver dashboard en Streamlit](https://TU-USUARIO.streamlit.app/TU-APP)**

## 📸 Captura de pantalla

![Captura del dashboard](captura_dashboard.png)

## 🔍 Hallazgos principales

1. Las concentraciones de contaminantes varían notablemente entre municipios.
2. Los datos muestran picos de contaminación puntuales que superan los límites.
3. La mayoría de los registros se ubican en un rango moderado, con episodios críticos.
4. La prueba estadística confirma diferencias significativas entre tipos de contaminantes.
5. Se recomienda priorizar municipios con niveles altos y activar alertas en picos.

## ⚙️ Instalación y ejecución local

```bash
# 1. Clonar el repositorio
git clone https://github.com/TU-USUARIO/Tarea4_Daniela_Contreras_Grupo6.git
cd Tarea4_Daniela_Contreras_Grupo6

# 2. Crear entorno virtual (opcional)
python -m venv venv
source venv/bin/activate        # En Windows: venv\Scripts\activate

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Ejecutar la aplicación
streamlit run app.py
