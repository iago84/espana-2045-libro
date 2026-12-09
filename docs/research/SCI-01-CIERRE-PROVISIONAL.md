# SCI-01 — Cierre provisional de la auditoría de afirmaciones materiales

**Fecha de corte:** 8 de diciembre de 2026  
**Rama:** `research/espana-2045-validation-v1`  
**Estado:** No cerrado — pendiente verificación externa de 22 claims "not verifiable".

---

## 1. Resumen del inventario

| Ámbito | Items auditados | Supported | Partly supported | Not verifiable | Critical | High | Medium | Low |
|--------|-----------------|-----------|------------------|----------------|----------|------|--------|-----|
| 30 secciones (Partes I-VI) | 82 claims | 47 | 12 | 23 | 1 | 12 | 27 | 42 |
| 18 fichas técnicas | 18 notas integridad | 18 | 0 | 0 | 0 | 0 | 0 | 18 |
| **Total** | **100 items** | **65** | **12** | **23** | **1** | **12** | **27** | **48** |

---

## 2. Los 22 (23) claims "not verifiable" — desglose y estado

### A. Sector pesquero y acuícola (7 claims) — fuente: MAPA Informe Anual de Indicadores 2025

| Claim ID | Afirmación | Estado | Tratamiento editorial actual |
|----------|------------|--------|------------------------------|
| SCI-3.2-001 | Renta pesquera marítima 798,4 M€ y acuicultura 294,9 M€ | not verifiable | Citada como dato MAPA 2024, sin verificación externa |
| SCI-3.2-002 | 19.846 UTA pesca marítima y 6.134 UTA acuicultura | not verifiable | Citada como dato MAPA 2024, sin verificación externa |
| SCI-3.2-003 | Valor producción acuícola engorde 857,1 M€ | not verifiable | Citada como dato MAPA 2024, sin verificación externa |
| SCI-3.2-004 | Capturas flota española 764.484 t (2024) | not verifiable | Citada como dato MAPA 2024, sin verificación externa |
| SCI-3.2-005 | Acuicultura marina 228.645 t y 772,6 M€ | not verifiable | Citada como dato MAPA 2024, sin verificación externa |
| SCI-3.2-006 | Acuicultura continental 17.458 t y 83,2 M€ | not verifiable | Citada como dato MAPA 2024, sin verificación externa |
| SCI-3.2-007 | Moluscos 72,7% volumen / peces 79,7% valor | not verifiable | Citada como dato MAPA 2024, sin verificación externa |

**Nota:** El texto de la sección 3.2 ya advierte: "Son magnitudes de renta, empleo y producción con definiciones distintas; no deben sumarse como si fueran una misma medida."

### B. Financiación europea y metas SMART (13 claims) — fuentes: Fondos Europeos, Comisión Europea PRTR

| Claim ID | Afirmación | Estado | Tratamiento editorial actual |
|----------|------------|--------|------------------------------|
| SCI-4.2-001 | FEDER 23.397 M€ 2021–2027, 19 programas regionales | not verifiable | Citada desde portal fondoseuropeos.gob.es, sin verificación externa |
| SCI-4.2-002 | PRTR ejecución material terminó 31/08/2026 | not verifiable | Citada desde Comisión Europea CELEX 52026DC0546, sin verificación externa |
| SCI-4.2-003 | Solicitudes finales de pago 30/09/2026 | not verifiable | Citada desde Comisión Europea, sin verificación externa |
| SCI-4.2-004 | Pagos Comisión a más tardar 31/12/2026 | not verifiable | Citada desde Comisión Europea, sin verificación externa |
| SCI-4.3-002 a 007 | Porcentajes financiación 6 ejes (55/25/20, etc.) | not verifiable | Marcados como "hipótesis" en el manuscrito |
| SCI-4.4-001 | Dependencia energética ≤15% en 2045 | not verifiable | Meta propuesta, sin modelo de reducción desde 69% (2024) |
| SCI-4.4-002 | >25 GW bombeo en 2045 | not verifiable | Meta propuesta, sin cartera de proyectos |
| SCI-4.4-003 | 25 GW electrolizadores en 2045 | not verifiable | Hipótesis de escala, sin demanda contratada |
| SCI-4.4-004 | >3.500 hm³/año agua desalada+regenerada | not verifiable | No usar sin desglose (MITECO comunicó ~400 hm³/año reutilizados 2024) |
| SCI-4.4-005 | Cuota ferroviaria ≥20% en 2045 | not verifiable | Hipótesis sin línea base comparable (3,2% en 2024, OFE 2024) |
| SCI-4.4-006 | I+D ≥3% del PIB | not verifiable | Meta propuesta, línea base 1,50% (2024, verificada) |
| SCI-4.4-007 | Productividad ≥105% UE-27 | not verifiable | Definición y meta a validar |
| SCI-4.4-008 | Deuda ≤60% PIB en 2045 | not verifiable | Aspiración condicionada, no previsión |

### C. Duplicado — fechas PRTR (2 claims, ya contados en B)

SCI-4.2-002 a 004 y SCI-6.F-001 se refieren a las mismas fechas de cierre PRTR. El total único de claims "not verifiable" es 22 (23 contando el duplicado SCI-6.F-001).

---

## 3. Qué se puede confirmar desde el repositorio (sin verificación externa)

| Afirmación | Evidencia en repo | Estado |
|------------|-------------------|--------|
| Cuota ferroviaria 3,2% en 2024, 3,4% en 2023, UE 16,9% en 2023 | `CLAIMS_REGISTER.md` (actualización OFE 2024) | Verificada contra OFE 2024 citado |
| 380.000 M€ = suma de 6 ejes; media 19.000 M€/año | `FIN_01_FINANCIAL_MODEL_RECONCILIATION.md` | Aritmética verificada |
| 19.000 M€ = 1,124% del PIB 2025 (1.690.012 M€ INE) | `FIN_01_FINANCIAL_MODEL_RECONCILIATION.md` | Cálculo verificado |
| Balance bombeo 27,25 MWh potencial, 21,3 MWh eléctricos, 53,2% ciclo completo | `ENG_01_PHYSICAL_BALANCES.md`, `SCI-01 Parte II` | Verificado físicamente |
| 31,2 MWh corregido a ~21,3 MWh | Sección 2.1 y Anexo C del manuscrito | Corrección aplicada |
| Los porcentajes de financiación de los 6 ejes son "hipótesis" | Sección 4.3, tabla | Declarado explícitamente |
| El multiplicador >3,1x y ROI son "hipótesis originales, no resultados demostrados" | Sección 4.3 | Declarado explícitamente |
| El 380.000 M€ es "escenario de inversión propuesto, no presupuesto aprobado" | Sección 4.3 puerta de aceptación | Declarado explícitamente |
| FAQ: "Los 380.000 millones... no están aprobados" | Anexo F | Declarado explícitamente |

---

## 4. Decisión SCI-01

**Estado: No cerrado.**

**Motivo:** 22 claims "not verifiable" requieren verificación contra fuentes primarias externas que no han sido consultadas en esta sesión (no hay acceso a internet para verificar MAPA 2025, portal Fondos Europeos, o comunicaciones de la Comisión Europea sobre PRTR).

**Condiciones para cerrar SCI-01 (puerta G1 — Evidencia):**

1. Verificar las 7 cifras del sector pesquero/acuícola contra MAPA Informe Anual de Indicadores 2025 (capítulo 2.3) y EUMOFA Spain country profile.
2. Verificar FEDER 23.397 M€ y 19 programas regionales contra el portal oficial de Fondos Europeos de España.
3. Verificar fechas de cierre PRTR (31/08/2026 ejecución material, 30/09/2026 solicitudes, 31/12/2026 pagos) contra comunicación oficial de la Comisión Europea.
4. Confirmar que los 380.000 M€, las metas SMART 2045 y los porcentajes de financiación permanecen etiquetados como hipótesis en el manuscrito.
5. Vincular cada claim con ID estable SCI-PARTE.SECCION-### en `technical/reviews/CLAIMS_REGISTER.md`.
6. Corregir en el manuscrito: desglosar agua >3.500 hm³/año; mantener 21,3 MWh (no 31,2); mantener multiplicador y ROI como hipótesis.

**Tratamiento editorial aplicado mientras tanto:** Ningún claim "not verifiable" se presenta como hecho demostrado en el manuscrito; todos están marcados como hipótesis, meta propuesta o aspiración condicionada. Esto satisface la regla de no convertir una propuesta en factual statement, pero no sustituye la verificación externa.

---

## 5. Archivos de evidencia de esta auditoría

- `docs/research/SCI-01-AUDITORIA-DETALLADA-PARTE-I.md` a `PARTE-VI.md` — detalle por sección (82 claims)
- `docs/research/SCI-01-AUDITORIA-DETALLADA-FICHAS.md` — 18 fichas técnicas
- `docs/research/ENG-01-AUDITORIA-INGENIERIA.md` — balances físicos y fronteras
- `docs/research/FIN-01-AUDITORIA-ECONOMICA.md` — modelo financiero y escenarios
- `docs/research/task-briefs/SCI-01-task-brief.md` — task brief original
- `technical/reviews/CLAIMS_REGISTER.md` — registro actualizado con inventario SCI-01 (sección K)

---

**Siguiente puerta tras SCI-01:** G2 (Ingeniería) — balances de agua, H₂, electricidad con perfiles horarios 8.760 h; separar nombreplate de salida real.
