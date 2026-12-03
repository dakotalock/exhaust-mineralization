#!/usr/bin/env python3
"""Screen an outdoor mineralization sidestream. All default inputs are illustrative."""
import csv
import itertools
import math
from pathlib import Path

R = 8.31446261815324  # J / mol / K
M_CO2 = 0.0440095  # kg / mol
J_PER_KWH = 3_600_000


def co2_per_ppm(temp_c=25.0, p_dry_pa=101325.0):
    """kg CO2 / actual cubic metre / ppm, with p_dry excluding water vapor."""
    temp_k = temp_c + 273.15
    if not (math.isfinite(temp_k) and math.isfinite(p_dry_pa)
            and temp_k > 0 and p_dry_pa > 0):
        raise ValueError("Need finite positive absolute temperature and dry pressure.")
    return M_CO2 * p_dry_pa / (R * temp_k) * 1e-6


def screen(gross_ppm, baseline_equiv_ppm, nonfan_equiv_ppm, pressure_pa,
           efficiency, power_kg_kwh, temp_c=25.0, p_dry_pa=101325.0):
    """All ppm terms are mass per treated gas volume in the same dry-gas reference."""
    nonnegative = (gross_ppm, baseline_equiv_ppm, nonfan_equiv_ppm,
                   pressure_pa, power_kg_kwh)
    if not (all(math.isfinite(v) and v >= 0 for v in nonnegative)
            and 0 < efficiency <= 1 and power_kg_kwh > 0):
        raise ValueError("Need nonnegative inputs, positive grid intensity and 0 < efficiency <= 1.")
    kg_ppm = co2_per_ppm(temp_c, p_dry_pa)
    fan_kg_m3 = pressure_pa * power_kg_kwh / (efficiency * J_PER_KWH)
    pre_fan_kg_m3 = (gross_ppm - baseline_equiv_ppm - nonfan_equiv_ppm) * kg_ppm
    return {
        "fan_equiv_ppm": fan_kg_m3 / kg_ppm,
        "gross_break_even_ppm": baseline_equiv_ppm + nonfan_equiv_ppm + fan_kg_m3 / kg_ppm,
        "net_kg_per_1000m3": 1e3 * (pre_fan_kg_m3 - fan_kg_m3),
        "signed_pressure_budget_pa": pre_fan_kg_m3 * efficiency * J_PER_KWH / power_kg_kwh,
    }


def recoverable_fraction(gross_ppm, feed_ppm):
    if not 0 <= gross_ppm <= feed_ppm or feed_ppm <= 0:
        raise ValueError("Feed ppm must be positive and gross uptake within feed.")
    return gross_ppm / feed_ppm


def write_scenarios(path):
    with Path(path).open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["status", "feed_ppm", "gross_uptake_ppm_equiv",
                    "gross_capture_fraction", "passive_baseline_ppm_equiv",
                    "nonfan_emissions_ppm_equiv", "pressure_pa", "fan_efficiency",
                    "electricity_kg_co2e_kwh", "reference_temperature_c",
                    "reference_dry_pressure_pa", "fan_emissions_ppm_equiv",
                    "gross_break_even_ppm_equiv", "net_kg_co2e_per_1000m3",
                    "signed_pressure_budget_pa"])
        for feed, fraction, baseline, nonfan, pressure, grid in itertools.product(
            (420, 850, 1000), (0.02, 0.05, 0.10, 0.20), (0, 20, 50), (0, 10),
            (25, 50, 100, 200), (0.05, 0.4, 0.8)
        ):
            gross = feed * fraction
            s = screen(gross, baseline, nonfan, pressure, 0.55, grid)
            w.writerow(["synthetic", feed, f"{gross:.4f}",
                        f"{recoverable_fraction(gross, feed):.4f}", baseline, nonfan,
                        pressure, 0.55, grid, 25, 101325,
                        *(f"{v:.8f}" for v in s.values())])


if __name__ == "__main__":
    write_scenarios(Path(__file__).with_name("scenarios.csv"))
