import streamlit as st
import time

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="IoT Monitoring Dashboard",
    layout="wide"
)

# ---------------- SIDEBAR ----------------
st.sidebar.image("logo.png", width=150)
st.sidebar.title("Navigation")

menu = st.sidebar.radio(
    "Select Page",
    ["Home", "Device Status", "Power Usage", "Alerts"]
)

# ---------------- HOME PAGE ----------------
if menu == "Home":
    st.title("📊 IoT Monitoring Dashboard")
    st.subheader("Real-time Device Monitoring System")

    st.image("dashboard.jpg", use_column_width=True)

    col1, col2, col3 = st.columns(3)
    col1.metric("Active Devices", "15")
    col2.metric("Total Runtime", "124 hrs")
    col3.metric("Alerts", "3")

# ---------------- DEVICE STATUS ----------------
elif menu == "Device Status":
    st.header("📡 Device Status")

    devices = {
        "Device 1": "Online",
        "Device 2": "Offline",
        "Device 3": "Online"
    }

    for d, status in devices.items():
        st.write(f"**{d}** : {status}")

    if st.button("🔄 Refresh Status"):
        with st.spinner("Updating status..."):
            time.sleep(2)
        st.success("Device status refreshed!")

# ---------------- POWER USAGE ----------------
elif menu == "Power Usage":
    st.header("⚡ Power Consumption")

    power_data = [120, 200, 150, 300, 250, 400]
    st.line_chart(power_data)

    if st.button("📥 Save Data"):
        st.success("Power data saved successfully!")

# ---------------- ALERTS ----------------
elif menu == "Alerts":
    st.header("🚨 Alerts Panel")

    if st.button("Send Alert"):
        st.warning("Alert sent to admin!")

    if st.button("Clear Alerts"):
        st.success("All alerts cleared!")
