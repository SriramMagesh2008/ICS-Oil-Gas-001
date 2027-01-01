
"""
OILFIELD 001 - SCADA SERVER

Purpose:
- Collect telemetry from three simulated RTUs.
- Maintain a central view of wellsite conditions.
- Evaluate process measurements against demonstration alarm limits.
- Generate a consolidated SCADA monitoring report.

Educational simulation only.
"""

import json
import time
from datetime import datetime, timezone
from scada.historian import record_telemetry

from controllers.rtu_simulator import (
    RTUS,
    collect_rtu_data
)


# --------------------------------------------------
# SCADA CONFIGURATION
# --------------------------------------------------

SCADA_ID = "SCADA-001"

SCAN_INTERVAL = 3

# Demonstration thresholds only.
# These are NOT real engineering or safety limits.

ALARM_LIMITS = {
    "pressure_high": 110.0,
    "pressure_low": 60.0,
    "temperature_high": 90.0,
    "flow_low": 100.0
}


# --------------------------------------------------
# SCADA DATA ACQUISITION
# --------------------------------------------------

def acquire_telemetry():

    telemetry_batch = []

    for rtu_id, well_id in RTUS.items():

        telemetry = collect_rtu_data(
            rtu_id,
            well_id
        )

        telemetry_batch.append(telemetry)

    # Store acquired measurements in HIST-001.
    record_telemetry(telemetry_batch)

    return telemetry_batch


# --------------------------------------------------
# ALARM MANAGEMENT
# --------------------------------------------------

def evaluate_alarms(telemetry_batch):

    alarms = []

    for telemetry in telemetry_batch:

        well_id = telemetry["well_id"]
        instruments = telemetry["instruments"]

        pressure = instruments["PT"]["value"]
        temperature = instruments["TT"]["value"]
        flow = instruments["FT"]["value"]

        if pressure > ALARM_LIMITS["pressure_high"]:
            alarms.append({
                "asset": well_id,
                "tag": "PT",
                "severity": "HIGH",
                "message": "High well pressure"
            })

        if pressure < ALARM_LIMITS["pressure_low"]:
            alarms.append({
                "asset": well_id,
                "tag": "PT",
                "severity": "HIGH",
                "message": "Low well pressure"
            })

        if temperature > ALARM_LIMITS["temperature_high"]:
            alarms.append({
                "asset": well_id,
                "tag": "TT",
                "severity": "HIGH",
                "message": "High well temperature"
            })

        if (
            telemetry["status"] == "RUNNING"
            and flow < ALARM_LIMITS["flow_low"]
        ):
            alarms.append({
                "asset": well_id,
                "tag": "FT",
                "severity": "MEDIUM",
                "message": "Low production flow"
            })

    return alarms


# --------------------------------------------------
# SCADA MONITORING REPORT
# --------------------------------------------------

def generate_scada_report(telemetry_batch, alarms):

    return {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "scada_id": SCADA_ID,
        "system_status": "ONLINE",
        "connected_rtus": len(telemetry_batch),
        "wellsite_data": telemetry_batch,
        "alarm_count": len(alarms),
        "alarms": alarms
    }


# --------------------------------------------------
# MAIN SCADA LOOP
# --------------------------------------------------

def main():

    print("=" * 65)
    print("OILFIELD 001 - SCADA SERVER")
    print("Supervisory monitoring started")
    print("=" * 65)

    cycle = 1

    try:

        while True:

            print(f"\nSCADA SCAN CYCLE: {cycle}")

            # Acquire measurements from remote RTUs.
            telemetry_batch = acquire_telemetry()

            # Evaluate process alarms.
            alarms = evaluate_alarms(telemetry_batch)

            # Generate central monitoring report.
            report = generate_scada_report(
                telemetry_batch,
                alarms
            )

            print(json.dumps(report, indent=4))

            cycle += 1
            time.sleep(SCAN_INTERVAL)

    except KeyboardInterrupt:

        print("\nSCADA monitoring stopped.")


if __name__ == "__main__":
    main()
