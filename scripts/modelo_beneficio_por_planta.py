#!/usr/bin/env python3
"""Modelo financiero simplificado por planta — ESPAÑA 2045.
Supuestos HIPOTÉTICOS, claramente etiquetados. Sirve como esqueleto para G3.
Ejecutar: py modelo_beneficio_por_planta.py
"""

import argparse


def costo_beneficio_planta(
    tipo: str,
    capacidad_unidad: float,   # unidades/año (ej. t/año, m³/año, kg/año, MW)
    capex_por_unidad: float,   # €/unidad de capacidad instalada
    opex_anual_por_unidad: float,  # €/unidad/año
    precio_venta_por_unidad: float,  # €/unidad vendida
    utilizacion: float,        # fracción 0-1
    vida_util_anos: int,
    wacc: float,               # tasa de descuento
    camiones_por_anio: int,    # para beneficio por camión
):
    """Devuelve dict con métricas de una planta."""

    produccion_anual = capacidad_unidad * utilizacion
    ingresos_anuales = produccion_anual * precio_venta_por_unidad
    opex_anual = capacidad_unidad * opex_anual_por_unidad
    capex_inicial = capacidad_unidad * capex_por_unidad

    beneficio_anual_bruto = ingresos_anuales - opex_anual

    # VAN simplificado (flujos constantes)
    van = -capex_inicial + sum(
        beneficio_anual_bruto / (1 + wacc) ** t for t in range(1, vida_util_anos + 1)
    )

    # TIR aproximada por bisección
    def npv(r):
        return -capex_inicial + sum(
            beneficio_anual_bruto / (1 + r) ** t for t in range(1, vida_util_anos + 1)
        )

    lo, hi = 0.0, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if npv(mid) > 0:
            lo = mid
        else:
            hi = mid
    tir = (lo + hi) / 2

    # Punto de equilibrio (años para recuperar CAPEX)
    if beneficio_anual_bruto > 0:
        payback_anos = capex_inicial / beneficio_anual_bruto
    else:
        payback_anos = float("inf")

    # Beneficio por camión/paquete de recurso
    if camiones_por_anio > 0:
        beneficio_por_camion = beneficio_anual_bruto / camiones_por_anio
        ingresos_por_camion = ingresos_anuales / camiones_por_anio
    else:
        beneficio_por_camion = 0.0
        ingresos_por_camion = 0.0

    return {
        "tipo": tipo,
        "capacidad_unidad": capacidad_unidad,
        "produccion_anual": produccion_anual,
        "ingresos_anuales": ingresos_anuales,
        "opex_anual": opex_anual,
        "beneficio_anual_bruto": beneficio_anual_bruto,
        "capex_inicial": capex_inicial,
        "van": van,
        "tir": tir,
        "payback_anos": payback_anos,
        "ingresos_por_camion": ingresos_por_camion,
        "beneficio_por_camion": beneficio_por_camion,
        "vida_util_anos": vida_util_anos,
        "wacc": wacc,
        "utilizacion": utilizacion,
    }


def plan_escalado(
    plantas: list[dict],
    capital_inicial: float,
    anos: int = 10,
    reinversion_frac: float = 0.8,  # fracción del beneficio reinvertida
):
    """Simula escalado anual: benefico de plantas existentes -> nuevas plantas."""
    estado = {
        "capital_disponible": capital_inicial,
        "plantas_activas": [],  # lista de dict con año de inicio y tipo
        "flujo_anual": [],
    }

    for ano in range(1, anos + 1):
        # Beneficio generado por plantas activas este año
        beneficio_total = 0.0
        for p in estado["plantas_activas"]:
            if ano >= p["ano_inicio"]:
                beneficio_total += p["metrica"]["beneficio_anual_bruto"]

        # Reinvertir fracción del beneficio
        reinversion = beneficio_total * reinversion_frac
        estado["capital_disponible"] += reinversion

        # Crear nuevas plantas mientras haya capital
        nuevas = []
        for p in plantas:
            costo = p["capex_inicial"]
            while estado["capital_disponible"] >= costo and len(nuevas) < 3:
                estado["capital_disponible"] -= costo
                nuevas.append(
                    {"tipo": p["tipo"], "ano_inicio": ano, "metrica": p}
                )
        estado["plantas_activas"].extend(nuevas)

        estado["flujo_anual"].append(
            {
                "ano": ano,
                "plantas_activas": len(
                    [p for p in estado["plantas_activas"] if p["ano_inicio"] <= ano]
                ),
                "beneficio_anual": beneficio_total,
                "reinversion": reinversion,
                "capital_disponible": estado["capital_disponible"],
                "nuevas_plantas": len(nuevas),
            }
        )

    return estado


def main():
    parser = argparse.ArgumentParser(description="Modelo beneficio por planta (hipotético)")
    parser.add_argument("--capital-inicial", type=float, default=20_000_000,
                        help="Capital inicial en € (default: 20 M€)")
    parser.add_argument("--anos", type=int, default=10,
                        help="Horizonte de años (default: 10)")
    parser.add_argument("--reinversion", type=float, default=0.8,
                        help="Fracción de beneficio reinvertida (default: 0.8)")
    args = parser.parse_args()

    print("=" * 90)
    print("MODELO FINANCIERO POR PLANTA — ESPAÑA 2045 (SUPUESTOS HIPOTÉTICOS)")
    print("=" * 90)
    print("ADVERTENCIA: Todos los valores son supuestos ilustrativos, no datos reales.")
    print("No usar para decisiones de inversión sin modelo bottom-up validado (puerta G3).\n")

    # Definición de plantas tipo (supuestos ilustrativos)
    plantas_tipo = [
        costo_beneficio_planta(
            tipo="01 Electrolisis H2 (100 MW)",
            capacidad_unidad=100_000,  # kg/año (100 MW ~ 18 t/día * 365)
            capex_por_unidad=4.0,      # €/kg capacidad (4 M€/MW)
            opex_anual_por_unidad=0.8, # €/kg/año
            precio_venta_por_unidad=6.0,  # €/kg H₂ verde
            utilizacion=0.65,
            vida_util_anos=20,
            wacc=0.08,
            camiones_por_anio=260,     # 1 camión/día laboral
        ),
        costo_beneficio_planta(
            tipo="02 Desalación SWRO (20.000 m³/d)",
            capacidad_unidad=7_300_000,  # m³/año
            capex_por_unidad=0.8,        # €/m³ capacidad
            opex_anual_por_unidad=0.35,  # €/m³/año
            precio_venta_por_unidad=1.10, # €/m³
            utilizacion=0.85,
            vida_util_anos=25,
            wacc=0.07,
            camiones_por_anio=0,  # no aplica (tubería)
        ),
        costo_beneficio_planta(
            tipo="33 Bompeo reversible (50.000 m³ / 200 m)",
            capacidad_unidad=21_260_000,  # kWh/año (aprox. 21,3 MWh/día * 365)
            capex_por_unidad=0.15,        # €/kWh capacidad anual
            opex_anual_por_unidad=0.02,   # €/kWh/año
            precio_venta_por_unidad=0.10, # €/kWh (arbitraje)
            utilizacion=0.50,
            vida_util_anos=40,
            wacc=0.06,
            camiones_por_anio=0,
        ),
        costo_beneficio_planta(
            tipo="06 Microred BESS (20 MW / 80 MWh)",
            capacidad_unidad=29_200_000,  # kWh/año (80 MWh * 365)
            capex_por_unidad=0.25,        # €/kWh capacidad
            opex_anual_por_unidad=0.015,  # €/kWh/año
            precio_venta_por_unidad=0.12, # €/kWh (servicios de red)
            utilizacion=0.30,
            vida_util_anos=15,
            wacc=0.09,
            camiones_por_anio=0,
        ),
        costo_beneficio_planta(
            tipo="29 Almacenamiento tampon H2 (10 t)",
            capacidad_unidad=3_650_000,  # kg/año (10 t * 365)
            capex_por_unidad=1.5,        # €/kg capacidad
            opex_anual_por_unidad=0.10,  # €/kg/año
            precio_venta_por_unidad=1.00, # €/kg (margen de logística)
            utilizacion=0.70,
            vida_util_anos=25,
            wacc=0.07,
            camiones_por_anio=365,       # 1 camión/día
        ),
    ]

    print(f"{'Planta':<42} {'CAPEX':>12} {'Ingresos/año':>14} {'OPEX/año':>12} {'Beneficio/año':>14} {'VAN':>12} {'TIR':>8} {'Payback (años)':>14} {'Benef./camión':>14}")
    print("-" * 150)
    for p in plantas_tipo:
        print(
            f"{p['tipo']:<42} "
            f"{p['capex_inicial']:>12,.0f} "
            f"{p['ingresos_anuales']:>14,.0f} "
            f"{p['opex_anual']:>12,.0f} "
            f"{p['beneficio_anual_bruto']:>14,.0f} "
            f"{p['van']:>12,.0f} "
            f"{p['tir']*100:>7.1f}% "
            f"{p['payback_anos']:>14.1f} "
            f"{p['beneficio_por_camion']:>14,.0f}"
        )

    print("\n" + "=" * 90)
    print(f"PLAN DE ESCALADO — Capital inicial: {args.capital_inicial:,.0f} € | "
          f"Reinversión: {args.reinversion*100:.0f}% | Horizonte: {args.anos} años")
    print("=" * 90)

    estado = plan_escalado(
        plantas_tipo,
        capital_inicial=args.capital_inicial,
        anos=args.anos,
        reinversion_frac=args.reinversion,
    )

    print(f"\n{'Año':>4} {'Plantas activas':>16} {'Beneficio/año':>16} {'Reinversión':>14} {'Capital disponible':>18} {'Nuevas plantas':>14}")
    print("-" * 90)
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
    print(f"Plantas activas al final del año {args.anos}: "
          f"{estado['flujo_anual'][-1]['plantas_activas']}")
    print(f"Capital disponible final: {estado['flujo_anual'][-1]['capital_disponible']:,.0f} €")

    # Resumen por tipo de planta activo al final
    print("\n" + "=" * 90)
    print("RESUMEN POR TIPO DE PLANTA (beneficio anual al final del horizonte)")
    print("=" * 90)
    por_tipo = {}
    for p in estado["plantas_activas"]:
        if p["ano_inicio"] <= args.anos:
            t = p["tipo"]
            if t not in por_tipo:
                por_tipo[t] = {"count": 0, "beneficio_anual": 0.0}
            por_tipo[t]["count"] += 1
            por_tipo[t]["beneficio_anual"] += p["metrica"]["beneficio_anual_bruto"]

    print(f"{'Tipo de planta':<42} {'Nº plantas':>12} {'Beneficio anual total':>20}")
    print("-" * 80)
    for t, d in sorted(por_tipo.items()):
        print(f"{t:<42} {d['count']:>12} {d['beneficio_anual']:>20,.0f} €")

    print("\n" + "=" * 90)
    print("NOTAS Y ADVERTENCIAS")
    print("=" * 90)
    print("- Todos los valores de coste, precio y utilización son supuestos ilustrativos.")
    print("- No incluyen impuestos, financiación de deuda, pasivos contingentes ni inflación.")
    print("- El punto de equilibrio asume beneficio operativo positivo constante.")
    print("- El escalado asume reinversión inmediata y disponibilidad de emplazamiento (pendiente GIS-01).")
    print("- 'Beneficio por camión' solo aplica a plantas con transporte por carretera.")
    print("- Para decisiones reales, completar modelo bottom-up validado (puerta G3).")


if __name__ == "__main__":
    main()
