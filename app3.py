import streamlit as st

st.title("Make a Simple Calculator App")

num1 = st.number_input("Enter First Number")
num2 = st.number_input("Enter Second Number")

operation = st.selectbox("Choose Operation",["Addition", "Subtraction", "Multiplication", "Division"])

if st.button("Calculate"):
    if operation == "Addition":
        result = num1 + num2
    elif operation == "Subtraction":
        result = num1 - num2
    elif operation == "Multiplication":
        result = num1 * num2
    elif operation == "Division":
        if num2 != 0:
            result = num1 / num2
        else:
            result = "Error: Division by zero"

    st.write("Result:", result)
