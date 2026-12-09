# ENG-01 — Auditoría de ingeniería física (prompt 05: Technical & Engineering Reviewer)

**Fecha de auditoría:** 8 de diciembre de 2026  
**Auditor:** prompt `05_TECHNICAL_ENGINEERING_REVIEWER.md`  
**Rama:** `research/espana-2045-validation-v1`  
**Estado:** auditoría de balances físicos, fronteras de sistema y madurez; no sustituye ingeniería de detalle ni certificación.

---

## 1. Sistema bajo revisión

ESPAÑA 2045 — ciclo físico sol–agua–aire–hidrógeno–reúso, 18 instalaciones concepto, balances de ejemplo 100 MWh, diseño de sistema integrado (SYS-01).

---

## 2. Límites de sistema y fronteras

| Subsistema | Frontera declarada | Inputs | Outputs | Pérdidas/auxiliares identificadas |
|------------|-------------------|--------|---------|-----------------------------------|
| SWRO desalación | Planta completa (captación → postratamiento) | Agua de mar, electricidad, membranas, reactivos | Permeado, salmuera, lodos | ERD transferencia de presión ≠ ahorro total; captación, bombeo, pre/postratamiento |
| Bompeo reversible | Embalse/depósito → turbina | Electricidad de bombeo, agua, salto neto | Electricidad turbinada, agua elevada | Eficiencia bomba, motor, turbina, generador, pérdidas hidráulicas, auxiliares |
| Electrólisis PEM/Alcalina | Pila → salida H₂ | Electricidad renovable, agua tratada | H₂, O₂, calor, agua de rechazo | Rectificador, tratamiento agua, compresión, secado, purificación, refrigeración |
| Bombeo hidráulico (ficha 33) | Pozo/depósito → turbina | Electricidad, agua, tuberías | Agua elevada, electricidad, presión | Cavitación, golpe de ariete, fugas, evaporación |
| Almacenamiento baterías (ficha 31) | Carga → descarga | Excedente eléctrico | Electricidad de descarga | Eficiencia AC-AC, autodescarga, degradación, ciclos |

**Hallazgo:** Ninguna ficha de las 18 declara explícitamente la frontera del sistema, auxiliares ni pérdidas por separado. El anexo C (metodología) declara la regla pero las fichas no la aplican con datos.

---

## 3. Balance energético — verificación del ejemplo 100 MWh

Verificado y confirmado (coincide con `docs/research/ENG_01_PHYSICAL_BALANCES.md`):

| Rama | Entrada | Cálculo | Salida útil | Rendimiento implícito | Estado |
|------|---------|---------|-------------|----------------------|--------|
| SWRO | 30 MWh | 30.000 kWh / 3,0 kWh/m³ | 10.000 m³ | N/A (no energético) | Aritmética correcta; factor 3,0 kWh/m³ sin fuente citada |
| Bompeo | 40 MWh | E = ρ·g·V·H = 27,25 MWh potencial | ~21,3 MWh eléctricos | 53,2% ciclo completo (21,3/40) | Físicamente consistente; 78% ≠ round-trip |
| Electrólisis | 30 MWh | 30.000 kWh / 52 kWh/kg | ~577 kg H₂ | ~64% eléctrico-químico (LHV) | Consumo 52 kWh/kg sin fuente citada |
| O₂ (coproducto) | Subproducto | 8 kg O₂/kg H₂ | ~4,6 t O₂ teórico | N/A | No contabilizar como ingreso garantizado |

**Corrección aplicada en el manuscrito:** 31,2 MWh → 21,3 MWh (ya corregido en sección 2.1 y anexo C).

---

## 4. Madurez tecnológica por componente (prompt 05, EIR principles)

| Instalación | Componente | Madurez declarada | Madurez de integración | Evaluación |
|-------------|------------|-------------------|------------------------|------------|
| 01 Electrólisis | Alcalino/PEM | Comercial | Pendiente | Separar componente de integración |
| 01 Electrólisis | SOEC | Demostración | Pendiente | Tratar como piloto |
| 02 SWRO | Ósmosis inversa marina | Comercial | Pendiente | Factor 3,0 kWh/m³ requiere fuente |
| 06 Baterías | Ion-litio | Comercial | Aplicación específica | No sumar potencia duplicada |
| 31 Hierro-aire | Almacenamiento larga duración | Demostración/piloto | Pendiente | No asumir comercial general |
| 33 Bompeo | Hidroeléctrico reversible | Comercial | Validación de campo | Rendimiento turbina ≠ ciclo completo |

**Regla EIR aplicada:** Un componente comercial no convierte automáticamente en comercial una instalación integrada que combina varias tecnologías.

---

## 5. Balance de masa y energía — pendientes de cierre

| Balance | Estado | Qué falta |
|---------|--------|-----------|
| Agua: captación → tratamiento → producto → efluente → retorno | Abierto | Caudales, calidades, salmuera, pérdidas de red |
| H₂: electrólisis → compresión → almacenamiento → entrega | Abierto | Presión, pureza, pérdidas, boil-off, offtake contratado |
| Electricidad: generación → red → carga → almacenamiento → descarga | Abierto | Perfil horario 8.760 h, curtailment, energía no servida |
| Calor residual: electrolizadores/compresores → red térmica | Abierto | Temperatura, caudal, usuario, distancia, pérdidas |

**SYS-01 (balance integrado):** Identifica tres incompatibilidades cuantitativas: producción H₂ >> salida portuaria; buffer 10 t insuficiente; desaladora >> demanda agua electrólisis. No cierra sin perfiles horarios.

---

## 6. Modos de fallo y riesgos técnicos

| Modo de fallo | Severidad | Mitigación |
|---------------|-----------|------------|
| Electricidad no adicional (electrólisis con electricidad de red fósil) | High | Garantía de adicionalidad renovable, PPA trazable |
| Agua inadecuada para electrólisis/SWRO | High | Tratamiento, calidad, balance hídrico por cuenca |
| Demanda sin contrato (H₂, agua, productos industriales) | High | Contratos de compra, offtake, análisis de mercado |
| Costes de compresión y almacenamiento H₂ omitidos | Medium | Incluir en kWh/kg entregado, no solo en electrólisis |
| Seguridad ATEX, procesos a presión, hidrógeno | High | Evaluación de riesgos, segregación, normativa |
| Blending H₂ en red de gas sin análisis | Medium | Reglamento (UE) 2024/1789: blending como último recurso |

---

## 7. Estándares, permisos y revisiones requeridas

- Evaluación ambiental (Ley 21/2013) para cada instalación
- Autorizaciones de agua, vertido, captación (MITECO, organismos de cuenca)
- Acceso y conexión a red (REE, CNMC circulares)
- Seguridad industrial, ATEX, equipos a presión
- Evaluación de impacto en Red Natura 2000, hábitats, especies
- Geotecnia e ingeniería civil para bombeo y minas reutilizadas

---

## 8. Decisión ENG-01

**Parcialmente aprobada como auditoría de balances de ejemplo y fronteras.** El balance de bombeo (27,25 MWh potencial, 21,3 MWh eléctricos al 78%, 53,2% ciclo completo) está verificado. Los cálculos de electrólisis y desalación son aritméticamente consistentes con los supuestos declarados, pero carecen de fuente para los factores de consumo específico.

**No acreditado:** balance nacional integrado agua–energía–hidrógeno–alimentos; simulación horaria 8.760 h; perfiles de recurso y demanda trazables; límites de equipos; almacenamiento; red; escenarios P50/P90.

**Siguiente puerta (G2 — Ingeniería):** Implementar despacho horario de 8.760 horas con perfiles de recurso y demanda, límites de equipos, almacenamiento, red y escenarios P50/P90. Separar nombreplate de salida real por cada instalación.
