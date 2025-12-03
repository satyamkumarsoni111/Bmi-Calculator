import streamlit as st



height = st.number_input("Enter your height (in meters)")
weight = st.number_input("Enter your weight (in kilograms)")

if st.button("Calculate BMI"):
    bmi = weight / (height ** 2)
    st.write(bmi)