
"""
OILFIELD 001 - Integrated Oilfield Simulation

Connects:
    3 Simulated Oil Wells
        |
    3 Remote Terminal Units
        |
    CPF PLC
        |
    Production Report

Educational simulation only.
"""

import time
import json

from controllers.rtu_simulator import (
    RTUS,
    collect_rtu_data
)

from controllers.cpf_plc_simulator import (
    receive_wellsite_data,
    update_separator,
    generate_cpf_report
)


def run_oilfield():

    print("=" * 65)
    print("OILFIELD 001 - INTEGRATED OILFIELD SIMULATION")
    print("=" * 65)

    cycle = 1

    try:
        while True:

            print(f"\n\nSIMULATION CYCLE: {cycle}")
            print("-" * 65)

            # STEP 1: Collect data from all remote wellsites.
            telemetry_batch = []

            for rtu_id, well_id in RTUS.items():

                telemetry = collect_rtu_data(
                    rtu_id,
                    well_id
                )

                telemetry_batch.append(telemetry)

                print(
                    f"{rtu_id} | "
                    f"{well_id} | "
                    f"Flow: "
                    f"{telemetry['instruments']['FT']['value']} "
                    f"units/hour"
                )

            # STEP 2: Send collected data to the CPF PLC.
            total_flow = receive_wellsite_data(
                telemetry_batch
            )

            # STEP 3: Update the separator simulation.
            update_separator(total_flow)

            # STEP 4: Generate the CPF report.
            cpf_report = generate_cpf_report(total_flow)

            print("\nCPF PLC REPORT:")
            print(json.dumps(cpf_report, indent=4))

            cycle += 1
            time.sleep(3)

    except KeyboardInterrupt:
        print("\nOilfield simulation stopped.")


if __name__ == "__main__":
    run_oilfield()
