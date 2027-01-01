
"""
OILFIELD 001 - HMI DASHBOARD

Browser-based operator interface for the simulated oilfield.
Educational demonstration only.
"""

import streamlit as st
import pandas as pd

from scada.scada_server import (
    acquire_telemetry,
    evaluate_alarms
)


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Oilfield 001 | Central Control Room",
    page_icon="🏭",
    layout="wide"
)

st.title("OILFIELD 001")
st.subheader("Central Control Room | Operator HMI")

st.caption(
    "Simulated Onshore Oil & Gas Production Facility"
)


# --------------------------------------------------
# DATA ACQUISITION
# --------------------------------------------------

telemetry = acquire_telemetry()
alarms = evaluate_alarms(telemetry)


# --------------------------------------------------
# OVERALL SYSTEM STATUS
# --------------------------------------------------

st.divider()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Connected RTUs", len(telemetry))

with col2:
    st.metric("Monitored Wells", len(telemetry))

with col3:
    st.metric("Active Alarms", len(alarms))


# --------------------------------------------------
# WELLsite MONITORING
# --------------------------------------------------

st.divider()
st.header("Wellsite Monitoring")

rows = []

for well in telemetry:

    instruments = well["instruments"]

    rows.append({
        "Wellsite": well["well_id"],
        "RTU": well["rtu_id"],
        "Status": well["status"],
        "Pressure (bar)": instruments["PT"]["value"],
        "Temperature (°C)": instruments["TT"]["value"],
        "Flow Rate": instruments["FT"]["value"],
        "Choke Position (%)": instruments["ZT"]["value"]
    })

df = pd.DataFrame(rows)

st.dataframe(
    df,
    use_container_width=True,
    hide_index=True
)


# --------------------------------------------------
# INDIVIDUAL WELL DETAILS
# --------------------------------------------------

st.divider()
st.header("Individual Well Measurements")

for well in telemetry:

    instruments = well["instruments"]

    with st.expander(well["well_id"]):

        c1, c2, c3, c4 = st.columns(4)

        c1.metric(
            "Pressure",
            f"{instruments['PT']['value']} bar"
        )

        c2.metric(
            "Temperature",
            f"{instruments['TT']['value']} °C"
        )

        c3.metric(
            "Flow Rate",
            instruments["FT"]["value"]
        )

        c4.metric(
            "Choke Position",
            f"{instruments['ZT']['value']}%"
        )


# --------------------------------------------------
# ALARM DISPLAY
# --------------------------------------------------

st.divider()
st.header("Process Alarm Summary")

if alarms:

    st.warning(f"{len(alarms)} active alarm(s)")

    for alarm in alarms:

        st.error(
            f"{alarm['severity']} | "
            f"{alarm['asset']} | "
            f"{alarm['message']}"
        )

else:

    st.success("No active process alarms.")

st.divider()

st.caption(
    "OILFIELD 001 | Educational ICS Simulation | "
    "Not connected to real industrial equipment."
)
