import streamlit as st
st.title("Temp Calculator")

unit = st.radio("Select Temperature Unit:", ["Celsius (°C)", "Fahrenheit (°F)", "Kelvin (K)"])

temp_value = st.number_input(f"Enter Temperature in {unit}:", format="%.2f")

if st.button("Convert"):
    if unit == "Celsius (°C)":
        fahrenheit = (temp_value * 9/5) + 32
        kelvin = temp_value + 273.15
        st.success(f"Temperature in Fahrenheit: {fahrenheit:.2f} °F")
        st.success(f"Temperature in Kelvin: {kelvin:.2f} K")

    elif unit == "Fahrenheit (°F)":
        celsius = (temp_value - 32) * 5/9
        kelvin = celsius + 273.15
        st.success(f"Temperature in Celsius: {celsius:.2f} °C")
        st.success(f"Temperature in Kelvin: {kelvin:.2f} K")

    else:
        celsius = temp_value - 273.15
        fahrenheit = (celsius * 9/5) + 32
        st.success(f"Temperature in Celsius: {celsius:.2f} °C")
        st.success(f"Temperature in Fahrenheit: {fahrenheit:.2f} °F")
