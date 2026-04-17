import sys
import os
import time
import streamlit as st
import streamlit.components.v1 as components

# -------------------------------------------------
# Fix import path so Python can access models folder
# -------------------------------------------------
PROJECT_ROOT = os.path.abspath(os.path.dirname(__file__))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from models.map_engine import create_disaster_map

# -------------------------------------------------
# Page Configuration
# -------------------------------------------------
st.set_page_config(
    page_title="Disaster Traffic Decision Support System",
    layout="centered"
)

st.title("🚦 Disaster Traffic Decision Support System (Chennai)")
st.write("AI-assisted emergency traffic planning during disasters")

# -------------------------------------------------
# Initialize session state
# -------------------------------------------------
if "decision_done" not in st.session_state:
    st.session_state.decision_done = False

if "map_ready" not in st.session_state:
    st.session_state.map_ready = False

if "map_html" not in st.session_state:
    st.session_state.map_html = None

# -------------------------------------------------
# User Inputs
# -------------------------------------------------
disaster = st.selectbox(
    "Select Disaster Type",
    ["Flood", "Earthquake", "Cyclone"]
)

zone = st.selectbox(
    "Emergency Vehicle Starting Zone",
    ["Zone-A", "Zone-B", "Zone-C"]
)

severity = st.selectbox(
    "Disaster Severity Level",
    ["Low", "Medium", "High"]
)

# -------------------------------------------------
# Generate Decision Button
# -------------------------------------------------
if st.button("Generate Decision"):

    st.session_state.decision_done = True
    st.session_state.map_ready = False
    st.session_state.map_html = None

# -------------------------------------------------
# AI Recommendation Output
# -------------------------------------------------
if st.session_state.decision_done:

    st.subheader("🧠 AI Recommendation")

    st.write(
        f"""
Emergency vehicles should be dispatched from **{zone}**.

A **{severity} severity {disaster}** has been detected.

Traffic authorities should activate priority signal clearance
to ensure the fastest emergency response across Chennai.
"""
    )

    # Delay map loading for smoother UI
    if not st.session_state.map_ready:

        with st.spinner("⏳ Preparing Chennai emergency route map (10 seconds)..."):
            time.sleep(10)

        map_object = create_disaster_map(disaster, zone, severity)

        st.session_state.map_html = map_object._repr_html_()
        st.session_state.map_ready = True

# -------------------------------------------------
# Render Map (Stable HTML rendering)
# -------------------------------------------------
if st.session_state.map_ready and st.session_state.map_html:

    st.subheader("🗺️ Chennai Emergency Response Map")

    components.html(
        st.session_state.map_html,
        height=520,
        scrolling=False
    )