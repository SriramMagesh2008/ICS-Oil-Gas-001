
"""
Oilfield 001 - Simulation Tests

Tests the field, RTU and CPF PLC simulation components.
"""

import unittest

from simulation.field_simulator import WELLS
from controllers.rtu_simulator import RTUS, collect_rtu_data
from controllers.cpf_plc_simulator import (
    receive_wellsite_data,
    update_separator,
    generate_cpf_report,
)


class TestOilfieldSimulation(unittest.TestCase):

    def test_three_wells_exist(self):
        self.assertEqual(len(WELLS), 3)

    def test_three_rtus_exist(self):
        self.assertEqual(len(RTUS), 3)

    def test_rtu_collects_instrument_data(self):
        telemetry = collect_rtu_data("RTU-001", "WELL-001")

        self.assertIn("PT", telemetry["instruments"])
        self.assertIn("TT", telemetry["instruments"])
        self.assertIn("FT", telemetry["instruments"])
        self.assertIn("ZT", telemetry["instruments"])

    def test_cpf_calculates_total_flow(self):
        sample_data = [
            {"instruments": {"FT": {"value": 1200}}},
            {"instruments": {"FT": {"value": 1450}}},
            {"instruments": {"FT": {"value": 980}}},
        ]

        total = receive_wellsite_data(sample_data)

        self.assertEqual(total, 3630)

    def test_cpf_generates_report(self):
        report = generate_cpf_report(3630)

        self.assertEqual(
            report["controller"],
            "PLC-CPF-001"
        )

        self.assertEqual(
            report["incoming_total_flow"],
            3630
        )


if __name__ == "__main__":
    unittest.main()
