import streamlit as st

if "comidas" not in st.session_state:
    st.session_state.comidas = ["carne frita", "guiso de pollo", "arroz a la cubana"]

st.title("Restaurant Variaditos")
st.write(f"Hoy tenemos {len(st.session_state.comidas)} platos")

st.subheader("Menú de hoy")
for plato in st.session_state.comidas:
    st.write("- " + plato)

nuevo = st.text_input("Ingrese el siguiente plato:")
if st.button("Agregar comida"):
    if nuevo:
        st.session_state.comidas.append(nuevo)
        st.success("Listo, comida agregada")

eliminar = st.text_input("¿Qué comida desea eliminar?")
if st.button("Eliminar"):
    if eliminar in st.session_state.comidas:
        st.session_state.comidas.remove(eliminar)
        st.success("Listo, ya está eliminado")
    else:
        st.error("El plato no se encuentra en la lista")
