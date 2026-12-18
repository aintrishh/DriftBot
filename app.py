
import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from research_data import FOILSIM_RESULTS, DRS_MODE_RESULTS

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


# ---------------- ADVANCED ANALYTICS ----------------

st.subheader("Advanced Performance Analytics")

# Generate speed range
speeds_kmh = np.linspace(0, 350, 150)
speeds_ms = speeds_kmh / 3.6

# Calculate aerodynamic forces
drag_values = 0.5 * RHO * speeds_ms**2 * cd * area

downforce_values = (
    0.5 * RHO * speeds_ms**2 * max(0, -cl) * area
)

power_values = drag_values * speeds_ms / 1000

# Create tabs
tab1, tab2, tab3, tab4 = st.tabs([
    "Drag Analysis",
    "Downforce Analysis",
    "Power Analysis",
    "Performance Insights"
])

# ---------------- DRAG ----------------

with tab1:

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=speeds_kmh,
        y=drag_values,
        mode="lines",
        name="Drag Force",
        line=dict(width=3)
    ))

    fig.add_vline(
        x=speed_kmh,
        line_dash="dash",
        annotation_text="Current Speed"
    )

    fig.update_layout(
        title="Aerodynamic Drag vs Speed",
        xaxis_title="Speed (km/h)",
        yaxis_title="Drag Force (N)",
        template="plotly_dark"
    )

    st.plotly_chart(fig, use_container_width=True)

# ---------------- DOWNFORCE ----------------

with tab2:

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=speeds_kmh,
        y=downforce_values,
        mode="lines",
        name="Downforce",
        line=dict(width=3)
    ))

    fig.update_layout(
        title="Downforce vs Speed",
        xaxis_title="Speed (km/h)",
        yaxis_title="Downforce (N)",
        template="plotly_dark"
    )

    st.plotly_chart(fig, use_container_width=True)

# ---------------- POWER ----------------

with tab3:

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=speeds_kmh,
        y=power_values,
        mode="lines",
        name="Aerodynamic Power",
        line=dict(width=3)
    ))

    fig.add_vline(
        x=speed_kmh,
        line_dash="dash"
    )

    fig.update_layout(
        title="Aerodynamic Power vs Speed",
        xaxis_title="Speed (km/h)",
        yaxis_title="Power (kW)",
        template="plotly_dark"
    )

    st.plotly_chart(fig, use_container_width=True)

# ---------------- INSIGHTS ----------------

with tab4:

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Current Drag",
        f"{drag:.2f} N"
    )

    col2.metric(
        "Current Downforce",
        f"{downforce:.2f} N"
    )

    col3.metric(
        "Current Aerodynamic Power",
        f"{power / 1000:.2f} kW"
    )

    st.markdown("### Engineering Observations")

    st.write(
        f"At {speed_kmh} km/h, the vehicle experiences "
        f"{drag:.2f} N of aerodynamic drag."
    )

    st.write(
        f"The aerodynamic downforce is {downforce:.2f} N."
    )

    st.write(
        f"Approximately {power / 1000:.2f} kW of power "
        "is required to overcome aerodynamic drag."
    )

    if speed > 0:
        st.write(
            f"Drag power per unit speed: "
            f"{power / speed:.2f} N."
        )

    st.info(
        "Model limitation: These results assume constant "
        "air density and aerodynamic coefficients."
    )


# ==========================================
# DRIFTBOT RESEARCH DATABASE
# ==========================================

st.divider()
st.title("Research Laboratory")
st.caption("NASA FoilSim | Recorded Aerodynamic Observations")

research_df = pd.DataFrame(FOILSIM_RESULTS)

# Recalculate L/D for transparency
research_df["calculated_ld"] = (
    research_df["lift_lbs"].abs() /
    research_df["drag_lbs"]
).round(2)

st.subheader("Research Dataset")

st.write(
    "Recorded aerodynamic observations across "
    "three transportation categories."
)

category = st.selectbox(
    "Select research category",
    ["All Categories"] +
    sorted(research_df["category"].unique().tolist())
)

if category != "All Categories":
    filtered_df = research_df[
        research_df["category"] == category
    ]
else:
    filtered_df = research_df

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)

# ------------------------------------------
# DRAG VS DOWNFORCE
# ------------------------------------------

st.subheader("Aerodynamic Force Distribution")

fig = px.scatter(
    filtered_df,
    x="drag_lbs",
    y=filtered_df["lift_lbs"].abs(),
    color="category",
    hover_name="configuration",
    size="drag_lbs",
    labels={
        "drag_lbs": "Drag Force (lbs)",
        "y": "Downforce Magnitude (lbs)"
    },
    title="Drag vs Downforce"
)

fig.update_layout(template="plotly_dark")

st.plotly_chart(
    fig,
    use_container_width=True
)

# ------------------------------------------
# CAMBER ANALYSIS
# ------------------------------------------

st.subheader("Camber vs Aerodynamic Forces")

fig2 = px.scatter(
    filtered_df,
    x="camber",
    y="lift_lbs",
    color="category",
    hover_name="configuration",
    labels={
        "camber": "Camber (%)",
        "lift_lbs": "Lift Force (lbs)"
    },
    title="Camber vs Lift"
)

fig2.update_layout(template="plotly_dark")

st.plotly_chart(
    fig2,
    use_container_width=True
)

# ------------------------------------------
# DATA PROVENANCE
# ------------------------------------------

with st.expander("Dataset methodology and limitations"):

    st.write(
        "Source: " + DATA_SOURCE
    )

    st.write(
        "Simulation speed: 100 mph"
    )

    st.write(
        "Altitude: 0 ft"
    )

    st.write(
        "Air density: 1.225 kg/m³"
    )

    st.write(
        "These are airfoil simulation observations. "
        "They should not be interpreted as independently "
        "validated full-vehicle performance measurements."
    )

    st.write(
        "Reference areas and configuration assumptions "
        "must be considered when interpreting comparisons."
    )
