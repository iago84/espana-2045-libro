# G2-01 — Protocolo de modelización horaria (8.760 h) — puerta G2 Ingeniería

**Fecha:** 8 de diciembre de 2026  
**Rama:** `research/espana-2045-validation-v1`  
**Estado:** marco de trabajo; no sustituye ingeniería de detalle ni certificación.  
**Prompt aplicado:** `05_TECHNICAL_ENGINEERING_REVIEWER.md`, `04_FACT_CHECK_AND_CLAIMS_AUDITOR.md`

---

## 1. Objetivo y alcance

Definir el protocolo para construir balances físicos reproducibles de agua, hidrógeno y electricidad con resolución horaria (8.760 h/año), separando nombreplate (capacidad nominal) de salida real efectiva, e integrar las seis instalaciones prioritarias en un balance de sistema único.

**Instalaciones prioritaria (PLANT-01, primera prioridad):**
- 01 Electrólisis H₂ renovable (100 MW)
- 02 Desalación SWRO (20.000 m³/d)
- 06 Microred y BESS (20 MW / 80 MWh útiles)
- 17 Logística portuaria H₂ (2 t/d)
- 29 Almacenamiento tampón H₂ (10 t útiles)
- 33 Bompeo reversible (50.000 m³ / 200 m)

---

## 2. Reglas de cálculo (prompt 05)

Todos los balances deben declarar:
- Base temporal (horaria para despacho y operación; anual para inventario y emisiones).
- Condiciones de operación, unidades, frontera del sistema.
- Eficiencia de cada conversión, auxiliares, pérdidas, disponibilidad, calidad de producto.
- No sumar potencia (MW) con energía (MWh); no sumar capacidad instalada con producción efectiva.
- No sumar MWh eléctricos con MWh químicos sin declarar frontera, calidad de energía y servicio final.
- No contar dos veces el mismo excedente eléctrico como energía para desalación y electrólisis.

---

## 3. Estructura del balance horario

Para cada hora h (1..8.760) y cada nodo n:

### Electricidad
```
E_gen(h) + E_import(h) = E_direct(h) + E_SWRO(h) + E_pump(h) + E_electrolysis(h)
                       + E_BESS_charge(h) + E_losses_grid(h) + E_aux(h) + E_export(h) + E_curtailment(h)
```

### Agua
```
W_capture(h) + W_desal(h) + W_reuse(h) = W_direct(h) + W_electrolysis_feed(h)
                                       + W_storage_change(h) + W_losses(h) + W_discharge(h)
```

### Hidrógeno
```
m_H2_prod(h) + m_H2_storage_in(h) = m_H2_direct(h) + m_H2_storage_out(h)
                                  + m_H2_losses(h) + m_H2_delivered(h)
```

**Restricciones de acoplamiento:**
- E_electrolysis(h) ≤ P_electrolysis_nameplate × factor_disponibilidad(h)
- E_SWRO(h) ≤ P_SWRO_nameplate × factor_disponibilidad(h)
- E_pump(h) ≤ P_pump_nameplate; energía almacenada ≤ V_útil × ρ × g × H
- m_H2_prod(h) = E_electrolysis(h) / SEC_H2 (con SEC incluyendo auxiliares)

---

## 4. Nombreplate vs salida real — tabla por instalación

| Instalación | ID | Nombreplate (MW/MWh/m³-d) | Salida real efectiva (horaria) | Factores de reducción | Fuente de nombreplate | Fuente de salida real |
|-------------|----|---------------------------|--------------------------------|----------------------|----------------------|----------------------|
| Electrólisis H₂ | 01 | 100 MW eléctricos | kg H₂/h efectivos (SEC real × disponibilidad) | SEC 52 kWh/kg + auxiliares + degradación + disponibilidad | Pendiente | Pendiente |
| Desalación SWRO | 02 | 20.000 m³/d | m³/h efectivos (SEC real × disponibilidad) | SEC 3,0 kWh/m³ + pre/postratamiento + pérdidas membranas | Pendiente | Pendiente |
| Microred BESS | 06 | 20 MW / 80 MWh | MWh entregables (eficiencia AC-AC, autodescarga, degradación) | Eficiencia ida-vuelta + ciclos + vida útil | Pendiente | Pendiente |
| Logística H₂ puerto | 17 | 2 t/d | kg/h dispensados (compresión, purificación, pérdidas) | Pureza, compresión, almacenamiento, seguridad | Pendiente | Pendiente |
| Buffer H₂ | 29 | 10 t útiles | kg/día entregables (pérdidas, boil-off, pureza) | Pérdidas de almacenamiento, ciclos, geología/recipiente | Pendiente | Pendiente |
| Bombeo reversible | 33 | 50.000 m³ / 200 m | MWh turbinables (eficiencia turbina-generador, caudal útil) | Eficiencia bomba + turbina + pérdidas hidráulicas + auxiliares | Pendiente | Pendiente |

**Nota:** Todas las columnas "Fuente de salida real" están vacías pendiente de datos de emplazamiento (GIS-01) y perfiles horarios (AEMET/REE).

---

## 5. Perfiles horarios necesarios y su procedencia

| Perfil | Resolución | Fuente preferente | Estado | Tratamiento si no hay fuente |
|--------|-----------|-------------------|--------|------------------------------|
| Radiación solar (GHI/DNI) | Horaria | AEMET, series climatológicas | Pendiente | Sintético, etiquetado como hipótesis |
| Velocidad del viento | Horaria | AEMET, REE | Pendiente | Sintético, etiquetado como hipótesis |
| Demanda eléctrica del sistema | Horaria | REE, curva de demanda | Pendiente | Sintético, etiquetado como hipótesis |
| Demanda de agua urbana/agraria | Horaria/diaria | MITECO, organismos de cuenca | Pendiente | Hipótesis desde línea base anual |
| Disponibilidad de excedente renovable | Horaria | Cálculo derivado (gen - demanda) | Pendiente | Requiere gen y demanda horarias |
| Perfil de producción H₂ demandado | Horaria | Contratos de offtake (pendiente) | Pendiente | Hipótesis de consumo continuo |

**Regla:** Ningún perfil horarios sintético se presenta como dato real. Debe etiquetarse explícitamente como "sintético / hipotético" con su método de generación.

---

## 6. Incompatibilidades de SYS-01 y resolución

SYS-01 identificó tres incompatibilidades cuantitativas:

| Incompatibilidad | Descripción | Resolución propuesta | Estado |
|------------------|-------------|---------------------|--------|
| Producción H₂ >> salida portuaria | Electrólisis 100 MW produce ~1.8 t H₂/d; puerto expediciona 2 t/d | Redimensionar electrólisis o ampliar destino industrial; almacenar excedente en buffer 10 t | Abierto |
| Buffer 10 t insuficiente | 10 t no desacoplan producción continua vs expedición por lotes | Ampliar buffer o añadir cavernas/almacenamiento geológico (pendiente GIS-01) | Abierto |
| Desaladora >> demanda agua electrólisis | SWRO 20.000 m³/d >> ~7-8,7 m³/d necesarios para electrólisis | Redirigir excedente a almacenamiento, riego u otros usos; redefinir dimensión | Abierto |

**Regla G2:** Ninguna incompatibilidad se oculta; se documenta con causa y se propone acción (redimensionar, ampliar, o descartar integración).

---

## 7. Decisión G2

**Puerta G2: Pendiente de apertura.**

Condiciones para aprobar G2:
1. Protocolo horario definido (este documento).
2. Tabla nombreplate vs salida real completada para las 6 instalaciones (pendiente de fuentes de emplazamiento).
3. Balance integrado por nodo y periodo horario construido (pendiente de perfiles horarios).
4. Las 3 incompatibilidades de SYS-01 resueltas o documentadas como bloqueadores.
5. Perfiles horarios trazables a fuente o etiquetados como sintéticos.
6. Ninguna afirmación presentada como hecho demostrado sin fuente primaria.

**Siguiente puerta tras G2:** G3 (Economía) — modelo bottom-up con cartera de proyectos, CAPEX/OPEX anual, flujos de caja, sensibilidad.

---

## 8. Archivos asociados

- `docs/research/task-briefs/G2-task-brief.md` — task brief de esta puerta
- `docs/research/ENG-01-AUDITORIA-INGENIERIA.md` — balances físicos de ejemplo (100 MWh)
- `docs/research/SYS_01_INTEGRATED_WATER_SOLAR_HYDROGEN_PUMPED_STORAGE.md` — balance integrado v0.1
- `docs/research/PLANT_01_DESIGN_BASIS_*.md` — 6 bases de diseño prioritaria
