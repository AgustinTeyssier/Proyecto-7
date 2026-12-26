import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="EDA Vehículos US", layout="wide")
st.title("Análisis Exploratorio de Datos - Vehículos US")


#Carga y limpieza
@st.cache_data
def load_and_clean(path):
    df = pd.read_csv(path)
    df['date_posted'] = pd.to_datetime(df['date_posted'])
    df['is_4wd'] = df['is_4wd'].fillna(0).astype(int)

    # Limpieza, EDA
    df = df[df['price'] > 100]
    df.loc[(df['model_year'] < 1950) | (df['model_year'] > 2020), 'model_year'] = np.nan
    df.loc[df['odometer'] == 0, 'odometer'] = np.nan
    df['odometer_outlier'] = df['odometer'] > 500000

    # Fabricante
    df['manufacturer'] = df['model'].str.split().str[0].str.upper()

    return df

# df = load_and_clean('/home/miguel/Proyecto-7/vehicles_us.csv')
df = load_and_clean('vehicles_us.csv')


st.header('Vista de primeros datos')
st.write(df.head(20))


st.header('Distribuciones')

col1, col2 = st.columns(2)

with col1:
    if st.checkbox('Histograma de precio'):
        fig = px.histogram(df, x='price', nbins=50, title='Distribución de precio')
        st.plotly_chart(fig, use_container_width=True)

    if st.checkbox('Histograma de año del modelo'):
        fig = px.histogram(df, x='model_year', nbins=30, title='Distribución de año')
        st.plotly_chart(fig, use_container_width=True)

with col2:
    if st.checkbox('Histograma de odómetro'):
        fig = px.histogram(df, x='odometer', nbins=50, title='Distribución de odómetro')
        st.plotly_chart(fig, use_container_width=True)

    if st.checkbox('Histograma de días listado'):
        fig = px.histogram(df, x='days_listed', nbins=50, title='Distribución de días listado')
        st.plotly_chart(fig, use_container_width=True)



st.header('Variables categóricas')

cat_cols = ['condition', 'fuel', 'type', 'transmission']
for col in cat_cols:
    if st.checkbox(f'Mostrar conteo de {col}'):
        counts = df[col].value_counts().reset_index()
        counts.columns = [col, 'count']
        fig = px.bar(counts, x=col, y='count', title=f'Conteo de {col}')
        st.plotly_chart(fig, use_container_width=True)



st.header('Relaciones entre variables')

if st.checkbox('Precio mediano por año'):
    med = df.groupby('model_year')['price'].median().reset_index()
    fig = px.line(med, x='model_year', y='price', title='Precio mediano por año')
    st.plotly_chart(fig, use_container_width=True)

if st.checkbox('Precio vs Odómetro'):
    fig = px.scatter(df, x='odometer', y='price', opacity=0.3, title='Precio vs Odómetro')
    st.plotly_chart(fig, use_container_width=True)

if st.checkbox('Precio por condición (boxplot)'):
    fig = px.box(df, x='condition', y='price', title='Precio por condición')
    st.plotly_chart(fig, use_container_width=True)

if st.checkbox('Precio mediano por tipo'):
    med = df.groupby('type')['price'].median().sort_values().reset_index()
    fig = px.bar(med, x='price', y='type', orientation='h', title='Precio mediano por tipo')
    st.plotly_chart(fig, use_container_width=True)



st.header('Correlaciones y outliers')

num_cols = ['price', 'model_year', 'cylinders', 'odometer', 'days_listed']
if st.checkbox('Matriz de correlación'):
    corr = df[num_cols].corr()
    fig = px.imshow(corr, text_auto=True, title='Correlación numérica')
    st.plotly_chart(fig, use_container_width=True)

if st.checkbox('Outliers en precio (IQR)'):
    Q1 = df['price'].quantile(0.25)
    Q3 = df['price'].quantile(0.75)
    IQR = Q3 - Q1
    outliers = df[(df['price'] < Q1 - 1.5*IQR) | (df['price'] > Q3 + 1.5*IQR)]
    st.write(f"Outliers en precio: {len(outliers)}")
    st.write(outliers[['price','model_year','model','odometer']].head(20))



st.header('Comparación de precios entre fabricantes')

manufacturers = sorted(df['manufacturer'].dropna().unique())
col1, col2 = st.columns(2)

with col1:
    manufacturer_1 = st.selectbox('Selecciona el primer fabricante:', manufacturers, index=0)
with col2:
    manufacturer_2 = st.selectbox('Selecciona el segundo fabricante:', manufacturers, index=1 if len(manufacturers) > 1 else 0)

comparison_data = df[df['manufacturer'].isin([manufacturer_1, manufacturer_2])]

fig = go.Figure()
for manufacturer in [manufacturer_1, manufacturer_2]:
    manufacturer_data = comparison_data[comparison_data['manufacturer'] == manufacturer]
    fig.add_trace(go.Histogram(
        x=manufacturer_data['price'],
        name=manufacturer,
        opacity=0.65
    ))

fig.update_layout(
    title='Distribución de precios por fabricante',
    xaxis_title='Precio ($)',
    yaxis_title='Cantidad de vehículos',
    barmode='overlay'
)
st.plotly_chart(fig, use_container_width=True)