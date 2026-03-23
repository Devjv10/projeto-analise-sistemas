import streamlit as st

st.title("Questão 8 - Coleção de CDs")

if "cds" not in st.session_state:
    st.session_state.cds = []

artista = st.text_input("Nome do cantor(a) ou conjunto")
titulo = st.text_input("Título do CD")
ano = st.number_input("Ano de lançamento", min_value=1900, max_value=2100, step=1)

if st.button("Cadastrar CD"):
    st.session_state.cds.append({
        "artista": artista,
        "titulo": titulo,
        "ano": int(ano)
    })
    st.success("CD cadastrado com sucesso!")

if st.session_state.cds:
    st.subheader("CDs cadastrados")
    for cd in st.session_state.cds:
        st.write(cd)