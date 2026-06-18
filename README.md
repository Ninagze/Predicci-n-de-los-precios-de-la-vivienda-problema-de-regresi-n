# 🏡 Tasador Inmobiliario Inteligente (PropTech ML Project)

## 🎯 Objetivo del Proyecto
Este proyecto final nace con el objetivo de resolver una problemática real en el sector...
Hemos desarrollado una herramienta interactiva dirigida a *agencias inmobiliarias y...*

## 📊 Dataset Principal
El modelo se ha entrenado utilizando un dataset histórico de viviendas (Housing.csv):
* *Estructurales:* Superficie (área), número de habitaciones, baños, plantas...
* *Comodidades:* Aire acondicionado, calefacción, sótano, habitación de invitados...
* *Estado y Ubicación:* Estado de amueblado (furnishingstatus) y si se encuentra...

(Nota de evaluación: Como contingencia ante la guía del proyecto, se ha reservado un Dataset Plan B...)

## 🛠️ Estructura del Repositorio
* data/raw/: Datos originales en bruto.
* data/processed/: Datos limpios y listos tras el Feature Engineering.
* notebooks/: Flujo de trabajo ordenado paso a paso (EDA, Preprocesamiento y Modelado).
* models/: El mejor modelo predictivo exportado.
* app/: Aplicación interactiva construida en *Streamlit*.

## 🚀 Cómo ejecutar la aplicación
1. Instala las dependencias: pip install -r requirements.txt
2. Ejecuta la app: streamlit run app/main.py
