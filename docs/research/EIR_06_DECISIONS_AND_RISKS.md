# EIR-DECISIONS — Registro de decisiones, riesgos y siguientes estudios

**Versión:** 0.1 · 2026-12-08.

## Decisiones adoptadas para el concepto

| ID | Decisión | Motivo | Estado |
|---|---|---|---|
| EIR-D01 | Campus modular, no edificio monolítico | continuidad y ampliación | adoptada conceptualmente |
| EIR-D02 | Estadio-cisterna como núcleo arquitectónico, depósitos segregados | identidad y almacenamiento distribuido | condicionada a geotecnia/estructura |
| EIR-D03 | Grandes depósitos bajos; verticalización de procesos ligeros | cargas hidrostáticas y seguridad | adoptada como regla de diseño |
| EIR-D04 | Captación marina multirramal con aislamiento y redundancia | reducir punto único de fallo | alternativa por comparar |
| EIR-D05 | Electrolizador flexible, no carga base rígida | acoplamiento renovable | requiere fabricante y modelo horario |
| EIR-D06 | Autonomía definida por servicios y duración | evitar afirmaciones vagas | adoptada |
| EIR-D07 | Cuatro escalas S/M/I/X | catálogo repetible | rangos de cribado |
| EIR-D08 | CAPEX de conjunto excluye generación renovable y red | transparencia de frontera | adoptada |

## Riesgos principales

1. **Desajuste agua-demanda:** una SWRO de 20.000 m³/d supera ampliamente el agua necesaria para el electrolizador de 100 MW. Mitigación: dimensionar por demanda conjunta contratada.
2. **Subestimación energética:** PV nominal no equivale a energía firme. Mitigación: simulación 8.760 h y P90.
3. **Impacto de toma y salmuera:** captación distribuida puede ampliar huella marina y mantenimiento. Mitigación: comparar alternativas, modelizar corrientes y ecología.
4. **Falsa autonomía:** BESS de 4h no cubre semanas sin recurso. Mitigación: autonomía por tiers y escenario multidiario.
5. **Verticalización insegura:** cargas de depósitos, H₂ y BESS. Mitigación: separar riesgos y cálculo estructural.
6. **CAPEX incompleto:** allowances no incluyen renovables, conexión y obra marina completa. Mitigación: FEED y estimación independiente.
7. **Mercado H₂ incierto:** capacidad instalada sin cliente puede quedar infrautilizada. Mitigación: offtake previo.
8. **Permisos y territorio:** costa, agua, biodiversidad, red y urbanismo. Mitigación: GIS y due diligence.
9. **Complejidad operacional:** integrar agua, energía y gases aumenta interfaces. Mitigación: arquitectura de control, redundancia y formación.
10. **Subproductos sin mercado:** O₂, sales y minerales. Mitigación: ingresos cero en modelo base hasta contratos.

## Próximos trabajos

- EIR-GIS: criterios espaciales y mapa de candidatos por tipología.
- EIR-HYD: hidráulica de toma distribuida, pérdidas, NPSH, golpe de ariete y configuración N+1.
- EIR-STR: cargas, secciones, cimentación, flotación y expansión vertical.
- EIR-EMS: modelo horario 8.760 h y lógica de despacho.
- EIR-COST: cotizaciones y estimación CAPEX/OPEX con frontera EPC.
- EIR-PILOT: seleccionar un emplazamiento demostrador con demanda y socio offtaker.
- EIR-SAFETY: HAZID/HAZOP, ATEX, incendios, presión, agua potable y seguridad funcional.

## No-go conditions

No avanzar a FEED si no existe:
- demanda verificable y usuarios;
- recurso hídrico/energético sostenible;
- ruta de captación y salmuera autorizable;
- conexión eléctrica o plan de isla técnicamente demostrable;
- parcela y geotecnia preliminar;
- ruta de permisos;
- presupuesto completo con contingencia;
- plan de operación y mantenimiento.
