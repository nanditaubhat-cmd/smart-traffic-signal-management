import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime

st.set_page_config(
page_title="Smart Traffic Management",
page_icon="🚦",
layout="wide"
)

st.markdown("""

<style>
.stApp {
    background-color: #0b1220;
    color: white;
}
[data-testid="stMetric"] {
    background: #17243a;
    padding: 15px;
    border-radius: 12px;
}
h1, h2, h3 {
    color: #38bdf8;
}
</style>""", unsafe_allow_html=True)

DIRECTIONS = ["North", "East", "South", "West"]

DEFAULT = {
"North": 25,
"East": 45,
"South": 15,
"West": 30
}

if "vehicles" not in st.session_state:
    st.session_state.vehicles = DEFAULT.copy()

if "active" not in st.session_state:
    st.session_state.active = "East"

if "emergency" not in st.session_state:
    st.session_state.emergency = "None"

if "history" not in st.session_state:
    st.session_state.history = []

if "pedestrian" not in st.session_state:
    st.session_state.pedestrian = False

if "active" not in st.session_state:
    st.session_state.active = "East"

if "emergency" not in st.session_state:
    st.session_state.emergency = "None"

if "history" not in st.session_state:
    st.session_state.history = []

if "pedestrian" not in st.session_state:
    st.session_state.pedestrian = False

def green_time(count):
    return min(60, max(10, 10 + int(count * 0.8)))

def select_direction():
if st.session_state.emergency != "None":
return st.session_state.emergency

return max(
    DIRECTIONS,
    key=lambda x: st.session_state.vehicles[x]
)

def change_signal(direction):
st.session_state.active = direction

st.session_state.history.append({
    "Time": datetime.now().strftime("%H:%M:%S"),
    "Direction": direction,
    "Vehicles": st.session_state.vehicles[direction]
})

st.markdown("""

🚦 SMART TRAFFIC SIGNAL MANAGEMENT SYSTEM

Intelligent Traffic Control & Adaptive Signal Simulation

---

""")

st.sidebar.title("⚙️ CONTROL PANEL")

mode = st.sidebar.radio(
"Operating Mode",
["Automatic", "Manual"]
)

st.sidebar.subheader("🚗 Traffic Density")

for direction in DIRECTIONS:
st.session_state.vehicles[direction] = st.sidebar.slider(
direction + " Road Vehicles",
0, 100,
st.session_state.vehicles[direction]
)

st.sidebar.divider()

st.sidebar.subheader("🚑 Emergency Control")

st.session_state.emergency = st.sidebar.selectbox(
"Emergency Vehicle Direction",
["None"] + DIRECTIONS
)

if st.session_state.emergency != "None":
st.sidebar.warning("Emergency priority activated!")

st.sidebar.divider()

if mode == "Automatic":

if st.sidebar.button("▶ APPLY AUTOMATIC SIGNAL", use_container_width=True):
    change_signal(select_direction())
    st.rerun()

else:

manual = st.sidebar.selectbox(
    "Select Green Signal",
    DIRECTIONS
)

if st.sidebar.button("SET SIGNAL", use_container_width=True):
    change_signal(manual)
    st.rerun()

if st.sidebar.button("🔄 RESET SYSTEM", use_container_width=True):
st.session_state.vehicles = DEFAULT.copy()
st.session_state.active = "East"
st.session_state.emergency = "None"
st.session_state.history = []
st.session_state.pedestrian = False
st.rerun()

total = sum(st.session_state.vehicles.values())

active = st.session_state.active

duration = green_time(
st.session_state.vehicles[active]
)

densest = select_direction()

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Vehicles", total)
c2.metric("Green Signal", active)
c3.metric("Green Duration", str(duration) + " sec")
c4.metric("Active Emergency", st.session_state.emergency)

st.divider()

st.subheader("🚦 LIVE TRAFFIC SIGNAL STATUS")

cols = st.columns(4)

for col, direction in zip(cols, DIRECTIONS):

is_green = direction == active

with col:

    st.markdown(
        f"### {direction} Road"
    )

    st.markdown(
        f"**Vehicles: {st.session_state.vehicles[direction]}**"
    )

    st.markdown(
        f"""
        <div style="
            background:#182438;
            border-radius:15px;
            padding:15px;
            text-align:center;
        ">
        <div style="
            width:38px;
            height:38px;
            border-radius:50%;
            margin:8px auto;
            background:#ef4444;
            opacity:{0.25 if is_green else 1};
        "></div>

        <div style="
            width:38px;
            height:38px;
            border-radius:50%;
            margin:8px auto;
            background:#facc15;
            opacity:0.25;
        "></div>

        <div style="
            width:38px;
            height:38px;
            border-radius:50%;
            margin:8px auto;
            background:#22c55e;
            opacity:{1 if is_green else 0.25};
            box-shadow:{'0 0 15px #22c55e' if is_green else 'none'};
        "></div>

        <h4 style="color:{'#4ade80' if is_green else '#f87171'}">
        {'GREEN - GO' if is_green else 'RED - STOP'}
        </h4>
        </div>
        """,
        unsafe_allow_html=True
    )

st.divider()

left, right = st.columns(2)

with left:

st.subheader("📊 Traffic Density Analysis")

df = pd.DataFrame({
    "Direction": DIRECTIONS,
    "Vehicles": [
        st.session_state.vehicles[d]
        for d in DIRECTIONS
    ]
})

fig = px.bar(
    df,
    x="Direction",
    y="Vehicles",
    color="Vehicles",
    text="Vehicles",
    color_continuous_scale="RdYlGn_r"
)

fig.update_layout(
    template="plotly_dark",
    paper_bgcolor="#0b1220",
    plot_bgcolor="#0b1220"
)

st.plotly_chart(fig, use_container_width=True)

with right:

st.subheader("🤖 Smart Signal Decision")

if st.session_state.emergency != "None":

    st.success(
        f"Emergency priority: {st.session_state.emergency} Road"
    )

else:

    st.info(
        f"Highest traffic density: {densest} Road"
    )

st.write(
    "Recommended green duration:",
    green_time(st.session_state.vehicles[densest]),
    "seconds"
)

st.write(
    "The system selects the road with the highest vehicle count."
)

st.divider()

st.subheader("🚶 PEDESTRIAN CROSSING")

p1, p2 = st.columns(2)

with p1:

if st.button("REQUEST PEDESTRIAN CROSSING"):

    st.session_state.pedestrian = True

with p2:

if st.button("CLEAR REQUEST"):

    st.session_state.pedestrian = False

if st.session_state.pedestrian:

st.warning(
    "Pedestrian crossing requested. "
    "A safe crossing interval should be scheduled."
)

else:

st.success("No pedestrian crossing request.")

st.divider()

st.subheader("📋 SIGNAL CHANGE HISTORY")

if st.session_state.history:

history_df = pd.DataFrame(
    st.session_state.history[::-1]
)

st.dataframe(
    history_df,
    use_container_width=True,
    hide_index=True
)

else:

st.info("No signal changes recorded yet.")

st.divider()

st.caption(
"Smart Traffic Signal Management System | "
"Academic Simulation Project | 2026"
)

st.caption(
"This is a software simulation, not a controller for real traffic lights."
)
