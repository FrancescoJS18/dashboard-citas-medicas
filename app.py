import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Dashboard Citas Médicas", layout="wide")

df = pd.read_csv('citas_medicas.csv')

st.title('Dashboard de Gestión de Citas Médicas')
st.caption('Hospital de Lima Norte — Plataforma Inteligente de Gestión de Citas Médicas')

col1, col2, col3 = st.columns(3)
col1.metric("Total de citas", f"{len(df):,}")
col2.metric("% Atendidas", f"{(df['estado']=='Atendida').mean()*100:.1f}%")
col3.metric("% Cancelada / No asistió", f"{(df['estado']!='Atendida').mean()*100:.1f}%")

st.subheader('Citas por Especialidad')
fig1 = px.bar(
    df['especialidad'].value_counts(),
    labels={'value': 'Cantidad', 'index': 'Especialidad'}
)
st.plotly_chart(fig1, use_container_width=True)

st.subheader('Estado de las Citas')
fig2 = px.pie(
    df,
    names='estado'
)
st.plotly_chart(fig2, use_container_width=True)

df['fecha'] = pd.to_datetime(df['fecha'])
df['mes'] = df['fecha'].dt.month
citas_mes = df.groupby('mes').size().reset_index(name='cantidad')

st.subheader('Citas por Mes')
fig3 = px.line(
    citas_mes,
    x='mes',
    y='cantidad',
    markers=True
)
st.plotly_chart(fig3, use_container_width=True)

st.subheader('Predicción de demanda (próximo mes)')
from sklearn.linear_model import LinearRegression
import numpy as np

x = np.array(citas_mes['mes']).reshape(-1, 1)
y = np.array(citas_mes['cantidad'])
modelo = LinearRegression()
modelo.fit(x, y)
prediccion = modelo.predict([[13]])[0]
st.metric("Citas estimadas próximo mes", f"{prediccion:.0f}")
