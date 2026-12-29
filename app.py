"""Tablero pequeño para practicar cómo empaquetar una app de datos con Docker."""
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Tablero en Docker", layout="wide")


@st.cache_data
def cargar():
    return pd.read_csv("datos.csv", encoding="utf-8")


df = cargar()
st.title("Indicador por departamento")
st.caption("Datos de práctica: 200 registros simulados. No representan empresas reales.")

with st.sidebar:
    st.header("Filtros")
    categorias = st.multiselect("Categoría", sorted(df["Categoría"].unique()), default=sorted(df["Categoría"].unique()))
    minimo, maximo = st.slider("Valor", 0.0, 1.0, (0.0, 1.0), 0.05)

d = df[df["Categoría"].isin(categorias) & df["Valor"].between(minimo, maximo)]
if d.empty:
    st.info("Ningún registro cumple los filtros. Amplía el rango o agrega una categoría.")
    st.stop()

a, b, c = st.columns(3)
a.metric("Registros", len(d))
b.metric("Departamentos", d["Departamento"].nunique())
c.metric("Valor promedio", f"{d['Valor'].mean():.2f}".replace(".", ","))

por_depto = (d.groupby("Departamento")
             .agg(Registros=("ID", "size"), Promedio=("Valor", "mean"), lat=("Latitud", "first"), lon=("Longitud", "first"))
             .reset_index().sort_values("Promedio"))
izq, der = st.columns(2)
with izq:
    st.subheader("Promedio por departamento")
    fig = px.bar(por_depto, x="Promedio", y="Departamento", orientation="h", color_discrete_sequence=["#2b6c8f"],
                 hover_data=["Registros"], text_auto=".2f", height=430)
    fig.update_layout(margin=dict(l=0, r=0, t=0, b=0), yaxis_title=None)
    st.plotly_chart(fig)
with der:
    st.subheader("Mapa")
    mapa = px.scatter_map(por_depto, lat="lat", lon="lon", size="Registros", color="Promedio", hover_name="Departamento",
                          color_continuous_scale="Blues", zoom=4.3, map_style="carto-positron", height=430)
    mapa.update_layout(margin=dict(l=0, r=0, t=0, b=0))
    st.plotly_chart(mapa)

with st.expander("Ver los datos"):
    st.dataframe(d, hide_index=True)
