
"""
OILFIELD 001 - PROCESS HISTORIAN

Stores historical process measurements from
the simulated oilfield.

Uses CSV files for simple local data storage.
Educational simulation only.
"""

import csv
from pathlib import Path


# --------------------------------------------------
# HISTORIAN CONFIGURATION
# --------------------------------------------------

HISTORIAN_ID = "HIST-001"

DATA_DIRECTORY = Path("data")
HISTORY_FILE = DATA_DIRECTORY / "historian.csv"

FIELDS = [
    "timestamp",
    "well_id",
    "rtu_id",
    "status",
    "pressure_bar",
    "temperature_c",
    "flow_rate",
    "choke_position_percent"
]


# --------------------------------------------------
# INITIALIZE HISTORIAN
# --------------------------------------------------

def initialize_historian():

    DATA_DIRECTORY.mkdir(
        parents=True,
        exist_ok=True
    )

    if not HISTORY_FILE.exists():

        with HISTORY_FILE.open(
            mode="w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=FIELDS
            )

            writer.writeheader()


# --------------------------------------------------
# STORE PROCESS TELEMETRY
# --------------------------------------------------

def record_telemetry(telemetry_batch):

    initialize_historian()

    records_saved = 0

    with HISTORY_FILE.open(
        mode="a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=FIELDS
        )

        for telemetry in telemetry_batch:

            instruments = telemetry["instruments"]

            record = {
                "timestamp": telemetry["timestamp"],
                "well_id": telemetry["well_id"],
                "rtu_id": telemetry["rtu_id"],
                "status": telemetry["status"],
                "pressure_bar": instruments["PT"]["value"],
                "temperature_c": instruments["TT"]["value"],
                "flow_rate": instruments["FT"]["value"],
                "choke_position_percent": instruments["ZT"]["value"]
            }

            writer.writerow(record)
            records_saved += 1

    return records_saved


# --------------------------------------------------
# READ HISTORICAL DATA
# --------------------------------------------------

def read_history():

    initialize_historian()

    with HISTORY_FILE.open(
        mode="r",
        newline="",
        encoding="utf-8"
    ) as file:

        reader = csv.DictReader(file)

        return list(reader)


# --------------------------------------------------
# HISTORIAN SUMMARY
# --------------------------------------------------

def historian_summary():

    records = read_history()

    return {
        "historian_id": HISTORIAN_ID,
        "total_records": len(records),
        "storage_file": str(HISTORY_FILE)
    }


# --------------------------------------------------
# TEST ENTRY POINT
# --------------------------------------------------

if __name__ == "__main__":

    summary = historian_summary()

    print("OILFIELD 001 - HISTORIAN")
    print("=" * 45)
    print(summary)
