import streamlit as st

st.title("Questão 11 - Herança")

tipo = st.selectbox("Escolha o tipo de cadastro", ["Funcionário", "Cliente"])

nome = st.text_input("Nome")
data_nascimento = st.text_input("Data de nascimento")
endereco = st.text_input("Endereço")
telefone = st.text_input("Telefone")

if tipo == "Funcionário":
    matricula = st.number_input("Matrícula", min_value=1, step=1)
    cargo = st.text_input("Cargo")
    salario = st.number_input("Salário", min_value=0.0, step=0.01)
    data_admissao = st.text_input("Data de admissão")

    if st.button("Cadastrar Funcionário"):
        st.success("Funcionário cadastrado com sucesso!")
        st.write({
            "tipo": tipo,
            "nome": nome,
            "data_nascimento": data_nascimento,
            "endereco": endereco,
            "telefone": telefone,
            "matricula": int(matricula),
            "cargo": cargo,
            "salario": salario,
            "data_admissao": data_admissao
        })

else:
    codigo = st.text_input("Código")
    profissao = st.text_input("Profissão")

    if st.button("Cadastrar Cliente"):
        st.success("Cliente cadastrado com sucesso!")
        st.write({
            "tipo": tipo,
            "nome": nome,
            "data_nascimento": data_nascimento,
            "endereco": endereco,
            "telefone": telefone,
            "codigo": codigo,
            "profissao": profissao
        })