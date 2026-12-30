import unittest

from control.pid_controller import PIDController


class TestPIDController(unittest.TestCase):
    def test_proportional_output(self):
        pid = PIDController(kp=0.5, output_min=-10, output_max=10)
        self.assertAlmostEqual(pid.update(4.0, 0.1), 2.0)

    def test_output_is_clamped(self):
        pid = PIDController(kp=10, output_min=-1, output_max=1)
        self.assertEqual(pid.update(5.0, 0.1), 1.0)

    def test_derivative_is_zero_on_first_sample(self):
        pid = PIDController(kp=0, kd=1, output_min=-100, output_max=100)
        self.assertEqual(pid.update(3.0, 0.1), 0.0)

    def test_non_positive_dt_rejected(self):
        pid = PIDController(kp=1)
        with self.assertRaises(ValueError):
            pid.update(1.0, 0.0)


if __name__ == "__main__":
    unittest.main()
