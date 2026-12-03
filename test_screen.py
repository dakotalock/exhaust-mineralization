import tempfile
import unittest
from pathlib import Path
from screen import co2_per_ppm, screen, write_scenarios, recoverable_fraction


class ScreenTests(unittest.TestCase):
    def test_molar_volume_reference(self):
        self.assertAlmostEqual(co2_per_ppm() * 1e6, 1.80, places=2)

    def test_pressure_round_trip(self):
        for g in (0.05, 0.4, 0.8):
            for eta in (0.2, 0.55, 1.0):
                args = (80, 20, 10)
                s = screen(*args, 0, eta, g)
                p = s["signed_pressure_budget_pa"]
                self.assertAlmostEqual(screen(*args, p, eta, g)["net_kg_per_1000m3"], 0)
                self.assertLess(screen(*args, p + 1, eta, g)["net_kg_per_1000m3"], 0)

    def test_example_and_impossible_scenario(self):
        self.assertAlmostEqual(screen(50, 20, 10, 50, 0.55, 0.4)["net_kg_per_1000m3"],
                               0.0259, places=4)
        self.assertLess(screen(10, 20, 0, 0, 0.55, 0.4)["signed_pressure_budget_pa"], 0)
        with self.assertRaises(ValueError):
            recoverable_fraction(501, 500)

    def test_grid_reproducible(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "scenarios.csv"
            write_scenarios(path)
            self.assertEqual(path.read_bytes(), Path("scenarios.csv").read_bytes())
            self.assertEqual(len(path.read_text().splitlines()), 865)


if __name__ == "__main__":
    unittest.main()
