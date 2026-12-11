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

# Consumo de carne de cerdo y plantas de alimento balanceado
st.header("Consumo de cerdo en el sureste")
consumo = st.slider(
    "Consumo de carne de cerdo (kg por habitante al año)",
    min_value=0,
    max_value=50,
    value=20,
    step=5,
)

# Población: Censo de Población y Vivienda 2020, INEGI. Punto en la capital.
estados = pd.DataFrame(
    {
        "Estado": ["Yucatán", "Campeche", "Quintana Roo", "Tabasco"],
        "lat": [20.967, 19.845, 18.500, 17.989],
        "lon": [-89.624, -90.523, -88.300, -92.929],
        "Habitantes": [2_320_898, 928_363, 1_857_985, 2_402_598],
    }
)
estados["Toneladas al año"] = estados["Habitantes"] * consumo / 1000
# Radio del círculo en metros, proporcional a la raíz de la demanda (área ∝ demanda)
estados["size"] = estados["Toneladas al año"] ** 0.5 * 200
estados["color"] = "#E0457B99"

# Plantas productoras de alimento balanceado (ubicación aproximada, por municipio)
plantas = pd.DataFrame(
    {
        "Planta": [
            "Kekén – planta de alimento balanceado",
            "Kekén – planta San Antonio",
            "Alimentos Balanceados Lorgam",
            "Planta FOGYSA (Forrajes y Granos Agropecuarios de Yucatán)",
            "Alimentos Básicos y Balanceados de Cárdenas",
        ],
        "Estado": ["Yucatán", "Yucatán", "Yucatán", "Yucatán", "Tabasco"],
        "Municipio": ["Umán", "Hunucmá", "Mérida", "Muna", "Huimanguillo"],
        "lat": [20.883, 21.000, 20.930, 20.486, 17.830],
        "lon": [-89.750, -89.780, -89.660, -89.712, -93.390],
    }
)
plantas["size"] = 4000
plantas["color"] = "#1F4E9CFF"

capas = pd.concat(
    [estados[["lat", "lon", "size", "color"]], plantas[["lat", "lon", "size", "color"]]]
)
st.map(
    capas,
    size="size",
    color="color",
    zoom=6,
    alt=(
        (
            f"Con {consumo} kg por habitante, Tabasco y Yucatán son los estados con más demanda "
            "de carne de cerdo; "
            if consumo
            else "Con 0 kg por habitante no hay demanda; "
        )
        + "las plantas de alimento balanceado se concentran alrededor de Mérida"
    ),
)
st.caption(
    "Círculos rosas: demanda estimada de carne de cerdo por estado (más grande = más toneladas). "
    "Puntos azules: plantas de alimento balanceado."
)

st.subheader("Demanda estimada")
st.table(
    estados[["Estado", "Habitantes", "Toneladas al año"]].style.format(
        {"Habitantes": "{:,.0f}", "Toneladas al año": "{:,.0f}"}
    ),
    hide_index=True,
    alt=f"Toneladas de carne de cerdo al año por estado con un consumo de {consumo} kg por habitante",
)

st.subheader("Plantas de alimento balanceado")
st.table(
    plantas[["Planta", "Estado", "Municipio"]],
    hide_index=True,
    alt="Cuatro plantas en Yucatán y una en Tabasco",
)
st.info(
    "En Campeche y Quintana Roo no encontré plantas productoras confirmadas; "
    "solo distribuidores y sucursales (por ejemplo, Lorgam tiene una sucursal en Campeche). "
    "Las ubicaciones son aproximadas, a nivel municipio."
)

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
