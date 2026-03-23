import streamlit as st

st.title("Questão 10 - Sala de Reunião")

if "reunioes" not in st.session_state:
    st.session_state.reunioes = []

funcionario = st.text_input("Nome do funcionário")
cargo = st.text_input("Cargo")
ramal = st.text_input("Ramal")
assunto = st.text_input("Assunto da reunião")
data = st.date_input("Data da reunião")
horario = st.text_input("Horário")
sala = st.selectbox("Sala", ["Sala 101", "Sala 105", "Sala 201"])

if st.button("Agendar reunião"):
    st.session_state.reunioes.append({
        "funcionario": funcionario,
        "cargo": cargo,
        "ramal": ramal,
        "assunto": assunto,
        "data": str(data),
        "horario": horario,
        "sala": sala
    })
    st.success("Reunião agendada com sucesso!")

if st.session_state.reunioes:
    st.subheader("Reuniões cadastradas")
    for reuniao in st.session_state.reunioes:
        st.write(reuniao)