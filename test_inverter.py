import unittest
from simulate import SCENARIOS, simulate, evaluate, mos_current

class InverterTest(unittest.TestCase):
    def test_cutoff(self):
        self.assertEqual(mos_current(0.2, 1, 0.35, 1), 0)

    def test_truth_table_and_timing(self):
        for name, (vdd, strength) in SCENARIOS.items():
            with self.subTest(scenario=name):
                result = evaluate(simulate(vdd, strength), vdd)
                self.assertTrue(result["logic_pass"])
                self.assertGreater(result["rise_10_90_ps"], 0)
                self.assertGreater(result["fall_90_10_ps"], 0)
                self.assertGreater(result["mean_delay_ps"], 0)

    def test_step_convergence(self):
        a = evaluate(simulate(step=.25e-12), 1.05)
        b = evaluate(simulate(step=.125e-12), 1.05)
        for key in ("tPHL_ps", "tPLH_ps", "rise_10_90_ps", "fall_90_10_ps"):
            self.assertLess(abs(a[key]-b[key]), .25)

if __name__ == "__main__":
    unittest.main()
