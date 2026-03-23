import streamlit as st

st.title("Questão 7 - Lista de Compras")

if "produtos" not in st.session_state:
    st.session_state.produtos = []

nome = st.text_input("Nome do produto")
unidade = st.text_input("Unidade de compra")
qtd_mes = st.number_input("Quantidade prevista para o mês", min_value=0.0, step=0.5)
qtd_compra = st.number_input("Quantidade efetiva da compra", min_value=0.0, step=0.5)
preco = st.number_input("Preço estimado", min_value=0.0, step=0.01)

if st.button("Adicionar produto"):
    subtotal = qtd_compra * preco
    st.session_state.produtos.append({
        "nome": nome,
        "unidade": unidade,
        "qtd_mes": qtd_mes,
        "qtd_compra": qtd_compra,
        "preco": preco,
        "subtotal": subtotal
    })
    st.success("Produto adicionado!")

if st.session_state.produtos:
    st.subheader("Lista de compras")
    total = 0

    for produto in st.session_state.produtos:
        st.write(produto)
        total += produto["subtotal"]

    st.subheader(f"Total estimado: R$ {total:.2f}")