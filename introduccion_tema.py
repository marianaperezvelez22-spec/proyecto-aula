import streamlit as st

st.set_page_config(
    page_title="Gestión y Monitoreo de Tratamiento de Aguas",
    page_icon="💧",
    layout="wide",
)

# ==========================================
# ESTILOS GLOBALES (FONDO Y TARJETAS)
# ==========================================
st.markdown(
    """
    <style>
        .stApp {
            background-color: #FFF5F5;
        }
        .encabezado-principal {
            margin-bottom: 1.5rem;
        }
        .titulo-app {
            color: #1B365D;
            font-weight: 700;
            margin-bottom: 0.2rem;
            line-height: 1.2;
        }
        .subtitulo-app {
            color: #005A9C;
            font-size: 1.25rem;
            font-weight: 500;
            margin-top: 0;
            margin-bottom: 0.5rem;
        }
        .subencabezado-app {
            color: #60C1E5;
            font-size: 1.05rem;
            font-weight: 500;
            margin-top: 0;
        }
        .divisor-azul {
            border: none;
            border-top: 2px solid #005A9C;
            margin-top: 0.8rem;
            opacity: 0.3;
        }
        .tarjeta-agua {
            background-color: #A0E0EF;
            border-radius: 12px;
            padding: 1.25rem 1.5rem;
            border-left: 5px solid #005A9C;
            height: 100%;
            box-sizing: border-box;
        }
        .tarjeta-titulo {
            color: #1B365D;
            font-weight: 700;
            margin-top: 0;
            margin-bottom: 0.5rem;
        }
        .tarjeta-texto {
            color: #0F2942;
            font-size: 1rem;
            line-height: 1.5;
            margin-bottom: 0;
        }
        .encabezado-seccion {
            color: #1B365D;
            font-weight: 700;
            margin-top: 2rem;
            margin-bottom: 0.75rem;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# ==========================================
# ENCABEZADO PRINCIPAL
# ==========================================
st.markdown(
    """
    <div class="encabezado-principal">
        <h1 class="titulo-app">💧 GESTION Y MONITOREO DE TRATAMIENTO DE AGUAS</h1>
        <p class="subtitulo-app">• sistema de Análisis y Control del Tratamiento de Aguas</p>
        <p class="subencabezado-app">• 🌿 Seguimiento ambiental, ⚙️ operación de sistemas y 🧪 evaluación de la calidad del recurso hídrico</p>
        <hr class="divisor-azul">
    </div>
    """,
    unsafe_allow_html=True,
)

# ==========================================
# PILARES ESTRATÉGICOS (DOS COLUMNAS)
# ==========================================
col1, col2 = st.columns(2, gap="medium")

with col1:
  st.markdown(
      """
        <div class="tarjeta-agua">
            <h3 class="tarjeta-titulo">• 🌿 Sostenibilidad</h3>
            <p class="tarjeta-texto">
                Promover el uso responsable del recurso hídrico y la eficiencia de los sistemas de tratamiento para reducir el impacto ambiental en fuentes receptoras y comunidades
            </p>
        </div>
        """,
      unsafe_allow_html=True,
  )

with col2:
  st.markdown(
      """
        <div class="tarjeta-agua">
            <h3 class="tarjeta-titulo">• ⚙️ Eficiencia</h3>
            <p class="tarjeta-texto">
                Evaluar el desempeño operativo y la capacidad de remoción de contaminantes en los procesos de tratamiento para asegurar resultados confiables y normativos.
            </p>
        </div>
        """,
      unsafe_allow_html=True,
  )

# ==========================================
# SECCIÓN DE INDICADORES
# ==========================================
st.markdown(
    """
    <h2 class="encabezado-seccion">• 📊 Indicadores Operativos y Calidad del Agua</h2>
    """,
    unsafe_allow_html=True,
)
