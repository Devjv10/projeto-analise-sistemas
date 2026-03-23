import streamlit as st

st.title("Questão 5 - Gastos Diários")

if "gastos" not in st.session_state:
    st.session_state.gastos = []

tipo = st.text_input("Tipo do gasto")
data = st.date_input("Data do gasto")
valor = st.number_input("Valor do gasto", min_value=0.0, step=0.01)
forma = st.selectbox(
    "Forma de pagamento",
    ["Dinheiro", "Cartão de crédito", "Cartão de débito", "Ticket Alimentação", "Refeição"]
)

if st.button("Adicionar gasto"):
    st.session_state.gastos.append({
        "tipo": tipo,
        "data": str(data),
        "valor": valor,
        "forma": forma
    })
    st.success("Gasto adicionado!")

if st.session_state.gastos:
    st.subheader("Lista de gastos")
    total = 0

    for gasto in st.session_state.gastos:
        st.write(gasto)
        total += gasto["valor"]

    st.subheader(f"Total mensal: R$ {total:.2f}")