
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

# Leer los datos del archivo CSV
car_data = pd.read_csv('/home/miguel/Proyecto-7/vehicles_us.csv')

st.header('Vista de primeros 20 datos')

# Mostrar las primeras filas del DataFrame
st.write(car_data.head(20))

hist_button = st.checkbox('Construir un histograma')
display_button = st.checkbox('Mostrar condición vs año del modelo')

# Histograma del odómetro
if hist_button:
    st.write('Distribución del odómetro')

    fig = go.Figure(
        data=[go.Histogram(x=car_data['odometer'])]
    )

    fig.update_layout(
        title_text='Distribución del Odómetro',
        xaxis_title='Kilometraje',
        yaxis_title='Cantidad de vehículos'
    )

    st.plotly_chart(fig, use_container_width=True)


# Histograma de condición vs año del modelo
if display_button:
    st.write('Condición del vehículo según año del modelo')

    # Eliminar registros sin año o condición
    data_filtered = car_data.dropna(
        subset=['model_year', 'condition']
    )

    fig = go.Figure()

    # Crear un histograma por cada condición
    for condition in data_filtered['condition'].unique():
        data_condition = data_filtered[
            data_filtered['condition'] == condition
        ]

        fig.add_trace(
            go.Histogram(
                x=data_condition['model_year'],
                name=condition
            )
        )

    fig.update_layout(
        title_text='Condición del vehículo vs Año del modelo',
        xaxis_title='Año del modelo',
        yaxis_title='Cantidad de vehículos',
        barmode='group'
    )

    st.plotly_chart(fig, use_container_width=True)


# Comparación de precios entre fabricantes
st.header('Comparación de precios entre fabricantes')

car_data['manufacturer'] = (
    car_data['model']
    .str.split()
    .str[0]
    .str.upper()
)

manufacturers = sorted(car_data['manufacturer'].dropna().unique())

col1, col2 = st.columns(2)

with col1:
    manufacturer_1 = st.selectbox(
        'Selecciona el primer fabricante:',
        manufacturers,
        index=0
    )

with col2:
    manufacturer_2 = st.selectbox(
        'Selecciona el segundo fabricante:',
        manufacturers,
        index=1 if len(manufacturers) > 1 else 0
    )

# Filtrar los datos de los fabricantes seleccionados
comparison_data = car_data[
    car_data['manufacturer'].isin([manufacturer_1, manufacturer_2])
]

# Crear histograma
fig = go.Figure()

for manufacturer in [manufacturer_1, manufacturer_2]:
    manufacturer_data = comparison_data[
        comparison_data['manufacturer'] == manufacturer
    ]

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


