import streamlit as st
import pandas as pd
import numpy as np
import joblib

# 1. Configuración de la página
st.set_page_config(
    page_title="PropTech Analytics | IA",
    page_icon="🏠",
    layout="wide"
)

# Estilo CSS personalizado para mejorar el diseño del botón y la métrica
# CORREGIDO: Al final del bloque usamos unsafe_allow_html=True
st.markdown("""
    <style>
    .stButton>button {
        background-color: #ff4b4b;
        color: white;
        font-size: 20px;
        font-weight: bold;
        height: 3em;
        border-radius: 10px;
        border: none;
        box-shadow: 0px 4px 10px rgba(0,0,0,0.1);
        transition: 0.3s;
    }
    .stButton>button:hover {
        background-color: #ff3333;
        box-shadow: 0px 6px 15px rgba(255,75,75,0.4);
    }
    div[data-testid="stMetricValue"] {
        font-size: 40px;
        color: #2e7d32;
        font-weight: bold;
    }
    </style>
""", unsafe_allow_html=True)

# 2. Función para cargar el modelo adaptada a tu estructura de carpetas
@st.cache_resource
def cargar_modelo():
    rutas = ['models/best_house_predictor.pkl', './models/best_house_predictor.pkl', '../models/best_house_predictor.pkl']
    for r in rutas:
        try:
            return joblib.load(r)
        except:
            continue
    return None

model = cargar_modelo()

# 3. Encabezado principal
st.title("🏠 Sistema Inteligente de Tasación Inmobiliaria")
st.markdown("---")

if model is None:
    st.error("❌ Error: No se encuentra el archivo 'best_house_predictor.pkl' en la carpeta 'models/'. Asegúrate de haber ejecutado el notebook 03 para generar este archivo.")
else:
    # 4. Estructura de columnas principales
    col_datos, col_resultado = st.columns([1.8, 1.2], gap="large")

    # === COLUMNA IZQUIERDA: ENTRADA DE DATOS ===
    with col_datos:
        st.markdown("### 🛠️ Características del Inmueble")
        
        # Pestañas visuales
        tab_estructura, tab_comodidades = st.tabs(["🏗️ Estructura Base", "✨ Extras y Acabados"])
        
        with tab_estructura:
            area = st.slider("📐 Superficie construida (Pies cuadrados / sqft):", min_value=1500, max_value=12000, value=5200, step=100)
            
            c1, c2 = st.columns(2)
            with c1:
                bedrooms = st.number_input("🛏️ Habitaciones:", min_value=1, max_value=6, value=3, step=1)
                stories = st.slider("🏢 Plantas de la vivienda:", min_value=1, max_value=4, value=1)
            with c2:
                bathrooms = st.number_input("🚿 Cuartos de baño:", min_value=1, max_value=4, value=1, step=1)
                parking = st.selectbox("🚗 Plazas de garaje:", [0, 1, 2, 3], index=1)

        with tab_comodidades:
            st.write("**Servicios incluidos:**")
            cc1, cc2 = st.columns(2)
            with cc1:
                mainroad = st.toggle("🛣️ Acceso desde calle principal", value=True)
                basement = st.toggle("📦 Sótano disponible", value=False)
                airconditioning = st.toggle("❄️ Aire Acondicionado", value=True)
            with cc2:
                guestroom = st.toggle("👥 Habitación de invitados", value=False)
                hotwaterheating = st.toggle("🔥 Calefacción central", value=False)
                prefarea = st.toggle("📍 Ubicación en zona preferente", value=False)
            
            st.markdown("---")
            furnishing = st.radio(
                "🛋️ Estado de amueblado de la propiedad:",
                ["Amueblado", "Semi-amueblado", "Sin amueblar"],
                index=1,
                horizontal=True
            )

    # === COLUMNA DERECHA: RESULTADO DE VALORACIÓN ===
    with col_resultado:
        st.markdown("### 📊 Valoración Comercial")
        
        with st.container(border=True):
            st.write("Haz clic en el botón inferior para procesar los datos a través del algoritmo predictivo.")
            
            # Formateo de variables cualitativas
            furnishing_semi = 1 if furnishing == "Semi-amueblado" else 0
            furnishing_unfurnished = 1 if furnishing == "Sin amueblar" else 0
            
            # Creación del DataFrame con los datos de entrada
            input_data = pd.DataFrame([{
                'area': area,
                'bedrooms': bedrooms,
                'bathrooms': bathrooms,
                'stories': stories,
                'mainroad': int(mainroad),
                'guestroom': int(guestroom),
                'basement': int(basement),
                'hotwaterheating': int(hotwaterheating),
                'airconditioning': int(airconditioning),
                'parking': parking,
                'prefarea': int(prefarea),
                'furnishingstatus_semi-furnished': furnishing_semi,
                'furnishingstatus_unfurnished': furnishing_unfurnished
            }])
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            # BOTÓN DE ACCIÓN
            ejecutar_prediccion = st.button("🚀 CALCULAR TASACIÓN", use_container_width=True)
            
            st.markdown("---")
            
            if ejecutar_prediccion:
                with st.spinner("Analizando tendencias de mercado..."):
                    try:
                        prediccion = model.predict(input_data)[0]
                        
                        st.balloons() # ¡Animación!
                        st.markdown("#### **Precio Estimado de Mercado:**")
                        st.metric(label="Valor Recomendado de Venta", value=f"${prediccion:,.2f}")
                        st.success("🎯 Simulación completada con éxito.")
                    except Exception as e:
                        st.error(f"Error en el formato de datos: {e}")
            else:
                st.info("💡 Esperando parámetros... Modifica las opciones de la izquierda y pulsa 'CALCULAR TASACIÓN'.")