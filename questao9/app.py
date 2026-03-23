import streamlit as st

st.title("Questão 9 - Coleção de CDs (Variação A)")

if "cds" not in st.session_state:
    st.session_state.cds = []

titulo = st.text_input("Título do CD")
ano = st.number_input("Ano de lançamento", min_value=1900, max_value=2100, step=1)
coletanea = st.checkbox("É coletânea?")
duplo = st.checkbox("É duplo?")
musicos = st.text_input("Músicos (separados por vírgula)")
musicas = st.text_area("Músicas com duração (ex: Faixa 1 - 03:20)")

if st.button("Cadastrar CD"):
    lista_musicos = [m.strip() for m in musicos.split(",") if m.strip()]
    lista_musicas = [m.strip() for m in musicas.split("\n") if m.strip()]

    st.session_state.cds.append({
        "titulo": titulo,
        "ano": int(ano),
        "coletanea": coletanea,
        "duplo": duplo,
        "musicos": lista_musicos,
        "musicas": lista_musicas
    })
    st.success("CD cadastrado com sucesso!")

if st.session_state.cds:
    st.subheader("CDs cadastrados")
    for cd in st.session_state.cds:
        st.write(cd)