import streamlit as st
st.title("Some Basic Commands")
name = st.text_input("Enter your Name")

if st.button("Submit"):
   st.write("Hello", name)