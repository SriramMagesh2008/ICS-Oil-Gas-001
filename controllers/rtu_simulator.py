
"""
Oilfield 001 - RTU Simulator

Simulates three Remote Terminal Units (RTUs)
collecting instrumentation data from remote wellsites.
"""

import time
import json
from datetime import datetime, timezone

from simulation.field_simulator import WELLS, update_well


# --------------------------------------------------
# RTU CONFIGURATION
# --------------------------------------------------

RTUS = {
    "RTU-001": "WELL-001",
    "RTU-002": "WELL-002",
    "RTU-003": "WELL-003",
}


# --------------------------------------------------
# RTU DATA ACQUISITION
# --------------------------------------------------

def collect_rtu_data(rtu_id, well_id):

    well = WELLS[well_id]
    update_well(well)

    telemetry = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "rtu_id": rtu_id,
        "well_id": well_id,
        "status": well["status"],
        "instruments": {
            "PT": {
                "description": "Pressure Transmitter",
                "value": round(well["pressure"], 2),
                "unit": "bar"
            },
            "TT": {
                "description": "Temperature Transmitter",
                "value": round(well["temperature"], 2),
                "unit": "C"
            },
            "FT": {
                "description": "Flow Transmitter",
                "value": round(well["flow_rate"], 2),
                "unit": "units/hour"
            },
            "ZT": {
                "description": "Choke Position Transmitter",
                "value": well["choke_position"],
                "unit": "%"
            }
        }
    }

    return telemetry


# --------------------------------------------------
# RTU MONITORING
# --------------------------------------------------

def main():

    print("=" * 60)
    print("OILFIELD 001 - RTU TELEMETRY SIMULATOR")
    print("=" * 60)

    try:
        while True:

            for rtu_id, well_id in RTUS.items():

                data = collect_rtu_data(rtu_id, well_id)

                print("\nRTU TELEMETRY:")
                print(json.dumps(data, indent=4))

            time.sleep(3)

    except KeyboardInterrupt:
        print("\nRTU simulation stopped.")


if __name__ == "__main__":
    main()
