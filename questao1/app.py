import streamlit as st

st.title("Controle de Conta de Luz")

data = st.text_input("Data da leitura")
numero = st.number_input("Número da leitura")
kw = st.number_input("KW gasto")
valor = st.number_input("Valor a pagar")
pagamento = st.text_input("Data do pagamento")

if st.button("Cadastrar"):
    st.success("Conta cadastrada com sucesso!")
    st.write("Resumo:")
    st.write("Data:", data)
    st.write("Leitura:", numero)
    st.write("KW:", kw)
    st.write("Valor:", valor)
    st.write("Pagamento:", pagamento)