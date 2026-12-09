import streamlit as st
import plotly.express as px
import pandas as pd

#aqui pedimos que el titulo sea "mis ventas"
st.title("Mis ventas")

#aqui pedimos leer el documento data.csv
data = pd.read_csv("data.csv")

#aqui colocamos los controles o filtros
vendedor = st.selectbox("Vendedor", data["vendedor"].unique())
variable = st.selectbox("Variable del gráfico", ["ventas", "unidades"])
seleccion = data[data["vendedor"] == vendedor]

#aqui estoy colocando metricas
st.metric("Ventas del periodo (S/)", seleccion["ventas"].sum())
st.metric("Unidades vendidas", seleccion["unidades"].sum())

fig = px.line(
    seleccion, x="mes", y=variable, markers=True,
    title=f"{variable.capitalize()} por mes — {vendedor}",
    labels={"mes": "Mes", "ventas": "Ventas (S/)", "unidades": "Unidades vendidas"}
)
st.plotly_chart(fig)
st.dataframe(seleccion)