import streamlit as st

st.title("Questão 3 - Boneco em Movimento")

if "x" not in st.session_state:
    st.session_state.x = 0

if "y" not in st.session_state:
    st.session_state.y = 0

if "direcao" not in st.session_state:
    st.session_state.direcao = "Parado"

nome = st.text_input("Nome do boneco")

col1, col2, col3, col4 = st.columns(4)

with col1:
    if st.button("Cima"):
        st.session_state.y += 1
        st.session_state.direcao = "Cima"

with col2:
    if st.button("Baixo"):
        st.session_state.y -= 1
        st.session_state.direcao = "Baixo"

with col3:
    if st.button("Direita"):
        st.session_state.x += 1
        st.session_state.direcao = "Direita"

with col4:
    if st.button("Esquerda"):
        st.session_state.x -= 1
        st.session_state.direcao = "Esquerda"

st.subheader("Estado atual do boneco")
st.write("Nome:", nome)
st.write("Posição X:", st.session_state.x)
st.write("Posição Y:", st.session_state.y)
st.write("Direção atual:", st.session_state.direcao)