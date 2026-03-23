import streamlit as st
from datetime import datetime, timedelta

st.title("Questão 4 - Horário de Remédios")

nome_paciente = st.text_input("Nome do paciente")
nome_remedio = st.text_input("Nome do remédio")
data_inicio = st.date_input("Data de início")
quantidade_dias = st.number_input("Quantidade de dias", min_value=1, step=1)
vezes_dia = st.number_input("Quantidade de vezes ao dia", min_value=1, step=1)
dosagem = st.text_input("Dosagem")

if st.button("Gerar horários"):
    st.success("Remédio cadastrado com sucesso!")

    intervalo = 24 / vezes_dia
    horarios = []
    hora_base = 6

    for i in range(int(vezes_dia)):
        hora = int(hora_base + i * intervalo)
        horarios.append(f"{hora:02d}:00")

    data_fim = data_inicio + timedelta(days=int(quantidade_dias) - 1)

    st.write("Paciente:", nome_paciente)
    st.write("Remédio:", nome_remedio)
    st.write("Dosagem:", dosagem)
    st.write("Tomar até:", data_fim.strftime("%d/%m/%Y"))

    st.subheader("Horários sugeridos por dia")
    for h in horarios:
        st.write("-", h)