import streamlit as st
import numpy as np
import pandas as pd

st.write(''' # Predicción del costo de una actividad ''')
st.image("fotogastos.jpg", caption="Predicción del costo de una actividad.")

st.header('Ingresa los datos de tu actividad')


Presupuesto = st.number_input('Presupuesto (en pesos)', min_value=0.0, max_value=3000.0, value=100.0, step=10.0)
Tiempo = st.number_input('Tiempo invertido (minutos)', min_value=10, max_value=240, value=60, step=5)
Tipo = st.selectbox('Tipo de actividad',
                    ['Alimentos y Salud', 'Academico', 'Entretenimiento y Ocio', 'Ejercicio y Deporte', 'Transporte'])
Momento = st.selectbox('Momento del día', ['Manana', 'Tarde', 'Noche'])
Personas = st.number_input('Número de personas', min_value=1, max_value=25, value=1, step=1)


tipo_map = {
    'Alimentos y Salud': 0,
    'Academico': 1,
    'Entretenimiento y Ocio': 2,
    'Ejercicio y Deporte': 3,
    'Transporte': 4
}
momento_map = {
    'Manana': 0,
    'Tarde': 1,
    'Noche': 2
}


b0 = 23.32584706955265
b1 = np.array([0.90748966, -0.8164116, 64.1600904, -14.9967859, 11.3196431])

x_vec = np.array([
    Numero,
    Presupuesto,
    Tiempo,
    tipo_map[Tipo],
    momento_map[Momento],
    Personas
])


costo_predicho = b0 + np.dot(b1, x_vec)

st.subheader('Resultado')
st.write(f"💰 **Costo estimado: ${costo_predicho:.2f}**")
