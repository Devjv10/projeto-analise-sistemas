import streamlit as st

st.title("Questão 2 - TextoSaída")

texto = st.text_input("Digite o texto")

tamanho = st.slider("Tamanho da letra", 12, 48, 20)

cor_fonte = st.selectbox(
    "Cor da fonte",
    ["preto", "branco", "azul", "amarelo", "cinza"]
)

cor_fundo = st.selectbox(
    "Cor do fundo",
    ["branco", "preto", "azul", "amarelo", "cinza"]
)

tipo = st.selectbox(
    "Tipo de componente",
    ["label", "edit", "memo"]
)

mapa_cores = {
    "preto": "black",
    "branco": "white",
    "azul": "blue",
    "amarelo": "yellow",
    "cinza": "gray"
}

if st.button("Exibir texto"):
    estilo = f"""
        <div style="
            color: {mapa_cores[cor_fonte]};
            background-color: {mapa_cores[cor_fundo]};
            font-size: {tamanho}px;
            padding: 10px;
            border-radius: 8px;
            margin-top: 10px;
        ">
            {texto}
        </div>
    """

    st.write(f"Componente escolhido: {tipo}")
    st.markdown(estilo, unsafe_allow_html=True)