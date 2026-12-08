# EIR Simulator — Esquema inicial de escenarios y datos

**Versión:** 0.1 · 2026-12-08.

## 1. Convenciones

- SI como base; unidades explícitas en nombres de campo o metadatos.
- Potencia: kW/MW. Energía: kWh/MWh. Caudal: m³/h o m³/d. Masa: kg/t. Presión: Pa/bar con referencia absoluta/manométrica explícita.
- Series temporales con timestamp ISO 8601 y zona horaria IANA; no aceptar series sin convención temporal.
- Cada valor lleva procedencia: medido, proveedor, fuente oficial, hipótesis o placeholder.

## 2. Entidades

### Scenario
`id, name, archetype, description, version, created_at, updated_at, location?, time_basis, engine_version, profile_id, assumptions[]`.

### Module
`id, family, enabled, capacity, unit, availability, min_load, max_ramp, parameters{}, source_refs[], validation_status`.

### Parameter
`key, value, unit, min, max, source_type, source_uri?, source_date?, uncertainty_low?, uncertainty_high?, notes`.

### Profile
`id, name, source_type, timezone, timestep_minutes, start, end, rows, schema_version, license?, checksum`.

### Result
`scenario_id, engine_version, config_hash, summary{}, hourly_series_uri?, warnings[], balance_checks[], created_at`.

### FinancialCase
`currency, price_base_year, project_life_years, discount_rate, debt_rate, debt_share, capex_items[], opex_items[], revenue_streams[], replacement_schedule[], tax_assumptions{}, cashflows[]`.

## 3. Columnas CSV horarias mínimas

- `timestamp`: ISO8601 con offset o timezone documentada.
- `pv_cf`, `wind_cf`: 0..1.
- `grid_available`: 0/1.
- `grid_import_price_eur_mwh`, `grid_export_price_eur_mwh`: opcionales, pero requeridas para despacho económico.
- `water_demand_m3`, `h2_demand_kg`: demanda por paso temporal.
- `other_load_mw`: demanda eléctrica media del intervalo.
- `ambient_temp_c`: opcional.
- `rainfall_mm`: opcional.
- `reclaimed_water_available_m3`, `seawater_quality_index`: según tipología; definir método/escala si se usan.
- `module_availability_*`: opcional por equipo.

## 4. Checks de consistencia

- Timestamp único, ordenado, sin huecos ni duplicados.
- 8.760 intervalos solo para año no bisiesto horario; año bisiesto debe admitir 8.784 o periodo definido.
- Factores de capacidad en [0,1].
- Demandas, disponibilidad, caudales, precios y capacidades dentro de dominios válidos.
- No permitir NaN/Inf.
- Las unidades deben corresponder al timestep; no mezclar MW instantáneos con MWh por intervalo sin conversión.
- Guardar configuración y datos fuente para reproducibilidad.
