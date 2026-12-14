import streamlit as st

st.set_page_config(page_title="Basic Calculator", page_icon="🧮", layout="centered")

st.title("🧮 Basic Calculator")
st.write("Enter two numbers, pick an operation, and hit **Calculate**.")

# Inputs
col1, col2 = st.columns(2)
with col1:
    num1 = st.number_input("First number", value=0.0, format="%g")
with col2:
    num2 = st.number_input("Second number", value=0.0, format="%g")

operation = st.radio(
    "Operation",
    ["Add (+)", "Subtract (−)", "Multiply (×)", "Divide (÷)", "Power (^)", "Modulus (%)"],
    horizontal=True,
)


def calculate(a: float, b: float, op: str):
    """Return (result, error_message)."""
    if op.startswith("Add"):
        return a + b, None
    if op.startswith("Subtract"):
        return a - b, None
    if op.startswith("Multiply"):
        return a * b, None
    if op.startswith("Divide"):
        if b == 0:
            return None, "Cannot divide by zero."
        return a / b, None
    if op.startswith("Power"):
        try:
            return a ** b, None
        except OverflowError:
            return None, "Result is too large."
    if op.startswith("Modulus"):
        if b == 0:
            return None, "Cannot take modulus by zero."
        return a % b, None
    return None, "Unknown operation."


symbols = {
    "Add": "+", "Subtract": "−", "Multiply": "×",
    "Divide": "÷", "Power": "^", "Modulus": "%",
}

# Keep a running history across reruns
if "history" not in st.session_state:
    st.session_state.history = []

if st.button("Calculate", type="primary", use_container_width=True):
    result, error = calculate(num1, num2, operation)
    if error:
        st.error(error)
    else:
        # Show whole numbers without a trailing .0
        if isinstance(result, float) and result.is_integer():
            result = int(result)
        symbol = symbols[operation.split()[0]]
        expression = f"{num1:g} {symbol} {num2:g} = {result}"
        st.success(f"**Result:** {result}")
        st.session_state.history.insert(0, expression)

# History
if st.session_state.history:
    st.divider()
    st.subheader("History")
    for item in st.session_state.history[:10]:
        st.write(item)
    if st.button("Clear history"):
        st.session_state.history = []
        st.rerun()