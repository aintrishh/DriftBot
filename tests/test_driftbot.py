
import unittest

from driftbot import (
    calculate_aerodynamics,
    calculate_aerodynamic_power
)


class TestDriftBot(unittest.TestCase):

    def test_zero_speed(self):
        result = calculate_aerodynamics(
            0, 2.2, 0.30, -0.10
        )

        self.assertEqual(result["drag_force"], 0)
        self.assertEqual(result["lift_force"], 0)

    def test_drag_calculation(self):
        result = calculate_aerodynamics(
            20, 2.2, 0.30, -0.10
        )

        self.assertAlmostEqual(
            result["drag_force"], 161.7
        )

    def test_downforce_calculation(self):
        result = calculate_aerodynamics(
            20, 2.2, 0.30, -0.10
        )

        self.assertAlmostEqual(
            result["downforce"], 53.9
        )

    def test_invalid_speed(self):
        with self.assertRaises(ValueError):
            calculate_aerodynamics(
                -20, 2.2, 0.30, -0.10
            )

    def test_aerodynamic_power(self):
        power = calculate_aerodynamic_power(
            100, 20
        )

        self.assertEqual(power, 2000)


if __name__ == "__main__":
    unittest.main()
