import streamlit as st
st.title("Some basic commands like slider button etc")
age = st.slider("Enter Your Age", 1, 100)
city = st.selectbox("Choose your City" ,["Delhi","Mumbai","Pune","Banglore"])

if st.button("Show Details"):
    st.write("Age" ,age)
    st.write("City" ,city)