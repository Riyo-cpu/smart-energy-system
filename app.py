import streamlit as st
import random
import time
import pandas as pd

st.set_page_config(page_title="Smart Energy System", layout="wide")

st.title("🏠 Smart Home Energy Management System")

# Devices and power ratings
devices = {
    "Fan": 50,
    "Light": 20,
    "AC": 1500,
    "TV": 100
}

# Sidebar for control
st.sidebar.header("🔌 Device Control")

device_status = {}
total_usage = 0

for device, power in devices.items():
    status = st.sidebar.toggle(device)
    device_status[device] = status

    if status:
        total_usage += power

# Main display
col1, col2 = st.columns(2)

with col1:
    st.subheader("⚡ Energy Usage")
    st.metric(label="Total Consumption", value=f"{total_usage} W")

with col2:
    st.subheader("📊 Device Status")
    for device, status in device_status.items():
        if status:
            st.success(f"{device}: ON")
        else:
            st.error(f"{device}: OFF")

# --- SMART ANALYSIS ---
st.subheader("🤖 Smart Analysis")

if total_usage > 1000:
    st.warning("⚠️ High energy usage detected!")

if device_status["AC"] and total_usage > 1000:
    st.info("💡 Suggestion: Turn off AC to save energy")

if total_usage < 200:
    st.success("🌱 Energy usage is efficient")

# --- REAL-TIME GRAPH ---
st.subheader("📈 Energy Usage Trend")

# Simulated data
data = [random.randint(100, 2000) for _ in range(10)]
df = pd.DataFrame(data, columns=["Energy Usage (W)"])

st.line_chart(df)

# --- AUTO REFRESH ---
st.caption("🔄 Auto-refresh every few seconds")
time.sleep(2)
st.rerun()
