
import streamlit as st
import numpy as np
import pandas as pd

# ---------------- CONFIGURATION ----------------

st.set_page_config(
    page_title="DriftBot | Aerodynamic Simulator",
    page_icon="🏎️",
    layout="wide"
)

RHO = 1.225

# ---------------- DESIGN ----------------

st.markdown("""
<style>
.stApp {
    background-color: #101318;
}
h1, h2, h3 {
    color: #ffffff;
}
[data-testid="stMetric"] {
    background: #1b222c;
    padding: 18px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

st.title("🏎️ DRIFTBOT")
st.caption("VEHICLE AERODYNAMICS & PERFORMANCE SIMULATOR")
st.divider()

# ---------------- SIDEBAR ----------------

st.sidebar.header("Vehicle Configuration")

speed_kmh = st.sidebar.slider(
    "Vehicle Speed (km/h)", 0, 350, 120
)

area = st.sidebar.slider(
    "Frontal Area (m²)", 1.0, 4.0, 2.2, 0.1
)

cd = st.sidebar.slider(
    "Drag Coefficient (Cd)", 0.10, 1.20, 0.30, 0.01
)

cl = st.sidebar.slider(
    "Lift Coefficient (Cl)", -1.50, 1.50, -0.10, 0.01
)

# ---------------- CALCULATIONS ----------------

speed = speed_kmh / 3.6

dynamic_pressure = 0.5 * RHO * speed**2

drag = dynamic_pressure * cd * area
lift = dynamic_pressure * cl * area
downforce = max(0, -lift)
power = drag * speed

# ---------------- RESULTS ----------------

st.subheader("Aerodynamic Analysis")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Drag Force", f"{drag:.1f} N")
col2.metric("Lift Force", f"{lift:.1f} N")
col3.metric("Downforce", f"{downforce:.1f} N")
col4.metric("Drag Power", f"{power / 1000:.2f} kW")

st.divider()

# ---------------- PERFORMANCE GRAPH ----------------

st.subheader("Performance Analysis")

speeds_kmh = np.linspace(0, 350, 100)
speeds_ms = speeds_kmh / 3.6

drag_values = (
    0.5 * RHO * speeds_ms**2 * cd * area
)

downforce_values = (
    0.5 * RHO * speeds_ms**2 * max(0, -cl) * area
)

chart_data = pd.DataFrame({
    "Speed (km/h)": speeds_kmh,
    "Drag Force (N)": drag_values,
    "Downforce (N)": downforce_values
})

st.line_chart(
    chart_data,
    x="Speed (km/h)",
    y=["Drag Force (N)", "Downforce (N)"]
)

# ---------------- POWER ANALYSIS ----------------

st.subheader("Aerodynamic Power Requirement")

power_values = drag_values * speeds_ms / 1000

power_data = pd.DataFrame({
    "Speed (km/h)": speeds_kmh,
    "Power (kW)": power_values
})

st.line_chart(
    power_data,
    x="Speed (km/h)",
    y="Power (kW)"
)

# ---------------- MODEL INFORMATION ----------------

with st.expander("About the simulation"):
    st.write("""
    DriftBot calculates aerodynamic forces using
    simplified aerodynamic equations.

    Model assumptions:
    - Constant air density of 1.225 kg/m³
    - Constant aerodynamic coefficients
    - Steady airflow
    - No wind or environmental variations

    This is an analytical model, not a CFD simulation.
    """)

st.divider()

st.caption("DRIFTBOT v2.0 | Developed by Trisha Thakur")
