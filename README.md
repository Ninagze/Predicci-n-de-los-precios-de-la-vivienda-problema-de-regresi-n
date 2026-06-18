# 🏠 PropTech Analytics: Sistema Inteligente de Tasación Inmobiliaria

Este repositorio contiene el proyecto final de bootcamp enfocado en el desarrollo de un producto de datos de extremo a extremo (*End-to-End*) para el sector inmobiliario (*PropTech*).

---

## 🎯 Objetivo de Negocio
El objetivo principal es eliminar la subjetividad y optimizar el tiempo en el proceso de tasación de viviendas. Hemos construido una herramienta interactiva dirigida a **agencias inmobiliarias y compradores particulares** que permite estimar de forma realista y automatizada el precio de mercado de un inmueble antes de su publicación o compra, basándose en sus dimensiones físicas y comodidades.

---

## 🛠️ Enfoque Técnico y Metodología

### 1. Análisis Exploratorio (EDA) & Preprocesamiento
* **Tratamiento de Outliers:** Implementación del método del Rango Intercuartílico (IQR) en las variables continuas (`area` y `price`) para eliminar valores atípicos y estabilizar el comportamiento de los modelos de regresión.
* **Feature Engineering:** Mapeo de variables cualitativas binarias (`mainroad`, `airconditioning`, `basement`, etc.) a formato numérico (0/1) y transformación de variables categóricas multiclase (`furnishingstatus`) mediante **One-Hot Encoding** (`drop_first=True`) para prevenir la multicolinealidad.

### 2. Modelado Predictivo
Al tratarse de un problema de **Regresión**, se evaluaron y compararon diferentes enfoques algorítmicos en base a su R² y Error Absoluto Medio (MAE):
* Regresión Lineal (*Baseline*)
* Random Forest Regressor
* Gradient Boosting Regressor *(Algoritmo seleccionado por su rendimiento superior).*

---

## 📁 Estructura del Repositorio
```text
Housing-Prices-Prediction/
├── main.py                # Aplicación interactiva de Streamlit
├── requirements.txt       # Librerías y dependencias del proyecto
├── data/
│   ├── raw/               # Dataset original (Housing.csv)
│   └── processed/         # Datasets limpios tras el preprocesamiento
├── notebooks/
│   ├── 01_eda.ipynb       # Análisis Exploratorio de Datos
│   ├── 02_preprocesamiento.ipynb
│   └── 03_modelado.ipynb  # Entrenamiento y evaluación de algoritmos
└── models/
    └── best_house_predictor.pkl  # Modelo entrenado final exportado
