
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scada.historian import record_telemetry, read_history


class TestHistorian(unittest.TestCase):

    def test_historian_stores_telemetry(self):

        sample_data = [
            {
                "timestamp": "2027-01-01T10:00:00+00:00",
                "well_id": "WELL-001",
                "rtu_id": "RTU-001",
                "status": "RUNNING",
                "instruments": {
                    "PT": {"value": 85.0},
                    "TT": {"value": 72.0},
                    "FT": {"value": 1200.0},
                    "ZT": {"value": 65.0}
                }
            }
        ]

        with tempfile.TemporaryDirectory() as temp_dir:

            test_file = Path(temp_dir) / "historian.csv"

            with patch("scada.historian.HISTORY_FILE", test_file):
                with patch("scada.historian.DATA_DIRECTORY", Path(temp_dir)):

                    saved = record_telemetry(sample_data)
                    records = read_history()

            self.assertEqual(saved, 1)
            self.assertEqual(len(records), 1)
            self.assertEqual(records[0]["well_id"], "WELL-001")
            self.assertEqual(records[0]["pressure_bar"], "85.0")


if __name__ == "__main__":
    unittest.main()
