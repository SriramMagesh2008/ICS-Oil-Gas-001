
"""
Oilfield 001 - Field Simulator

Purpose:
Simulate three onshore oil production wellsites.
Generate process measurements for the future RTU, PLC,
SCADA, HMI and OT cybersecurity components.

Simulation only. Not intended for real industrial control.
"""

import random
import time
from datetime import datetime, timezone


# --------------------------------------------------
# FIELD CONFIGURATION
# --------------------------------------------------

WELLS = {
    "WELL-001": {
        "name": "Wellsite 01",
        "pressure": 85.0,
        "temperature": 72.0,
        "flow_rate": 1200.0,
        "choke_position": 65.0,
        "status": "RUNNING",
    },
    "WELL-002": {
        "name": "Wellsite 02",
        "pressure": 92.0,
        "temperature": 75.0,
        "flow_rate": 1450.0,
        "choke_position": 70.0,
        "status": "RUNNING",
    },
    "WELL-003": {
        "name": "Wellsite 03",
        "pressure": 78.0,
        "temperature": 68.0,
        "flow_rate": 980.0,
        "choke_position": 55.0,
        "status": "RUNNING",
    },
}


# --------------------------------------------------
# PROCESS SIMULATION
# --------------------------------------------------

def update_well(well):
    """Generate small changes in well operating conditions."""

    if well["status"] != "RUNNING":
        well["flow_rate"] = 0.0
        return

    well["pressure"] += random.uniform(-0.8, 0.8)
    well["temperature"] += random.uniform(-0.3, 0.3)
    well["flow_rate"] += random.uniform(-15.0, 15.0)

    # Keep simulated measurements within reasonable limits.
    well["pressure"] = max(50.0, min(120.0, well["pressure"]))
    well["temperature"] = max(40.0, min(100.0, well["temperature"]))
    well["flow_rate"] = max(0.0, min(2000.0, well["flow_rate"]))


# --------------------------------------------------
# FIELD DATA COLLECTION
# --------------------------------------------------

def collect_field_data():
    """Collect simulated measurements from all three wellsites."""

    timestamp = datetime.now(timezone.utc).isoformat()

    for well_id, well in WELLS.items():
        update_well(well)

        print("-" * 55)
        print(f"Timestamp: {timestamp}")
        print(f"Asset: {well_id} | {well['name']}")
        print(f"Status: {well['status']}")
        print(f"Pressure: {well['pressure']:.2f} bar")
        print(f"Temperature: {well['temperature']:.2f} °C")
        print(f"Flow rate: {well['flow_rate']:.2f} units/hour")
        print(f"Choke position: {well['choke_position']:.1f}%")


# --------------------------------------------------
# MAIN SIMULATION LOOP
# --------------------------------------------------

def main():
    print("=" * 55)
    print("OILFIELD 001 - ONshore FIELD SIMULATOR")
    print("Simulation started")
    print("=" * 55)

    try:
        while True:
            collect_field_data()
            time.sleep(3)

    except KeyboardInterrupt:
        print("\nField simulation stopped.")


if __name__ == "__main__":
    main()
