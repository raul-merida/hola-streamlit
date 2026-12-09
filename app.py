import pandas as pd
import streamlit as st

st.set_page_config(page_title="Hola mundo de Raul S", page_icon="👋")
st.title("Hola mundo de Raul S")

# 1. Saludo
nombre = st.text_input("¿Cómo te llamas?")
if nombre:
    st.success(f"¡Hola, {nombre}! Gracias por visitar mi app.")

# 2. Gráfica de barras controlada por un deslizador
st.header("Gráfica de barras")
factor = st.slider("Mueve el deslizador para cambiar las barras", 1, 10, 5)
datos = pd.DataFrame(
    {"Ventas": [3 * factor, 5 * factor, 2 * factor, 4 * factor, 6 * factor]},
    index=["Lun", "Mar", "Mié", "Jue", "Vie"],
)
st.bar_chart(
    datos,
    sort=False,  # respeta el orden Lun→Vie
    alt=f"Ventas de lunes a viernes; el viernes es el día más alto con {6 * factor}",
)

# 3. Mapa con mi lugar favorito
st.header("Mi lugar favorito")
st.write("Palacio de Bellas Artes, Ciudad de México")
lugar = pd.DataFrame({"lat": [19.4352], "lon": [-99.1412]})
st.map(lugar, zoom=14, alt="Ubicación del Palacio de Bellas Artes en el centro de Ciudad de México")

# Datos curiosos de Yucatán
st.header("Datos curiosos de Yucatán")
st.markdown(
    """
1. **Chichén Itzá**, en Yucatán, fue elegida en 2007 una de las
   Nuevas Siete Maravillas del Mundo.
2. **No hay ríos en la superficie**: el agua corre bajo tierra y aflora
   en miles de **cenotes**, pozos naturales de agua dulce.
3. **El cráter de Chicxulub**, en la costa norte, lo dejó el asteroide que hace
   unos 66 millones de años provocó la extinción de los dinosaurios.
"""
)

# 4. Botón de globos
st.header("¿Celebramos?")
if st.button("Lanzar globos 🎈"):
    st.balloons()
