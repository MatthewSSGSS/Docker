import streamlit as st
import pandas as pd
import plotly.express as px
from streamlit_option_menu import option_menu

# Configuración de página optimizada
st.set_page_config(
    page_title="Dashboard Analítico - Datos Financieros", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# Cache optimizado para Render
@st.cache_data(ttl=3600, show_spinner="Cargando datos...")
def cargar_datos():
    url = "https://raw.githubusercontent.com/Kalbam/Datos_DATAVIZ/main/finanzas_empresas.csv"
    try:
        df = pd.read_csv(url)
        
        # Limpieza básica de datos
        numeric_cols = ['Ingresos', 'Beneficios', 'Empleados', 'Latitud', 'Longitud']
        for col in numeric_cols:
            if col in df.columns:
                df[col] = pd.to_numeric(df[col], errors='coerce')
        
        return df
        
    except Exception as e:
        st.error(f"Error cargando datos: {e}")
        return pd.DataFrame()

# Cargar datos
df = cargar_datos()

# Paleta de colores profesional
COLORES = ['#3498db', '#e74c3c', '#2ecc71', '#f39c12', '#9b59b6', 
           '#1abc9c', '#d35400', '#34495e', '#7f8c8d', '#27ae60']

# Tema de Plotly mejorado
TEMA_PLOTLY = {
    'layout': {
        'plot_bgcolor': 'rgba(0,0,0,0)',
        'paper_bgcolor': 'rgba(0,0,0,0)',
        'font': {'color': '#2c3e50', 'size': 12, 'family': "Arial"},
        'title': {'font': {'size': 18, 'color': '#2c3e50', 'family': "Arial"}},
        'xaxis': {
            'gridcolor': '#ecf0f1',
            'linecolor': '#bdc3c7',
            'title': {'font': {'size': 14, 'color': '#2c3e50'}}
        },
        'yaxis': {
            'gridcolor': '#ecf0f1',
            'linecolor': '#bdc3c7', 
            'title': {'font': {'size': 14, 'color': '#2c3e50'}}
        },
        'margin': {'t': 50, 'r': 20, 'b': 50, 'l': 50}
    }
}

# Inicializar variables de filtro
columna_filtro = None
columna_numerica = None
filtro_seleccionado = "Todos"
rango_seleccionado = (0, 1)

# Sidebar mejorado
with st.sidebar:
    st.markdown("""
    <style>
    .sidebar-header {
        font-size: 24px;
        font-weight: bold;
        color: #2c3e50;
        margin-bottom: 20px;
    }
    </style>
    """, unsafe_allow_html=True)
    
    st.markdown('<div class="sidebar-header">Dashboard Finanzas</div>', unsafe_allow_html=True)
    
    selected = option_menu(
        menu_title=None,
        options=["Contexto", "Análisis", "Mapa Interactivo"],
        icons=["house-fill", "graph-up", "geo-alt-fill"],
        menu_icon="cast",
        default_index=0,
        styles={
            "container": {"padding": "5px", "background-color": "#f8f9fa", "border-radius": "8px"},
            "icon": {"color": "#3498db", "font-size": "16px"}, 
            "nav-link": {
                "font-size": "14px", 
                "text-align": "left", 
                "margin": "3px",
                "color": "#2c3e50",
                "border-radius": "5px"
            },
            "nav-link-selected": {
                "background-color": "#3498db",
                "color": "white",
                "font-weight": "normal"
            },
        }
    )
    
    # Filtros globales mejorados
    if not df.empty:
        st.markdown("---")
        st.subheader("Filtros")
        
        # Encontrar columnas categóricas para filtros
        columnas_categoricas = df.select_dtypes(include=['object']).columns
        
        # Filtro por columna categórica
        if len(columnas_categoricas) > 0:
            columna_filtro = columnas_categoricas[0]
            valores = ["Todos"] + sorted(df[columna_filtro].dropna().unique().tolist())
            filtro_seleccionado = st.selectbox(
                f"Filtrar por {columna_filtro}", 
                valores,
                help=f"Selecciona una categoría de {columna_filtro} para filtrar los datos"
            )
        else:
            filtro_seleccionado = "Todos"
            columna_filtro = None

        # Filtro por rango numérico
        columnas_numericas = df.select_dtypes(include=['number']).columns
        if len(columnas_numericas) > 0:
            columna_numerica = columnas_numericas[0]
            min_val = float(df[columna_numerica].min())
            max_val = float(df[columna_numerica].max())
            rango_seleccionado = st.slider(
                f"Rango de {columna_numerica}",
                min_val, max_val, (min_val, max_val),
                help="Ajusta el rango para filtrar los datos"
            )

# Aplicar filtros
if not df.empty:
    df_filtrado = df.copy()
    
    if columna_filtro and filtro_seleccionado != "Todos":
        df_filtrado = df_filtrado[df_filtrado[columna_filtro] == filtro_seleccionado]
    
    if columna_numerica:
        df_filtrado = df_filtrado[
            (df_filtrado[columna_numerica] >= rango_seleccionado[0]) & 
            (df_filtrado[columna_numerica] <= rango_seleccionado[1])
        ]
else:
    df_filtrado = pd.DataFrame()

# Mostrar estadísticas en sidebar después de definir df_filtrado
with st.sidebar:
    if not df.empty:
        st.markdown("---")
        st.subheader("Resumen")
        st.metric("Registros filtrados", len(df_filtrado))
        if columna_numerica and len(df_filtrado) > 0:
            valor_promedio = df_filtrado[columna_numerica].mean()
            st.metric(f"Promedio {columna_numerica}", f"{valor_promedio:,.0f}")

# ---------------------
# PÁGINA DE CONTEXTO
# ---------------------
if selected == "Contexto":
    st.title("Contexto del Dataset")
    
    # Header con estilo
    st.markdown("""
    <style>
    .big-font {
        font-size: 18px;
        color: #2c3e50;
        line-height: 1.6;
    }
    </style>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
        <div class="big-font">
        <h3>Dashboard Analítico - Datos Financieros</h3>
        <p>Este dashboard proporciona análisis interactivo de información financiera 
        y empresarial con visualizaciones dinámicas y filtros en tiempo real.</p>
        
        <h4>Objetivos Principales</h4>
        <ul>
        <li>Visualizar patrones y tendencias en datos financieros</li>
        <li>Identificar relaciones entre variables clave</li>  
        <li>Analizar distribución geográfica de empresas</li>
        <li>Explorar datos de forma interactiva y intuitiva</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.image("https://cdn-icons-png.flaticon.com/512/3135/3135706.png", width=150)
        if not df.empty:
            with st.expander("Información Técnica"):
                st.write(f"Filas: {len(df)}")
                st.write(f"Columnas: {len(df.columns)}")
                st.write(f"Memoria: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
    
    # Métricas rápidas mejoradas
    if not df.empty:
        st.markdown("---")
        st.subheader("Métricas Generales")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Registros", len(df), help="Número total de registros en el dataset")
        with col2:
            cat_cols = df.select_dtypes(include=['object']).columns
            if len(cat_cols) > 0:
                st.metric("Categorías Únicas", df[cat_cols[0]].nunique(), 
                         help="Número de categorías distintas")
            else:
                st.metric("Columnas", len(df.columns))
        with col3:
            num_cols = df.select_dtypes(include=['number']).columns
            if len(num_cols) > 0:
                st.metric("Promedio Principal", f"{df[num_cols[0]].mean():.0f}",
                         help=f"Valor promedio de {num_cols[0]}")
            else:
                st.metric("Filas", len(df))
        with col4:
            st.metric("Completitud", f"{(1 - df.isnull().sum().sum() / (len(df) * len(df.columns))) * 100:.1f}%",
                     help="Porcentaje de datos no nulos")
    
    # Vista previa de datos mejorada
    if not df.empty:
        st.markdown("---")
        st.subheader("Vista Previa de Datos")
        
        tab1, tab2 = st.tabs(["Datos", "Estadísticas"])
        
        with tab1:
            st.dataframe(df.head(10), use_container_width=True, height=350)
        
        with tab2:
            if len(df.select_dtypes(include=['number']).columns) > 0:
                st.dataframe(df.describe(), use_container_width=True)
            else:
                st.info("No hay columnas numéricas para mostrar estadísticas")

# ---------------------
# PÁGINA DE ANÁLISIS
# ---------------------
elif selected == "Análisis":
    st.title("Análisis Descriptivo y Visualización")
    
    if df.empty:
        st.warning("No hay datos disponibles para análisis.")
        st.stop()
    
    # Indicador de datos filtrados
    if len(df_filtrado) != len(df):
        st.info(f"Mostrando {len(df_filtrado)} de {len(df)} registros (filtrados)")
    
    # Gráfico 1: Distribución de columna categórica
    columnas_categoricas = df_filtrado.select_dtypes(include=['object']).columns
    if len(columnas_categoricas) > 0:
        st.subheader("Distribución por Categorías")
        col_cat = columnas_categoricas[0]
        conteo_categorias = df_filtrado[col_cat].value_counts().head(10)
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            fig1 = px.bar(
                x=conteo_categorias.index,
                y=conteo_categorias.values,
                title=f"Distribución de {col_cat}",
                labels={'x': col_cat, 'y': 'Cantidad'},
                color=conteo_categorias.index,
                color_discrete_sequence=COLORES
            )
            fig1.update_layout(**TEMA_PLOTLY['layout'])
            fig1.update_layout(showlegend=False, height=400)
            st.plotly_chart(fig1, use_container_width=True)
        
        with col2:
            st.metric("Categorías mostradas", len(conteo_categorias))
            st.metric("Categoría principal", conteo_categorias.index[0])
            st.metric("Registros principales", conteo_categorias.values[0])
    
    # Gráfico 2: Análisis numérico
    columnas_numericas = df_filtrado.select_dtypes(include=['number']).columns
    if len(columnas_numericas) > 0:
        st.subheader("Análisis Numérico")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Histograma
            col_num = columnas_numericas[0]
            fig2 = px.histogram(
                df_filtrado,
                x=col_num,
                title=f"Distribución de {col_num}",
                nbins=20,
                color_discrete_sequence=[COLORES[0]]
            )
            fig2.update_layout(**TEMA_PLOTLY['layout'])
            fig2.update_layout(height=400)
            st.plotly_chart(fig2, use_container_width=True)
        
        with col2:
            # Box plot
            if len(columnas_numericas) > 0:
                fig_box = px.box(
                    df_filtrado,
                    y=col_num,
                    title=f"Distribución de {col_num}",
                    color_discrete_sequence=[COLORES[1]]
                )
                fig_box.update_layout(**TEMA_PLOTLY['layout'])
                fig_box.update_layout(height=400, showlegend=False)
                st.plotly_chart(fig_box, use_container_width=True)
    
    # Gráfico 3: Relaciones entre variables
    if len(columnas_numericas) >= 2:
        st.subheader("Relaciones entre Variables")
        col1, col2 = columnas_numericas[0], columnas_numericas[1]
        
        # Color por categoría si existe
        color_by = None
        if len(columnas_categoricas) > 0:
            color_by = columnas_categoricas[0]
        
        fig3 = px.scatter(
            df_filtrado,
            x=col1,
            y=col2,
            title=f"Relación entre {col1} y {col2}",
            color=color_by,
            color_discrete_sequence=COLORES,
            hover_data=columnas_categoricas.tolist() if len(columnas_categoricas) > 0 else None,
            size_max=15
        )
        fig3.update_layout(**TEMA_PLOTLY['layout'])
        fig3.update_layout(height=500)
        st.plotly_chart(fig3, use_container_width=True)

# ---------------------
# PÁGINA DE MAPA INTERACTIVO
# ---------------------
elif selected == "Mapa Interactivo":
    st.title("Mapa Interactivo")
    
    # Verificar si hay coordenadas
    tiene_coordenadas = 'Latitud' in df.columns and 'Longitud' in df.columns
    
    if not tiene_coordenadas:
        st.warning("No se encontraron columnas de coordenadas (Latitud, Longitud)")
        st.info(f"Columnas disponibles: {', '.join(df.columns.tolist())}")
        
    else:
        # Filtrar datos con coordenadas válidas
        df_mapa = df_filtrado.dropna(subset=['Latitud', 'Longitud'])
        
        if df_mapa.empty:
            st.warning("No hay datos con coordenadas válidas para mostrar en el mapa.")
        else:
            st.info(f"Mostrando {len(df_mapa)} ubicaciones en el mapa")
            
            # Renombrar columnas para compatibilidad con Streamlit
            df_mapa_fixed = df_mapa.rename(columns={'Latitud': 'lat', 'Longitud': 'lon'})
            
            # Mapa con configuración mejorada
            st.map(df_mapa_fixed[['lat', 'lon']], use_container_width=True)
            
            # Estadísticas del mapa
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Ubicaciones mostradas", len(df_mapa))
            with col2:
                if 'País' in df_mapa.columns:
                    st.metric("Países representados", df_mapa['País'].nunique())
            with col3:
                if len(df_filtrado) > 0:
                    st.metric("Datos con coordenadas", f"{(len(df_mapa) / len(df_filtrado)) * 100:.1f}%")
                else:
                    st.metric("Datos con coordenadas", "0%")
            
            # Tabla de datos expandible - CORREGIDO
            with st.expander("Ver datos detallados del mapa", expanded=False):
                # Columnas básicas a mostrar
                columnas_base = ['Latitud', 'Longitud']
                
                # Agregar otras columnas interesantes (excluyendo duplicados)
                otras_columnas = []
                if not df_mapa.empty:
                    for col in df_mapa.columns:
                        if col not in columnas_base and len(otras_columnas) < 5:  # Máximo 5 columnas adicionales
                            otras_columnas.append(col)
                
                columnas_mostrar = columnas_base + otras_columnas
                st.dataframe(df_mapa[columnas_mostrar].head(15), use_container_width=True)

# Footer mejorado
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: #7f8c8d; font-size: 14px;'>
    Dashboard desarrollado con Streamlit | 
    Datos: <a href='https://github.com/italbam/Datos_DATAVIZ' target='_blank'>Repositorio Datos_DATAVIZ</a> | 
    Dockerizado para Render
    </div>
    """, 
    unsafe_allow_html=True
)