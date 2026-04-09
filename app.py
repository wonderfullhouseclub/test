import streamlit as st

st.set_page_config(page_title="Тест", layout="wide")

st.sidebar.header("Боковая панель")
st.sidebar.subheader("Формат клуба")
st.sidebar.selectbox("Выберите", ["A", "B", "C"])
st.sidebar.slider("Количество входов", 0, 100, 50)
st.sidebar.number_input("Средний чек", value=1000)

st.title("Основная область")
st.write("Если текст в боковой панели серый — проблема в браузере.")
