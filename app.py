import streamlit as st
from logic import calculate

st.title("🧮 Basic Calculator")
st.write("Course Project: Python & Streamlit")

# Inputs
n1 = st.number_input("Enter first Number:", value=0.0)
n2 = st.number_input("Enter second Number:", value=0.0)
op = st.selectbox("Operation:", ["Addition", "Subtraction", "Multiplication", "Division"])

# Button
if st.button("Calculate"):
    res = calculate(n1, n2, op)
    st.success(f"Result: {res}")