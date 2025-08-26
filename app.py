import streamlit as st

st.set_page_config(page_title="Simple Calculator", page_icon="🧮", layout="centered")

st.title("🧮 Simple Calculator")

# User input
num1 = st.number_input("Enter first number", value=0.0, step=1.0, format="%.4f")
num2 = st.number_input("Enter second number", value=0.0, step=1.0, format="%.4f")

operation = st.selectbox(
    "Select Operation",
    ("Addition (+)", "Subtraction (-)", "Multiplication (×)", "Division (÷)", "Modulus (%)", "Power (^)"),
)

# Perform calculation
result = None
if st.button("Calculate"):
    try:
        if operation == "Addition (+)":
            result = num1 + num2
        elif operation == "Subtraction (-)":
            result = num1 - num2
        elif operation == "Multiplication (×)":
            result = num1 * num2
        elif operation == "Division (÷)":
            if num2 != 0:
                result = num1 / num2
            else:
                st.error("Division by zero is not allowed.")
        elif operation == "Modulus (%)":
            if num2 != 0:
                result = num1 % num2
            else:
                st.error("Modulus by zero is not allowed.")
        elif operation == "Power (^)":
            result = num1 ** num2
    except Exception as e:
        st.error(f"Error: {e}")

# Show result
if result is not None:
    st.success(f"Result: {result}")
