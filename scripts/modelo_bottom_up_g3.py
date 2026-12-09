#!/usr/bin/env python3
"""Modelo financiero bottom-up G3 — ESPAÑA 2045.

Lee `technical/plants/plant-data.json` y genera:
- Métricas por planta: CAPEX, OPEX, ingresos, beneficio, VAN, TIR, payback
- Plan de escalado anual con reinversión del beneficio
- Flujos de caja agregados por año

ADVERTENCIA: Todos los valores provienen de plant-data.json, marcado como
'illustrative' o 'pending'. Son supuestos, no datos reales. No usar para
decisiones de inversión sin modelo bottom-up validado (puerta G3).
"""

import argparse
import json
from pathlib import Path

import sys

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "technical/plants/plant-data.json"


def load_data(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def planta_metricas(p):
    """Calcula métricas financieras de una planta a partir de sus datos."""
    tipo = p["name"]
    vida = p.get("life_years") or 20
    wacc = p.get("wacc") or 0.08
    utilizacion = p.get("utilization") or 0.5

    # Determinar unidades de producción y precio
    if "production_kg_per_year" in p and p["production_kg_per_year"]:
        produccion_anual = p["production_kg_per_year"]
        precio = p.get("price_eur_per_kg") or 0
        unidad = "kg"
    elif "production_m3_per_year" in p and p["production_m3_per_year"]:
        produccion_anual = p["production_m3_per_year"]
        precio = p.get("price_eur_per_m3") or 0
        unidad = "m3"
    elif "production_mwh_per_year" in p and p["production_mwh_per_year"]:
        produccion_anual = p["production_mwh_per_year"]
        precio = p.get("price_eur_per_mwh") or 0
        unidad = "MWh"
    elif "production_t_per_year" in p and p["production_t_per_year"]:
        produccion_anual = p["production_t_per_year"]
        precio = p.get("price_eur_per_t") or 0
        unidad = "t"
    else:
        produccion_anual = 0
        precio = 0
        unidad = "unidad"

    # CAPEX
    if "capex_inicial" in p:
        capex_inicial = p["capex_inicial"]
    elif "capex_eur_per_mw" in p and p.get("capacity_mw"):
        capex_inicial = p["capex_eur_per_mw"] * p["capacity_mw"]
    elif "capex_eur_per_m3_per_hour" in p and p.get("capacity_m3_per_hour"):
        capex_inicial = p["capex_eur_per_m3_per_hour"] * p["capacity_m3_per_hour"]
    elif "capex_eur_per_mwh" in p and p.get("capacity_mwh"):
        capex_inicial = p["capex_eur_per_mwh"] * p["capacity_mwh"]
    elif "capex_eur_per_kg_day" in p and p.get("capacity_kg_per_day"):
        capex_inicial = p["capex_eur_per_kg_day"] * p["capacity_kg_per_day"]
    elif "capex_eur_per_kg" in p and p.get("storage_capacity_kg"):
        capex_inicial = p["capex_eur_per_kg"] * p["storage_capacity_kg"]
    elif "capex_eur_per_m3" in p and p.get("volume_m3"):
        capex_inicial = p["capex_eur_per_m3"] * p["volume_m3"]
    else:
        capex_inicial = 0

    # OPEX anual
    if "opex_eur_per_year_per_mw" in p and p.get("capacity_mw"):
        opex_anual = p["opex_eur_per_year_per_mw"] * p["capacity_mw"]
    elif "opex_eur_per_year_per_m3_per_hour" in p and p.get("capacity_m3_per_hour"):
        opex_anual = p["opex_eur_per_year_per_m3_per_hour"] * p["capacity_m3_per_hour"]
    elif "opex_eur_per_year_per_mwh" in p and p.get("capacity_mwh"):
        opex_anual = p["opex_eur_per_year_per_mwh"] * p["capacity_mwh"]
    elif "opex_eur_per_year_per_kg_day" in p and p.get("capacity_kg_per_day"):
        opex_anual = p["opex_eur_per_year_per_kg_day"] * p["capacity_kg_per_day"]
    elif "opex_eur_per_year_per_kg" in p and p.get("storage_capacity_kg"):
        opex_anual = p["opex_eur_per_year_per_kg"] * p["storage_capacity_kg"]
    elif "opex_eur_per_year_per_m3" in p and p.get("volume_m3"):
        opex_anual = p["opex_eur_per_year_per_m3"] * p["volume_m3"]
    else:
        opex_anual = 0

    # Ingresos anuales
    ingresos_anuales = produccion_anual * precio * utilizacion

    # Beneficio anual bruto
    beneficio_anual_bruto = ingresos_anuales - opex_anual

    # VAN (flujos constantes)
    van = -capex_inicial + sum(
        beneficio_anual_bruto / (1 + wacc) ** t for t in range(1, vida + 1)
    )

    # TIR por bisección
    def npv(r):
        return -capex_inicial + sum(
            beneficio_anual_bruto / (1 + r) ** t for t in range(1, vida + 1)
        )

    lo, hi = 0.0, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if npv(mid) > 0:
            lo = mid
        else:
            hi = mid
    tir = (lo + hi) / 2

    # Payback
    if beneficio_anual_bruto > 0:
        payback_anos = capex_inicial / beneficio_anual_bruto
    else:
        payback_anos = float("inf")

    return {
        "id": p["id"],
        "name": p["name"],
        "category": p["category"],
        "unidad": unidad,
        "produccion_anual": produccion_anual,
        "precio": precio,
        "utilizacion": utilizacion,
        "capex_inicial": capex_inicial,
        "opex_anual": opex_anual,
        "ingresos_anuales": ingresos_anuales,
        "beneficio_anual_bruto": beneficio_anual_bruto,
        "van": van,
        "tir": tir,
        "payback_anos": payback_anos,
        "vida_util_anos": vida,
        "wacc": wacc,
        "data_quality": p.get("data_quality", "pending"),
    }


def plan_escalado(plantas, capital_inicial, anos=10, reinversion_frac=0.8):
    """Simula escalado anual: beneficio de plantas existentes -> nuevas plantas."""
    estado = {
        "capital_disponible": capital_inicial,
        "plantas_activas": [],
        "flujo_anual": [],
    }

    for ano in range(1, anos + 1):
        # Beneficio de plantas activas este año
        beneficio_total = 0.0
        plantas_activas_count = 0
        for p in estado["plantas_activas"]:
            if ano >= p["ano_inicio"]:
                beneficio_total += p["metrica"]["beneficio_anual_bruto"]
                plantas_activas_count += 1

        # Reinvertir fracción del beneficio
        reinversion = beneficio_total * reinversion_frac
        estado["capital_disponible"] += reinversion

        # Crear nuevas plantas mientras haya capital (máximo 3 por año)
        nuevas = []
        for p in plantas:
            costo = p["capex_inicial"]
            while estado["capital_disponible"] >= costo and len(nuevas) < 3:
                estado["capital_disponible"] -= costo
                nuevas.append(
                    {"tipo": p["name"], "ano_inicio": ano, "metrica": p}
                )
        estado["plantas_activas"].extend(nuevas)

        estado["flujo_anual"].append(
            {
                "ano": ano,
                "plantas_activas": plantas_activas_count + len(nuevas),
                "beneficio_anual": beneficio_total,
                "reinversion": reinversion,
                "capital_disponible": estado["capital_disponible"],
                "nuevas_plantas": len(nuevas),
            }
        )

    return estado


def main():
    parser = argparse.ArgumentParser(description="Modelo bottom-up G3 ESPAÑA 2045")
    parser.add_argument("--capital-inicial", type=float, default=20_000_000,
                        help="Capital inicial en €")
    parser.add_argument("--anos", type=int, default=10,
                        help="Horizonte de años")
    parser.add_argument("--reinversion", type=float, default=0.8,
                        help="Fracción de beneficio reinvertida")
    parser.add_argument("--solo-plantas", action="store_true",
                        help="Solo mostrar métricas por planta, sin escalado")
    args = parser.parse_args()

    data = load_data(DATA_PATH)
    plantas = data["plants"]

    print("=" * 100)
    print("MODELO BOTTOM-UP G3 — ESPAÑA 2045 (SUPUESTOS ILUSTRATIVOS)")
    print("=" * 100)
    print(f"Fuente: {DATA_PATH}")
    print(f"Procedencia: {data.get('provenance', 'no especificada')}")
    print(f"Nota: {data.get('note', '')}\n")

    # Métricas por planta
    metricas = [planta_metricas(p) for p in plantas]

    print(f"{'ID':<4} {'Planta':<42} {'Calidad':<14} {'CAPEX':>12} {'Ingresos/año':>14} {'OPEX/año':>12} {'Beneficio/año':>14} {'VAN':>12} {'TIR':>7} {'Payback':>9}")
    print("-" * 130)
    for m in metricas:
        calidad = m["data_quality"]
        print(
            f"{m['id']:<4} {m['name']:<42} {calidad:<14} "
            f"{m['capex_inicial']:>12,.0f} {m['ingresos_anuales']:>14,.0f} "
            f"{m['opex_anual']:>12,.0f} {m['beneficio_anual_bruto']:>14,.0f} "
            f"{m['van']:>12,.0f} {m['tir']*100:>6.1f}% "
            f"{m['payback_anos'] if m['payback_anos'] != float('inf') else 'inf':>9}"
        )

    # Resumen agregado
    total_capex = sum(m["capex_inicial"] for m in metricas)
    total_opex = sum(m["opex_anual"] for m in metricas)
    total_ingresos = sum(m["ingresos_anuales"] for m in metricas)
    total_beneficio = sum(m["beneficio_anual_bruto"] for m in metricas)

    print("\n" + "=" * 100)
    print("RESUMEN AGREGADO (18 plantas, valores ilustrativos del JSON)")
    print("=" * 100)
    print(f"CAPEX total:           {total_capex:>15,.0f} €")
    print(f"OPEX anual total:      {total_opex:>15,.0f} €/año")
    print(f"Ingresos anuales:      {total_ingresos:>15,.0f} €/año")
    print(f"Beneficio anual bruto: {total_beneficio:>15,.0f} €/año")
    print(f"Plantas con datos illustrative: {sum(1 for m in metricas if m['data_quality'] == 'illustrative')}")
    print(f"Plantas con datos pending:      {sum(1 for m in metricas if m['data_quality'] == 'pending')}")

    # Plan de escalado (solo plantas con datos illustrative y beneficio > 0)
    plantas_escalables = [m for m in metricas if m["data_quality"] == "illustrative" and m["beneficio_anual_bruto"] > 0]

    print("\n" + "=" * 100)
    print(f"PLAN DE ESCALADO — Capital inicial: {args.capital_inicial:,.0f} € | "
          f"Reinversión: {args.reinversion*100:.0f}% | Horizonte: {args.anos} años")
    print("=" * 100)

    estado = plan_escalado(plantas_escalables, args.capital_inicial, args.anos, args.reinversion)

    print(f"\n{'Año':>4} {'Plantas activas':>16} {'Beneficio/año':>16} {'Reinversión':>14} {'Capital disponible':>18} {'Nuevas plantas':>14}")
    print("-" * 100)
    primer_equilibrio = None
    for f in estado["flujo_anual"]:
        print(
            f"{f['ano']:>4} {f['plantas_activas']:>16} "
            f"{f['beneficio_anual']:>16,.0f} {f['reinversion']:>14,.0f} "
            f"{f['capital_disponible']:>18,.0f} {f['nuevas_plantas']:>14}"
        )
        if primer_equilibrio is None and f["beneficio_anual"] > 0:
            primer_equilibrio = f["ano"]

    print(f"\nPrimer punto de equilibrio (beneficio anual > 0): año {primer_equilibrio}")
    print(f"Plantas activas al final del año {args.anos}: {estado['flujo_anual'][-1]['plantas_activas']}")
    print(f"Capital disponible final: {estado['flujo_anual'][-1]['capital_disponible']:,.0f} €")

    print("\n" + "=" * 100)
    print("ADVERTENCIAS")
    print("=" * 100)
    print("- Todos los valores provienen de plant-data.json, marcado como illustrative o pending.")
    print("- No son datos de planta real ni cotizaciones EPC.")
    print("- No incluyen impuestos, financiación de deuda, pasivos contingentes ni inflación.")
    print("- Para decisiones reales, completar modelo bottom-up validado con datos reales (puerta G3).")


if __name__ == "__main__":
    main()
