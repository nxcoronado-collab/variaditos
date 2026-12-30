import streamlit as st

st.set_page_config(page_title="Variaditos", page_icon="🍽️")

if "comidas" not in st.session_state:
    st.session_state.comidas = [
        {"plato": "Carne frita", "precio": 12},
        {"plato": "Guiso de pollo", "precio": 10},
        {"plato": "Arroz a la cubana", "precio": 9},
    ]

st.markdown("<h1 style='text-align:center; color:#D35400;'>🍽️ Restaurant Variaditos</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;'>Menú del día, rico y casero</p>", unsafe_allow_html=True)
st.divider()

st.subheader(f"📋 Hoy tenemos {len(st.session_state.comidas)} platos")

for item in st.session_state.comidas:
    col1, col2 = st.columns([3, 1])
    col1.write(f"**{item['plato']}**")
    col2.write(f"S/ {item['precio']:.2f}")

st.divider()
st.subheader("➕ Agregar plato")
nuevo = st.text_input("Nombre del plato:")
precio = st.number_input("Precio en soles:", min_value=0.0, step=0.5)

if st.button("Agregar comida", type="primary"):
    if nuevo:
        st.session_state.comidas.append({"plato": nuevo, "precio": precio})
        st.success("Listo, comida agregada")
        st.rerun()

st.subheader("🗑️ Eliminar plato")
nombres = [item["plato"] for item in st.session_state.comidas]
eliminar = st.selectbox("Elige el plato:", nombres)

if st.button("Eliminar"):
    st.session_state.comidas = [i for i in st.session_state.comidas if i["plato"] != eliminar]
    st.success("Listo, ya está eliminado")
    st.rerun()
