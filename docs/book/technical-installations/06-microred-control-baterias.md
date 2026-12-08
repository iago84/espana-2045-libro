# Ficha técnica 06 — Centro de control de microred y almacenamiento

**ID heredado:** 06  
**Estado de la ficha:** especificación conceptual; pendiente de prefactibilidad y validación específica.

## Función
Coordinar generación distribuida, demanda flexible y almacenamiento para mejorar resiliencia y operación local.

## Entradas
Solar/eólica/otras fuentes; red o respaldo; baterías; sistemas de control y comunicaciones.

## Salidas
Electricidad gestionada; servicios de flexibilidad; datos de operación; calor residual según tecnología.

## Madurez tecnológica
Baterías y controladores: comerciales; microred autónoma integrada: aplicación específica y diseño de ingeniería.

## Variables de dimensionamiento y KPI
MW; MWh; duración; eficiencia; respuesta; disponibilidad; cargas críticas cubiertas; energía no servida; pérdidas; ciclos; ciberseguridad.

## Riesgos y límites
Riesgos: protecciones mal coordinadas, ciberataques, incendio, isla no intencionada, dependencia de comunicaciones y baterías degradadas.

## Puertas de viabilidad
Estudio de cortocircuito y protecciones, normativa de conexión, plan de operación/isla, ciberseguridad OT y protocolo de emergencia.

## Notas de integridad técnica
Diferenciar almacenamiento detrás del contador, conectado a red y respaldo; no sumar potencia duplicada.
## Datos todavía no disponibles

No se asignan capacidad nominal, localización definitiva, CAPEX, OPEX, coste unitario ni producción prevista sin estudio de ingeniería, datos de recurso, permisos, conexión y contratos. Esta ficha no constituye proyecto ejecutivo ni autorización administrativa.

## Datos técnicos cuantitativos (súmulos ilustrativos — verificar contra NAIRA-EIR-SIMULATOR y fuentes reales)

| Campo | Valor | Unidad | Origen | Calidad de dato |
|-------|-------|--------|--------|-----------------|
| Capacidad instalada | 80 | MWh | NAIRA-EIR coastal_eir battery | illustrative |
| Potencia carga máxima | 20 | MW | NAIRA-EIR coastal_eir battery | illustrative |
| Potencia descarga máxima | 20 | MW | NAIRA-EIR coastal_eir battery | illustrative |
| Eficiencia carga | 0,95 | fracción | NAIRA-EIR coastal_eir battery | illustrative |
| Eficiencia descarga | 0,95 | fracción | NAIRA-EIR coastal_eir battery | illustrative |
| Utilización | 0,30 | fracción | supuesto | illustrative |
| Disponibilidad | 0,95 | fracción | supuesto | illustrative |
| CAPEX | 250.000 | €/MWh | supuesto | illustrative |
| OPEX anual | 15.000 | €/MWh/año | supuesto | illustrative |
| Precio de venta electricidad | 0,12 | €/kWh | supuesto | illustrative |
| Vida útil | 15 | años | supuesto | illustrative |
| WACC | 9 | % | supuesto | illustrative |
| Salidas | electricidad gestionada, servicios de flexibilidad, datos de operación | — | ficha técnica | supported |
| Entradas | solar/eólica, red o respaldo, baterías, sistemas de control | — | ficha técnica | supported |
