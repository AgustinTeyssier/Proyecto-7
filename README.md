# Proyecto-7

# Análisis de vehículos usados

## Descripción del proyecto

Este proyecto consiste en una aplicación web interactiva desarrollada con **Python y Streamlit**, cuyo objetivo es explorar, analizar y visualizar información sobre anuncios de venta de vehículos usados.

La aplicación permite analizar diferentes características de los vehículos, identificar patrones en los datos y comparar información entre distintos fabricantes.

## Funcionalidades

La aplicación cuenta con las siguientes herramientas de análisis:

- **Visualización de datos:** consulta de los registros del conjunto de datos de vehículos usados.
- **Análisis de kilometraje:** histograma para observar la distribución del kilometraje de los vehículos anunciados.
- **Análisis de condiciones:** visualización de la relación entre el año del modelo y la condición de los vehículos.
- **Comparación de precios:** histogramas interactivos que permiten comparar la distribución de precios entre dos fabricantes seleccionados.
- **Análisis de colores:** gráfica que muestra la distribución de colores de los vehículos, con un selector para elegir el fabricante que se desea analizar.

## Tecnologías utilizadas

- Python
- Pandas: manipulación y análisis de datos.
- Plotly: creación de gráficas interactivas.
- Streamlit: desarrollo de la aplicación web.

## Conjunto de datos

El proyecto utiliza el archivo `vehicles_us.csv`, que contiene información de anuncios de vehículos usados, incluyendo:

- Precio.
- Año del modelo.
- Fabricante y modelo.
- Condición del vehículo.
- Kilometraje.
- Tipo de transmisión.
- Tipo de vehículo.
- Color de pintura.
- Fecha de publicación del anuncio.

## Instalación y ejecución

1. Clonar el repositorio:

   ```bash
   git clone https://github.com/AgustinTeyssier/Proyecto-7.git
   ```

2. Entrar al directorio:

   ```bash
   cd Proyecto-7
   ```

3. Crear un entorno virtual:

   ```bash
   python3 -m venv .venv
   ```

4. Activar el entorno virtual:

   ```bash
   source .venv/bin/activate
   ```

5. Instalar las dependencias:

   ```bash
   pip install -r requirements.txt
   ```

6. Ejecutar la aplicación:

   ```bash
   streamlit run app.py
   ```

La aplicación se abrirá en el navegador y permitirá interactuar con las diferentes visualizaciones.

## Estructura del proyecto

```text
Proyecto-7/
│
├── app.py
├── vehicles_us.csv
├── requirements.txt
├── README.md
├── .gitignore
└── notebooks/
```
## Carga a Render
https://proyecto-7-r30x.onrender.com/


## Autor

Agustin Teyssier

Proyecto de análisis y visualización de datos desarrollado con Python y Streamlit.
