#!/usr/bin/env python3
"""Hydrostatic tank screening only; not structural design."""
import argparse, json
from pathlib import Path


def tank_result(tank, density=1000.0, gravity=9.81):
    volume = tank["length_m"] * tank["width_m"] * tank["water_depth_m"]
    mass = volume * density
    weight_kn = mass * gravity / 1000
    bottom_pressure_kpa = density * gravity * tank["water_depth_m"] / 1000
    wall_force_kn_per_m = density * gravity * tank["water_depth_m"]**2 / 2 / 1000
    return {
        "name": tank["name"], "gross_volume_m3": volume,
        "water_mass_t": mass / 1000, "water_weight_kn": weight_kn,
        "bottom_pressure_kpa": bottom_pressure_kpa,
        "triangular_wall_resultant_kn_per_m": wall_force_kn_per_m,
        "warning": "Excludes tank self-weight, roof, soil, seismic, wind, uplift, crack control and code load combinations."
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="technical/engineering/eir_structural_reference.json")
    args = parser.parse_args()
    model = json.loads(Path(args.input).read_text(encoding="utf-8"))
    results = [tank_result(t, model["water_density_kg_m3"], model["gravity_m_s2"])
               for t in model["reference_tanks"]]
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
