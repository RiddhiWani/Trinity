import streamlit as st
import google.generativeai as genai

st.title("Welcome to my Straemlit App")

user_input = st.text_input("ASK ME ANYTHING")

genai.configure(api_key="AIzaSyB0Onp09FV4Wr4PyFYoX2nBPXLpq6kb2So")

model = genai.GenerativeModel("models/gemini-2.5-flash")

if user_input:
    response = model.generate_content(user_input)
    st.write("Response" ,response.text)

