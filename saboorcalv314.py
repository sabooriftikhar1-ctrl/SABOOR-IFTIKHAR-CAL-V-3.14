
import streamlit as st
import streamlit.components.v1 as components

# Page Config
st.set_page_config(page_title="Calculator Python version = 3.14", layout="centered")

st.title("Calculator Python version = 3.14")

# ------------------------
# Session State
# ------------------------
if "expression" not in st.session_state:
    st.session_state.expression = ""

# ------------------------
# Keyboard Support (JavaScript Injection)
# ------------------------
# This script listens for keydown events and clicks the corresponding Streamlit button
components.html(
    """
    <script>
    const doc = window.parent.document;
    doc.addEventListener('keydown', function(e) {
        let key = e.key;
        if (key === 'Enter') key = '=';
        if (key === 'Escape') key = 'C';
        if (key === 'Backspace') key = '⌫';

        // Find all buttons in the Streamlit app
        const buttons = Array.from(doc.querySelectorAll('button'));
        // Find the button that matches the key pressed
        const targetButton = buttons.find(btn => btn.innerText.trim() === key);

        if (targetButton) {
            targetButton.click();
        }
    });
    </script>
    """,
    height=0,
)

# ------------------------
# Display (The UI)
# ------------------------
st.text_input("Display", st.session_state.expression, disabled=True)


# ------------------------
# Button Click Handler
# ------------------------
def click(value):
    if value == "=":
        try:
            # Using eval cautiously as per your original logic
            st.session_state.expression = str(eval(st.session_state.expression))
        except:
            st.session_state.expression = "Error"
    elif value == "C":
        st.session_state.expression = ""
    elif value == "⌫":
        st.session_state.expression = st.session_state.expression[:-1]
    else:
        st.session_state.expression += value

    # FIX: Force rerun so the Display updates immediately on the first click
    st.rerun()


# ------------------------
# Standard Buttons Layout
# ------------------------
buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "=", "+"],
    ["C", "⌫"]
]

for row in buttons:
    cols = st.columns(len(row))
    for i, button in enumerate(row):
        if cols[i].button(button, use_container_width=True):
            click(button)