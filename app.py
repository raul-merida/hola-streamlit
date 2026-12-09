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
st.bar_chart(datos, sort=False)  # respeta el orden Lun→Vie

# 3. Mapa con mi lugar favorito
st.header("Mi lugar favorito")
st.write("Palacio de Bellas Artes, Ciudad de México")
lugar = pd.DataFrame({"lat": [19.4352], "lon": [-99.1412]})
st.map(lugar, zoom=14)

# 4. Botón de globos
st.header("¿Celebramos?")
if st.button("Lanzar globos 🎈"):
    st.balloons()
