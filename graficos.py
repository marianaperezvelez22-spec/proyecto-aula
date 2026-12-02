import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="Gestión y Monitoreo de Tratamiento de Aguas",
    page_icon="💧",
    layout="wide",
)

CSV_URL = (
    "https://raw.githubusercontent.com/marianaperezvelez22-spec/proyecto-aula/refs/heads/main/Tratamiento_de_Aguas_20261127.csv"
)

PALETA_AGUA = ["#005A9C", "#60C1E5", "#1B365D", "#2A9D8F", "#48CAE4", "#0077B6"]


@st.cache_data
def cargar_datos(url: str) -> pd.DataFrame:
  df = pd.read_csv(url)
  df.columns = [str(col).strip() for col in df.columns]

  for col in df.columns:
    if df[col].dtype == "object":
      limpio = (
          df[col]
          .astype(str)
          .str.replace(",", ".", regex=False)
          .str.replace("%", "", regex=False)
          .str.strip()
      )
      convertido = pd.to_numeric(limpio, errors="coerce")
      if convertido.notna().sum() > len(df) * 0.5:
        df[col] = convertido

  return df


def estilizar_barras(fig, titulo: str, eje_y: str, alto: int = 600):
  fig.update_layout(
      title={"text": titulo, "font": {"size": 21, "color": "#1B365D"}},
      height=alto,
      paper_bgcolor="#FFFFFF",
      plot_bgcolor="#FFFFFF",
      font={"size": 14, "color": "#1B365D"},
      margin={"l": 70, "r": 50, "t": 80, "b": 80},
      showlegend=False,
  )
  fig.update_traces(
      texttemplate="%{y:,.2f}",
      textposition="outside",
      cliponaxis=False,
      marker_line_width=0,
  )
  fig.update_xaxes(
      title_font={"size": 15, "color": "#1B365D"},
      tickfont={"size": 13},
      showgrid=False,
  )
  fig.update_yaxes(
      title=eje_y,
      title_font={"size": 15, "color": "#1B365D"},
      tickfont={"size": 13},
      showgrid=True,
      gridcolor="#E6EEF2",
  )
  return fig


def estilizar_circular(fig, titulo: str, alto: int = 600):
  fig.update_layout(
      title={"text": titulo, "font": {"size": 21, "color": "#1B365D"}},
      height=alto,
      paper_bgcolor="#FFFFFF",
      font={"size": 14, "color": "#1B365D"},
      margin={"l": 40, "r": 40, "t": 80, "b": 40},
      legend={"font": {"size": 14}},
  )
  fig.update_traces(
      textposition="inside",
      textinfo="percent+label+value",
      textfont={"size": 13},
      pull=[0.02] * 20,
  )
  return fig


def render_encabezado_y_pilares():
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


def render_seccion_barras(df_filtrado, columnas_numericas, columnas_categoricas):
  st.markdown(
      """
        <h2 class="encabezado-seccion">• 📊 Indicadores Operativos y Calidad del Agua</h2>
        <p class="subencabezado-grafico">• 📈 Comparación en Gráfico de Barras</p>
        """,
      unsafe_allow_html=True,
  )

  if not columnas_numericas:
    st.info(
        "El archivo CSV no contiene columnas numéricas para graficar en barras."
    )
    return

  c_ctrl1, c_ctrl2, c_ctrl3 = st.columns(3)
  with c_ctrl1:
    var_bar = st.selectbox(
        "Indicador numérico:", options=columnas_numericas, key="var_bar"
    )
  with c_ctrl2:
    operacion_bar = st.selectbox(
        "Cálculo:",
        options=["Promedio", "Suma", "Máximo", "Mínimo"],
        key="operacion_bar",
    )
  with c_ctrl3:
    cat_bar = st.selectbox(
        "Agrupar por categoría:",
        options=columnas_categoricas if columnas_categoricas else ["Registro"],
        key="cat_bar",
    )

  if columnas_categoricas:
    agrupado = df_filtrado.groupby(cat_bar, dropna=False)[var_bar]
    if operacion_bar == "Promedio":
      df_bar = agrupado.mean().reset_index()
    elif operacion_bar == "Suma":
      df_bar = agrupado.sum().reset_index()
    elif operacion_bar == "Máximo":
      df_bar = agrupado.max().reset_index()
    else:
      df_bar = agrupado.min().reset_index()

    df_bar[cat_bar] = df_bar[cat_bar].fillna("Sin dato").astype(str)
    df_bar = df_bar.sort_values(by=var_bar, ascending=False)

    fig_bar = px.bar(
        df_bar,
        x=cat_bar,
        y=var_bar,
        color=cat_bar,
        color_discrete_sequence=PALETA_AGUA,
    )
    titulo_bar = f"{operacion_bar} de {var_bar} por {cat_bar}"
  else:
    df_bar = df_filtrado[[var_bar]].dropna().head(20).reset_index()
    df_bar["Registro"] = "Fila " + df_bar["index"].astype(str)
    fig_bar = px.bar(
        df_bar,
        x="Registro",
        y=var_bar,
        color="Registro",
        color_discrete_sequence=PALETA_AGUA,
    )
    titulo_bar = f"{operacion_bar} de {var_bar} (primeros 20 registros)"

  fig_bar = estilizar_barras(
      fig_bar,
      titulo=titulo_bar,
      eje_y=f"{operacion_bar} de {var_bar}",
      alto=600,
  )
  st.plotly_chart(fig_bar, use_container_width=True)


def render_seccion_circular(
    df_filtrado, columnas_numericas, columnas_categoricas
):
  st.markdown(
      """
        <h2 class="encabezado-seccion">• 🥧 Distribución Porcentual y Composición</h2>
        <p class="subencabezado-grafico">• 🔵 Gráfico Circular de Participación</p>
        """,
      unsafe_allow_html=True,
  )

  if not columnas_categoricas:
    st.info(
        "El archivo CSV no contiene columnas categóricas para el gráfico"
        " circular."
    )
    return

  p_ctrl1, p_ctrl2 = st.columns(2)
  with p_ctrl1:
    cat_pie = st.selectbox(
        "Variable categórica:",
        options=columnas_categoricas,
        key="cat_pie",
    )
  with p_ctrl2:
    opciones_pie = ["Conteo de registros"] + [
        f"Suma de {c}" for c in columnas_numericas
    ]
    medida_pie = st.selectbox(
        "Magnitud del gráfico circular:",
        options=opciones_pie,
        key="medida_pie",
    )

  serie_cat = df_filtrado[cat_pie].fillna("Sin dato").astype(str)
  if medida_pie == "Conteo de registros":
    df_pie = serie_cat.value_counts().reset_index()
    df_pie.columns = [cat_pie, "Valor"]
    titulo_pie = f"Participación de {cat_pie} (Conteo de registros)"
  else:
    col_num_pie = medida_pie.replace("Suma de ", "", 1)
    df_pie = (
        df_filtrado.assign(_cat=serie_cat)
        .groupby("_cat", as_index=False)[col_num_pie]
        .sum()
        .rename(columns={"_cat": cat_pie, col_num_pie: "Valor"})
    )
    titulo_pie = f"Participación de {cat_pie} según {medida_pie}"

  df_pie = df_pie[df_pie["Valor"] > 0]

  if not df_pie.empty:
    fig_pie = px.pie(
        df_pie,
        names=cat_pie,
        values="Valor",
        hole=0.32,
        color_discrete_sequence=PALETA_AGUA,
    )
    fig_pie = estilizar_circular(fig_pie, titulo=titulo_pie, alto=600)
    st.plotly_chart(fig_pie, use_container_width=True)
  else:
    st.info(
        "No hay valores positivos para mostrar en el gráfico circular con la"
        " selección actual."
    )


def render_seccion_datos(df_filtrado):
  st.markdown(
      """
        <h2 class="encabezado-seccion">• 📋 Datos del Monitoreo</h2>
        <p class="subencabezado-grafico">• 📄 Registros Filtrados y Descarga</p>
        """,
      unsafe_allow_html=True,
  )

  m1, m2, m3 = st.columns(3)
  m1.metric("Registros filtrados", len(df_filtrado))
  m2.metric("Columnas disponibles", len(df_filtrado.columns))
  m3.metric(
      "Celdas con datos completos",
      int(df_filtrado.notna().sum().sum()),
  )

  st.dataframe(df_filtrado, use_container_width=True, height=450)

  csv_descarga = df_filtrado.to_csv(index=False).encode("utf-8")
  st.download_button(
      label="⬇️ Descargar datos filtrados (CSV)",
      data=csv_descarga,
      file_name="Tratamiento_de_Aguas_filtrado.csv",
      mime="text/csv",
  )


# ==========================================
# ESTILOS GLOBALES
# ==========================================
st.markdown(
    """
    <style>
        .stApp {
            background-color: #FFF5F5;
        }
        [data-testid="stSidebar"] {
            background-color: #EEF7FA;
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
            margin-top: 2.2rem;
            margin-bottom: 0.75rem;
        }
        .subencabezado-grafico {
            color: #005A9C;
            font-size: 1.2rem;
            font-weight: 600;
            margin-top: 1.2rem;
            margin-bottom: 0.4rem;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# ==========================================
# CARGA DE DATOS
# ==========================================
try:
  df = cargar_datos(CSV_URL)
except Exception as e:
  st.error(f"Error al cargar el CSV desde GitHub: {e}")
  st.stop()

if df.empty:
  st.warning("El archivo CSV está vacío.")
  st.stop()

columnas_numericas = df.select_dtypes(include="number").columns.tolist()
columnas_categoricas = [
    c
    for c in df.select_dtypes(include=["object", "category", "bool"]).columns
    if 1 <= df[c].nunique(dropna=True) <= 60
]

# ==========================================
# MENÚ LATERAL IZQUIERDO (NAVEGACIÓN + FILTROS)
# ==========================================
st.sidebar.markdown("## • 🧭 Menú de Navegación")
seccion_activa = st.sidebar.radio(
    "Ir a sección:",
    options=[
        "• 🏠 Todo el Tablero",
        "• 📊 Indicadores y Barras",
        "• 🥧 Distribución Circular",
        "• 📋 Datos y Descarga",
    ],
    key="menu_navegacion",
)

st.sidebar.markdown("---")
st.sidebar.markdown("## • 🎛️ Filtros de Monitoreo")
st.sidebar.caption(f"Total de registros cargados: {len(df)}")

df_filtrado = df.copy()
if columnas_categoricas:
  col_filtro = st.sidebar.selectbox(
      "Variable de filtro principal:",
      options=columnas_categoricas,
  )
  valores_disponibles = sorted(
      df[col_filtro].dropna().astype(str).unique().tolist()
  )
  valores_seleccionados = st.sidebar.multiselect(
      f"Valores de {col_filtro}:",
      options=valores_disponibles,
      default=valores_disponibles,
  )
  if valores_seleccionados:
    df_filtrado = df_filtrado[
        df_filtrado[col_filtro].astype(str).isin(valores_seleccionados)
    ]
  else:
    df_filtrado = df_filtrado.iloc[0:0]
else:
  st.sidebar.info("No hay columnas categóricas para filtrar.")

# ==========================================
# RENDERIZADO SEGÚN EL MENÚ IZQUIERDO
# ==========================================
render_encabezado_y_pilares()

if df_filtrado.empty:
  st.warning(
      "No hay registros que coincidan con los filtros seleccionados en la"
      " barra lateral."
  )
  st.stop()

if seccion_activa == "• 🏠 Todo el Tablero":
  render_seccion_barras(
      df_filtrado, columnas_numericas, columnas_categoricas
  )
  render_seccion_circular(
      df_filtrado, columnas_numericas, columnas_categoricas
  )
  render_seccion_datos(df_filtrado)
elif seccion_activa == "• 📊 Indicadores y Barras":
  render_seccion_barras(
      df_filtrado, columnas_numericas, columnas_categoricas
  )
elif seccion_activa == "• 🥧 Distribución Circular":
  render_seccion_circular(
      df_filtrado, columnas_numericas, columnas_categoricas
  )
elif seccion_activa == "• 📋 Datos y Descarga":
  render_seccion_datos(df_filtrado)