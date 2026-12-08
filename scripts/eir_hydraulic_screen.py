#!/usr/bin/env python3
"""Parametric seawater intake hydraulic screening; not a marine FEED design."""
import argparse, json, math
from pathlib import Path

RHO = 1025.0
G = 9.80665
MU = 1.08e-3


def friction_factor(reynolds, relative_roughness):
    if reynolds <= 0:
        return 0.0
    if reynolds < 2300:
        return 64.0 / reynolds
    # Swamee-Jain explicit approximation to Colebrook-White.
    return 0.25 / (math.log10(relative_roughness / 3.7 + 5.74 / reynolds**0.9) ** 2)


def calculate(case):
    q_product = case["product_m3_day"] / 86400.0
    recovery = case["recovery_fraction"]
    q_feed = q_product / recovery
    branches = case["intake_branches"]
    diameter = case["branch_diameter_m"]
    area = math.pi * diameter**2 / 4
    q_branch = q_feed / branches
    velocity = q_branch / area
    reynolds = RHO * velocity * diameter / MU
    roughness = case.get("absolute_roughness_m", 0.00015)
    f = friction_factor(reynolds, roughness / diameter)
    dynamic_head = velocity**2 / (2 * G)
    hf = f * (case["branch_length_m"] / diameter) * dynamic_head
    hm = case["minor_loss_coefficient_total"] * dynamic_head
    total_head = case["static_head_m"] + hf + hm
    eta = case["pump_efficiency"]
    power_kw = RHO * G * q_feed * total_head / eta / 1000
    # Single branch unavailable; preserve total flow over remaining branches.
    q_branch_n1 = q_feed / (branches - 1) if branches > 1 else None
    v_n1 = q_branch_n1 / area if q_branch_n1 else None
    return {
        "product_m3_day": case["product_m3_day"],
        "feed_m3_s": q_feed,
        "brine_m3_s": q_feed - q_product,
        "branches": branches,
        "branch_flow_m3_s": q_branch,
        "branch_velocity_m_s": velocity,
        "reynolds": reynolds,
        "darcy_friction_factor": f,
        "friction_head_m": hf,
        "minor_loss_head_m": hm,
        "total_head_m": total_head,
        "pump_electric_power_kw": power_kw,
        "n1_branch_flow_m3_s": q_branch_n1,
        "n1_branch_velocity_m_s": v_n1,
        "n1_velocity_increase_percent": ((v_n1 / velocity - 1) * 100) if v_n1 else None,
        "warning": "Screening only; validate NPSH, surge, wave, ecological and site conditions."
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="technical/engineering/eir_hydraulic_reference.json")
    args = parser.parse_args()
    model = json.loads(Path(args.input).read_text(encoding="utf-8"))
    print(json.dumps(calculate(model["reference_case"]), indent=2))


if __name__ == "__main__":
    main()
