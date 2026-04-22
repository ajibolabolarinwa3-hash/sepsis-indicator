import streamlit as st

# --- Page Config ---
st.set_page_config(page_title="Sepsis Checker", layout="centered")

# --- Custom Purple Background ---
st.markdown(
    """
    <style>
    .stApp {
        background-color: #6a0dad;
        color: white;
    }
    .stNumberInput label, .stTextInput label {
        color: white !important;
    }
    .stButton button {
        background-color: white;
        color: #6a0dad;
        font-weight: bold;
    }
    footer {
        visibility: hidden;
    }
    .footer {
        position: fixed;
        bottom: 10px;
        width: 100%;
        text-align: center;
        color: white;
        font-size: 14px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# --- Title ---
st.title("🩺 Sepsis Risk Checker")

st.write("Enter patient vital signs below:")

# --- Inputs ---
heart_rate = st.number_input("Heart Rate (bpm)", min_value=0)
respiratory_rate = st.number_input("Respiratory Rate (breaths/min)", min_value=0)
oxygen_saturation_rate = st.number_input("Oxygen Saturation (%)", min_value=0)
temperature = st.number_input("Temperature (°C)", min_value=0)
systolic_bp = st.number_input("Systolic Blood Pressure (mmHg)", min_value=0)

# --- Button ---
if st.button("Check Sepsis Risk"):
    if (
        heart_rate <= 50
        or respiratory_rate >= 25
        or oxygen_saturation_rate < 92
        or temperature <= 35
        or systolic_bp <= 90
    ):
        st.error("⚠️ Possible Sepsis")
    else:
        st.success("✅ Sepsis Unlikely")

# --- Footer ---
st.markdown('<div class="footer">Created by JB</div>', unsafe_allow_html=True)