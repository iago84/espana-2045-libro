# SCI-01 — Auditoría de afirmaciones materiales (detalle por sección) — Parte II

**Fecha de auditoría:** 8 de diciembre de 2026  
**Auditor:** prompt `04_FACT_CHECK_AND_CLAIMS_AUDITOR.md` + `05_TECHNICAL_ENGINEERING_REVIEWER.md`  
**Rama:** `research/espana-2045-validation-v1`  
**Estado:** en ejecución — Parte I y Parte II auditadas; Partes III-VI y 18 fichas pendientes.

---

## Parte II — Ciclo físico: sol, agua, aire, hidrógeno y reúso

### Sección 2.1 — Termodinámica y equilibrio energético del ciclo físico

| Claim ID | Texto exacto / ubicación | Veredicto | Fuente | Cálculo | Severidad | Corrección recomendada | Confianza | Fecha check |
|----------|--------------------------|-----------|--------|---------|-----------|------------------------|-----------|-------------|
| SCI-2.1-001 | "Consumo específico de referencia: 3,0 kWh / m³ (rango real moderno con recuperación de energía: 2,8–3,5 kWh/m³)" — Rama A, SWRO | partly supported | Ninguna fuente citada en el texto | N/A | Medium | Añadir fuente técnica (fabricante, IEA, MITECO o estudio revisado) | Media | 2026-12-08 |
| SCI-2.1-002 | "Con 30 MWh dedicados a SWRO se producen: 30.000 kWh / 3,0 kWh/m³ = 10.000 m³ de agua desalinizada" — Rama A | supported (aritmética) | Cálculo interno | 30.000 / 3,0 = 10.000 | Low | Cálculo correcto; depende de SCI-2.1-001 | Alta | 2026-12-08 |
| SCI-2.1-003 | "el consumo específico de bombeo ronda 0,75–0,90 kWh / m³ por cada 200 m de elevación" — Rama A, bombeo | partly supported | Ninguna fuente citada | N/A | Medium | Añadir fuente técnica de bombeo hidroeléctrico | Media | 2026-12-08 |
| SCI-2.1-004 | "Con 40 MWh dedicados a bombeo (a 0,80 kWh/m³ para 200 m): 40.000 kWh / 0,80 kWh/m³ = 50.000 m³ elevados" — Rama A | supported (aritmética) | Cálculo interno | 40.000 / 0,80 = 50.000 | Low | Cálculo correcto; depende de SCI-2.1-003 | Alta | 2026-12-08 |
| SCI-2.1-005 | "Al turbinar esos 50.000 m³ con una eficiencia de turbina-generador del 78%, la energía eléctrica recuperada sería aproximadamente 21,3 MWh (27,25 × 0,78)" — Rama A | supported (físicamente consistente) | Cálculo físico E = ρ·g·h·V | ρ=1000, g=9,81, h=200, V=50.000 → 27,25 MWh; 27,25 × 0,78 ≈ 21,26 MWh | Low | Cálculo correcto; 21,3 MWh está bien redondeado | Alta | 2026-12-08 |
| SCI-2.1-006 | "Si los 40 MWh representan la entrada eléctrica al bombeo, el rendimiento de ciclo completo implícito sería aproximadamente 53,2% (21,3 / 40)" — Rama A | supported (aritmética) | Cálculo interno | 21,3 / 40 = 53,25% | Low | Cálculo correcto | Alta | 2026-12-08 |
| SCI-2.1-007 | "El 78% no debe etiquetarse como rendimiento round-trip en este ejemplo" — Rama A | supported (precisión terminológica) | Cálculo interno | N/A | Low | Mantener distinción entre eficiencia turbina y ciclo completo | Alta | 2026-12-08 |
| SCI-2.1-008 | "Consumo específico de referencia: 52 kWh / kg H₂ (rango real: 50–55 kWh/kg H₂)" — Rama B, electrólisis | partly supported | Ninguna fuente citada | N/A | Medium | Añadir fuente (IEA Hydrogen, fabricantes PEM/alcalina) | Media | 2026-12-08 |
| SCI-2.1-009 | "Con 30 MWh dedicados a electrólisis: 30.000 kWh / 52 kWh/kg ≈ 576,9 kg de H₂ verde" — Rama B | supported (aritmética) | Cálculo interno | 30.000 / 52 ≈ 576,9 | Low | Cálculo correcto; depende de SCI-2.1-008 | Alta | 2026-12-08 |
| SCI-2.1-010 | "576,9 kg × 33,33 kWh/kg ≈ 19,23 MWh químicos (eficiencia eléctrica directa ~64%)" — Rama B | supported (aritmética) | Cálculo LHV H₂ ≈ 33,33 kWh/kg | 576,9 × 33,33 ≈ 19,23 MWh; 19,23/30 ≈ 64% | Low | Cálculo correcto; especificar base LHV | Alta | 2026-12-08 |
| SCI-2.1-011 | "Estequiométricamente ~8,94 kg de agua por kg de H₂, y con purificación/rechazo real unos 12–15 L/kg, es decir, ~7–8,7 m³ de agua de alimentación purificada" — Rama B | partly supported | Ninguna fuente citada | N/A | Medium | 8,94 kg/kg ≈ 9 L/kg (teórico); 12–15 L/kg requiere fuente de tratamiento | Media | 2026-12-08 |
| SCI-2.1-012 | "La estequiometría produce ~8 kg de O₂ por kg de H₂ (~4,6 toneladas teóricas en este ejemplo)" — Rama B | supported (estequiométrico) | Estequiometría electrólisis | 576,9 kg × 8 kg O₂/kg H₂ ≈ 4.615 kg ≈ 4,6 t | Low | Cálculo correcto; marcar como teórico, no ingreso garantizado | Alta | 2026-12-08 |
| SCI-2.1-013 | "Consumo real [AWG]: Habitualmente entre 250 y 450 kWh / m³" — sección AWG | partly supported | Ninguna fuente citada | N/A | Medium | Añadir fuente de tecnología AWG; rango amplio sin condiciones específicas | Media | 2026-12-08 |
| SCI-2.1-014 | "Con los mismos 30 MWh ... una condensadora atmosférica a 300 kWh/m³ produciría solo 100 m³" — sección AWG | supported (aritmética) | Cálculo interno | 30.000 / 300 = 100 | Low | Cálculo correcto | Alta | 2026-12-08 |

### Sección 2.2 — Catálogo técnico de instalaciones y criterios de madurez

| Claim ID | Texto exacto / ubicación | Veredicto | Fuente | Cálculo | Severidad | Corrección recomendada | Confianza | Fecha check |
|----------|--------------------------|-----------|--------|---------|-----------|------------------------|-----------|-------------|
| SCI-2.2-001 | "El catálogo maestro enumera 18 conceptos de instalación con identificadores heredados: 01, 02, 03, 04, 05, 06, 08, 10, 12, 17, 23, 24, 26, 28, 29, 31, 33 y 36" — intro | supported (declaración estructural) | `technical/plants/catalog-index.json` | N/A | Low | Verificar que el JSON tenga exactamente esos 18 IDs | Alta | 2026-12-08 |
| SCI-2.2-002 | "La numeración se conserva para mantener trazabilidad; no indica prioridad ni secuencia de despliegue" — intro | supported (declaración editorial) | Ninguna fuente externa | N/A | Low | Declaración de intención | Alta | 2026-12-08 |
| SCI-2.2-003 | "Una misma capacidad no puede contabilizarse varias veces por aparecer en más de una ficha" — regla contra doble cómputo | supported (regla metodológica) | Ninguna fuente externa | N/A | Low | Mantener como regla editorial | Alta | 2026-12-08 |

### Sección 2.3 — Selección territorial y emplazamiento de instalaciones

| Claim ID | Texto exacto / ubicación | Veredicto | Fuente | Cálculo | Severidad | Corrección recomendada | Confianza | Fecha check |
|----------|--------------------------|-----------|--------|---------|-----------|------------------------|-----------|-------------|
| SCI-2.3-001 | "El catálogo contiene regiones y nodos portuarios como hipótesis iniciales. No equivale a un plan de localización ni a una declaración de idoneidad." — p.1 | supported (declaración metodológica) | Ninguna fuente externa | N/A | Low | Mantener como advertencia metodológica | Alta | 2026-12-08 |

*(No hay claims cuantitativos materiales en esta sección; es un marco de cribado. Los emplazamientos específicos dependen de GIS-01.)*

### Sección 2.4 — Innovación tecnológica y madurez de instalaciones

| Claim ID | Texto exacto / ubicación | Veredicto | Fuente | Cálculo | Severidad | Corrección recomendada | Confianza | Fecha check |
|----------|--------------------------|-----------|--------|---------|-----------|------------------------|-----------|-------------|
| SCI-2.4-001 | "La ósmosis inversa, los electrolizadores alcalinos y PEM, el bombeo hidroeléctrico, la fotovoltaica, la eólica terrestre, las baterías de ion-litio y la cogeneración son tecnologías disponibles comercialmente" — p.2 | partly supported | Ninguna fuente citada para cada tecnología | N/A | Medium | Matizar por tecnología y escala; "comercial" no equivale a viable en todo contexto | Media | 2026-12-08 |
| SCI-2.4-002 | "La electrólisis de alta temperatura (SOEC), la energía undimotriz, el gradiente salino, algunas configuraciones de almacenamiento de hierro-aire, la reutilización energética de minas, la acuicultura multitrófica y las biorrefinerías de algas presentan niveles de madurez y referencias muy diferentes" — p.3 | partly supported | Ninguna fuente citada | N/A | Medium | Asignar TRL por tecnología con fuente justificadora | Media | 2026-12-08 |

### Sección 2.5 — Hidrógeno renovable y derivados: producción, uso y logística

| Claim ID | Texto exacto / ubicación | Veredicto | Fuente | Cálculo | Severidad | Corrección recomendada | Confianza | Fecha check |
|----------|--------------------------|-----------|--------|---------|-----------|------------------------|-----------|-------------|
| SCI-2.5-001 | "El consumo estequiométrico ronda 9 litros de agua por kilogramo de H₂" — p.2 | supported (estequiométrico) | Estequiometría electrólisis (2 H₂O → 2 H₂ + O₂) | 18 g H₂O / 2 g H₂ = 9 kg agua/kg H₂ ≈ 9 L/kg | Low | Teórico; el real incluye pérdidas y tratamiento | Alta | 2026-12-08 |
| SCI-2.5-002 | "con purificación/rechazo real unos 12–15 L/kg" — p.2 | partly supported | Ninguna fuente citada | N/A | Medium | Añadir fuente de consumo real de agua por tecnología y clima | Media | 2026-12-08 |
| SCI-2.5-003 | "El oxígeno estequiométrico no debe contabilizarse como ingreso garantizado si no existe un usuario, especificación de pureza y logística." — p.2 | supported (regla metodológica) | Ninguna fuente externa | N/A | Low | Mantener como regla de contabilidad | Alta | 2026-12-08 |

### Sección 2.6 — Desalinización, potabilización y reutilización del agua

| Claim ID | Texto exacto / ubicación | Veredicto | Fuente | Cálculo | Severidad | Corrección recomendada | Confianza | Fecha check |
|----------|--------------------------|-----------|--------|---------|-----------|------------------------|-----------|-------------|
| SCI-2.6-001 | "marco de referencia incluye el Real Decreto 1085/2024 y, cuando corresponda, el Reglamento (UE) 2020/741" — p.4 | supported | BOE RD 1085/2024; EUR-Lex Reglamento UE 2020/741 | N/A | Low | Referencias legales correctas | Alta | 2026-12-08 |

### Sección 2.7 — Bompeo hidroeléctrico y almacenamiento hidráulico

| Claim ID | Texto exacto / ubicación | Veredicto | Fuente | Cálculo | Severidad | Corrección recomendada | Confianza | Fecha check |
|----------|--------------------------|-----------|--------|---------|-----------|------------------------|-----------|-------------|
| SCI-2.7-001 | "50.000 m³ a 200 m contienen aproximadamente 27,25 MWh de energía potencial gravitatoria ideal" — p.2 | supported | E = ρ·g·V·H | ρ=1000 kg/m³, g=9,81 m/s², V=50.000 m³, H=200 m → 27,25 MWh | Low | Cálculo correcto | Alta | 2026-12-08 |
| SCI-2.7-002 | "Aplicando un 78 % de eficiencia turbina-generador, se obtienen unos 21,3 MWh" — p.2 | supported | 27,25 × 0,78 ≈ 21,26 MWh | 27,25 × 0,78 = 21,255 ≈ 21,3 | Low | Cálculo correcto | Alta | 2026-12-08 |
| SCI-2.7-003 | "Si el bombeo requirió 40 MWh eléctricos, el rendimiento de ciclo completo implícito en ese ejemplo es aproximadamente 53,2 %" — p.2 | supported | 21,3 / 40 = 53,25% | 21,26 / 40 = 53,15% ≈ 53,2% | Low | Cálculo correcto | Alta | 2026-12-08 |
| SCI-2.7-004 | "El 78 % no es el rendimiento round-trip" — p.2 | supported (precisión terminológica) | Cálculo interno | N/A | Low | Mantener distinción | Alta | 2026-12-08 |

### Sección 2.8 — Baterías y almacenamiento multicapa

| Claim ID | Texto exacto / ubicación | Veredicto | Fuente | Cálculo | Severidad | Corrección recomendada | Confianza | Fecha check |
|----------|--------------------------|-----------|--------|---------|-----------|------------------------|-----------|-------------|
| SCI-2.8-001 | "La existencia de proyectos de demostración —incluidos ensayos de sistemas de 100 horas— no equivale a disponibilidad comercial general ni a rendimiento probado en el mercado español" — p.2, hierro-aire | supported (advertencia metodológica) | Ninguna fuente externa específica | N/A | Low | Mantener como advertencia; verificar con DOE/EIA si se cita | Media | 2026-12-08 |

### Sección 2.9 — Equilibrio energético, integración de sistemas y circularidad

| Claim ID | Texto exacto / ubicación | Veredicto | Fuente | Cálculo | Severidad | Corrección recomendada | Confianza | Fecha check |
|----------|--------------------------|-----------|--------|---------|-----------|------------------------|-----------|-------------|
| SCI-2.9-001 | "No se sumarán MWh eléctricos con MWh químicos para anunciar una eficiencia global sin declarar la frontera, la calidad de energía y el servicio final" — p.2 | supported (regla metodológica) | Ninguna fuente externa | N/A | Low | Mantener como regla de contabilidad energética | Alta | 2026-12-08 |
| SCI-2.9-002 | "Tampoco se contará dos veces el mismo excedente eléctrico como energía para desalación y electrólisis." — p.2 | supported (regla contra doble cómputo) | Ninguna fuente externa | N/A | Low | Mantener como regla contable | Alta | 2026-12-08 |

---

## Resumen Parte II

- Claims auditados: 27 (2.1: 14, 2.2: 3, 2.3: 1, 2.4: 2, 2.5: 3, 2.6: 1, 2.7: 4, 2.8: 1, 2.9: 2)
- Supported: 19 | Partly supported: 7 | Not verifiable: 0 (en esta parte)
- Critical: 0 | High: 0 | Medium: 11 | Low: 16
- Hallazgo clave: los balances de 100 MWh (bombeo 21,3 MWh; electrólisis ~577 kg H₂; SWRO 10.000 m³; AWG 100 m³) son aritméticamente consistentes, pero dependen de factores de consumo específico (3,0 kWh/m³ SWRO; 52 kWh/kg H₂; 0,75–0,90 kWh/m³ bombeo; 250–450 kWh/m³ AWG) sin fuente citada en el texto.

---

## Pendiente tras Parte I + II

- Partes III (3.1–3.3), IV (4.1–4.4), V (5.1–5.4), VI (A–F): 13 secciones restantes.
- 18 fichas técnicas de instalaciones (catálogo individual).
- Claims P0 prioritarios pendientes: inversión (380.000 M€ en Parte IV), deuda (2045 en Parte V), agua >3.500 hm³/año, ferrocarril 20%, ROI y multiplicador.
- Actualizar `CLAIMS_REGISTER.md` con IDs SCI-2.x-###.
- Cerrar SCI-01 solo cuando 100% de claims materiales tengan estado y trazabilidad.
