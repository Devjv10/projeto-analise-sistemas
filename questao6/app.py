import streamlit as st

st.title("Questão 6 - Comanda Eletrônica")

if "itens" not in st.session_state:
    st.session_state.itens = []

numero_comanda = st.number_input("Número da comanda", min_value=1, step=1)
produto = st.text_input("Produto")
valor_unitario = st.number_input("Valor unitário", min_value=0.0, step=0.01)
quantidade = st.number_input("Quantidade", min_value=1, step=1)

if st.button("Adicionar item"):
    subtotal = valor_unitario * quantidade
    st.session_state.itens.append({
        "produto": produto,
        "valor_unitario": valor_unitario,
        "quantidade": quantidade,
        "subtotal": subtotal
    })
    st.success("Item adicionado!")

if st.session_state.itens:
    st.subheader(f"Itens da comanda {int(numero_comanda)}")
    total = 0

    for item in st.session_state.itens:
        st.write(item)
        total += item["subtotal"]

    st.subheader(f"Total da compra: R$ {total:.2f}")

    if st.button("Finalizar compra"):
        st.success(f"Compra da comanda {int(numero_comanda)} finalizada com sucesso!")