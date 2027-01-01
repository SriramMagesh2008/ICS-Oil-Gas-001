
"""
Oilfield 001 - CPF PLC Simulator

Simulates the Central Processing Facility PLC.
Receives wellsite telemetry and calculates
basic production and separator process values.

Educational simulation only.
"""

from datetime import datetime, timezone


# --------------------------------------------------
# CPF PROCESS CONFIGURATION
# --------------------------------------------------

SEPARATOR = {
    "pressure": 12.0,
    "temperature": 55.0,
    "liquid_level": 50.0,
    "status": "RUNNING",
}


# --------------------------------------------------
# RECEIVE WELLsite DATA
# --------------------------------------------------

def receive_wellsite_data(telemetry_batch):
    """
    Receive telemetry collected by the three RTUs.
    """

    total_flow = 0.0

    for telemetry in telemetry_batch:
        total_flow += telemetry["instruments"]["FT"]["value"]

    return total_flow


# --------------------------------------------------
# THREE-PHASE SEPARATOR SIMULATION
# --------------------------------------------------

def update_separator(total_flow):
    """
    Simulate basic separator operating conditions.
    """

    if total_flow <= 0:
        SEPARATOR["status"] = "NO INCOMING FLOW"
        return

    SEPARATOR["status"] = "RUNNING"

    # Simplified educational process relationships.
    SEPARATOR["liquid_level"] += (total_flow / 10000) - 0.5

    SEPARATOR["liquid_level"] = max(
        0.0,
        min(100.0, SEPARATOR["liquid_level"])
    )

    SEPARATOR["pressure"] += 0.02

    if SEPARATOR["pressure"] > 15.0:
        SEPARATOR["pressure"] = 12.0


# --------------------------------------------------
# CPF PLC OUTPUT
# --------------------------------------------------

def generate_cpf_report(total_flow):

    return {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "controller": "PLC-CPF-001",
        "facility": "Central Processing Facility",
        "incoming_total_flow": round(total_flow, 2),
        "separator": {
            "pressure_bar": round(SEPARATOR["pressure"], 2),
            "temperature_c": SEPARATOR["temperature"],
            "liquid_level_percent": round(
                SEPARATOR["liquid_level"], 2
            ),
            "status": SEPARATOR["status"]
        }
    }


# --------------------------------------------------
# TEST ENTRY POINT
# --------------------------------------------------

if __name__ == "__main__":

    # Example RTU telemetry for testing this module.
    sample_telemetry = [
        {"instruments": {"FT": {"value": 1200}}},
        {"instruments": {"FT": {"value": 1450}}},
        {"instruments": {"FT": {"value": 980}}}
    ]

    total_flow = receive_wellsite_data(sample_telemetry)
    update_separator(total_flow)

    report = generate_cpf_report(total_flow)

    print("OILFIELD 001 - CPF PLC REPORT")
    print(report)
