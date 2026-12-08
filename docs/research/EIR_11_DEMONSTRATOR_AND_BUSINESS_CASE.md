# EIR-11 — Programa EIR-I demostradora y estrategia de negocio

**Versión:** 1.0 · 2026-12-08 · **Estado:** programa de definición, no decisión de inversión.

## 1. Decisión rectora

Desarrollar una EIR-I demostradora modular antes de plantear una red nacional. La demostradora debe probar interfaces, control, disponibilidad, balances y operación; no tiene que incorporar desde el primer día todas las tecnologías posibles.

Se proponen tres configuraciones comparables. No son tres plantas que deban construirse simultáneamente: son estudios de referencia para separar módulos universales de módulos geográficos.

## 2. Objetivos de demostración

1. Validar captación y medición de recursos.
2. Validar tratamiento y calidad del agua según uso.
3. Integrar generación, red, conversión y almacenamiento.
4. Ejecutar estrategias EMS conectadas, isla y emergencia.
5. Medir consumos auxiliares y pérdidas reales.
6. Verificar control, seguridad funcional y ciberseguridad.
7. Reconciliar el modelo de simulación con datos de operación.
8. Obtener coste unitario y disponibilidad con mediciones auditables.
9. Probar operación modular: aislamiento, mantenimiento y ampliación.
10. Demostrar un caso comercial con cliente y demanda identificables.

## 3. Tres configuraciones de referencia

### 3.1 EIR costera — agua y energía
**Objetivo:** demostrar captación marina resiliente y suministro de agua, con integración energética.

Módulos base:
- Toma distribuida o alternativa subsuperficial, según estudio.
- Pretratamiento, filtración y RO en trenes modulares.
- Gestión y descarga de salmuera con evaluación ambiental.
- Depósitos separados por calidad.
- FV/eólica contratada o in situ, conexión de red y BESS.
- EMS y medición de agua/energía.
- Electrólisis como módulo opcional, solo si hay offtake y energía competitiva.

Pruebas: pérdida de un ramal, fouling, turbidez, parada de tren RO, variación de salinidad, pérdida de red, calidad de permeado y energía específica.

### 3.2 EIR interior — agua recuperada y resiliencia
**Objetivo:** probar una estación sin desalación, basada en recursos hídricos existentes y reutilización.

Módulos base:
- Entrada de agua regenerada y/o captación pluvial.
- Tratamiento terciario/avanzado según uso, sin asumir potabilidad.
- Depósitos segregados por calidad y uso.
- Captación de lluvia y drenaje sostenible donde sea viable.
- Renovables, red y BESS.
- EMS, control de sequía y priorización de demandas.
- Bombeo solo si el emplazamiento lo justifica.
- H₂ opcional, condicionado a demanda.

Pruebas: sequía, lluvia extrema, calidad variable, corte de suministro, contaminación de una línea, almacenamiento estacional y restricciones de agua.

### 3.3 EIR industrial — energía, H₂ y servicios
**Objetivo:** validar una plataforma de suministro industrial con cliente(s) ancla.

Módulos base:
- Conexión eléctrica y contratos de suministro.
- Renovables directas/PPA, BESS y subestación.
- Electrólisis en módulos escalables.
- Tratamiento de agua de alimentación, compresión, buffer y expedición.
- Recuperación de calor útil si hay demanda térmica cercana.
- EMS, medición comercial, seguridad y mantenimiento.
- Agua de proceso solo si existe demanda/permiso.

Pruebas: factor de utilización, rampas, calidad/presión H₂, parada de electrolizador, degradación, compresores, buffer, suministro y conciliación con contrato.

## 4. Matriz de universalidad

| Función | Costera | Interior | Industrial | ¿Universal? |
|---|---|---|---|---|
| EMS/SCADA, medición, ciberseguridad | Sí | Sí | Sí | Sí, con perfiles |
| Microred, protecciones y conexión | Sí | Sí | Sí | Sí |
| BESS | Condicional | Condicional | Condicional | Módulo opcional |
| Depósitos segregados | Sí | Sí | Según agua | Función común |
| Tratamiento de agua | SWRO/pretatamiento | Regenerada/lluvia | Agua de proceso | Proceso específico |
| Captación marina | Sí | No | No salvo costa | Geográfica |
| Captación pluvial | Opcional | Relevante | Opcional | Recurso local |
| Electrólisis H₂ | Opcional | Opcional | Central | Demanda-dependiente |
| Compresión y buffer H₂ | Si H₂ | Si H₂ | Sí | H₂-dependiente |
| Calor recuperado | Según procesos | Según procesos | Relevante | Oportunidad local |
| Bombeo reversible | Raro/local | Posible | Local | Geografía-dependiente |
| Gestión de salmuera | Sí si SWRO | No | No | Solo desalación |

## 5. EIR-I: fases de demostración

- **Fase 0 — Caso de uso:** demanda, cliente, recurso, emplazamiento candidato, límites de sistema y KPI.
- **Fase 1 — Simulación:** escenarios 8.760 h, sensibilidad, balance y despacho.
- **Fase 2 — Ingeniería conceptual:** PFD, P&ID preliminar, layout, secciones, unifilares, HAZID y permisos.
- **Fase 3 — Piloto de subsistemas:** banco de pruebas de tratamiento, microred y control; no construir la planta completa si el piloto modular basta.
- **Fase 4 — FEED y financiación:** cotizaciones, CAPEX clase apropiada, OPEX, contratos y financiación.
- **Fase 5 — Construcción/commissioning:** solo tras permisos, financiación, contrato y revisión independiente.
- **Fase 6 — Operación y aprendizaje:** 12 meses de datos como mínimo deseable para estacionalidad; definir KPI y calidad de datos.

## 6. Modelo de negocio para NAIRA Studio / futura sociedad EIR

No asumir que la primera empresa debe ser propietaria de infraestructura. Separar cuatro perfiles:

1. **EIR Digital:** software de simulación, EMS, gemelo digital, reporting y optimización. Ingresos por licencia, suscripción, integración y soporte.
2. **EIR Engineering & Development:** estudios, arquitectura modular, balances, permisos, due diligence y desarrollo de proyectos. Ingresos por hitos y honorarios.
3. **EIR Integration/O&M:** integración de proveedores, puesta en marcha, mantenimiento y operación con socios acreditados. Ingresos por contrato de servicio y disponibilidad.
4. **EIR AssetCo/SPV:** vehículo que financia y posee cada activo; ingresos por venta contractual de agua, electricidad, H₂ o calor. Mayor capital, riesgo y exposición regulatoria.

### Secuencia comercial recomendada
- Etapa A: desarrollar EIR Simulator como herramienta interna y demostrador comercial.
- Etapa B: vender estudios de prefactibilidad y digital twins para clientes industriales/municipales.
- Etapa C: asociarse con ingeniería, operador de agua, instalador eléctrico y especialista H₂.
- Etapa D: seleccionar un proyecto pequeño con offtake y contrato.
- Etapa E: crear SPV solo cuando el proyecto tenga permisos, contratos, CAPEX y financiación.

## 7. Modelo económico obligatorio por estación

El modelo debe distinguir:
- CAPEX directo: equipos, obra civil, edificios, depósitos, tuberías, subestación, conexión, seguridad, instrumentación.
- CAPEX indirecto: ingeniería, dirección, permisos, propietario, contingencia, puesta en marcha.
- OPEX fijo: personal, seguros, licencias, mantenimiento fijo, alquileres.
- OPEX variable: electricidad, agua de entrada, químicos, membranas, catalizadores, consumibles, transporte, compresión, tratamiento de residuos.
- Reposición: membranas, stack de electrolizador, baterías, bombas, inversores y equipos críticos.
- Ingresos contratados: agua, energía, H₂, calor, servicios de flexibilidad, operación y software.
- Impuestos, financiación, capital circulante, IVA y calendario de cobros/pagos.

KPI:
- LCOE, LCOW y LCOH con fronteras declaradas.
- Margen EBITDA y margen operativo.
- Flujo de caja libre del proyecto y del accionista.
- VAN, TIR del proyecto, TIR del equity, payback simple y descontado.
- DSCR, deuda/capital, coste de capital, vida útil y valor residual.
- Disponibilidad, factor de utilización, energía específica y producto no servido.
- Sensibilidad a precio eléctrico, utilización, CAPEX, coste financiero, agua, demanda y precio de venta.

No usar TIR si no existe un flujo de caja completo y coherente. No sumar beneficios macroeconómicos al flujo de caja del promotor. No contar la misma electricidad como ingreso y ahorro simultáneamente.

## 8. Ejemplo de estrategia de escalado

Escalar por puertas de decisión:
1. Software y estudio sin activos propios.
2. Piloto de 10–100 kW para probar instrumentación/control o subsistema concreto, si el caso lo requiere.
3. Proyecto comercial de agua/energía de escala ajustada a demanda.
4. Módulos adicionales tras contrato de demanda.
5. Cartera multiemplazamiento con estandarización y SPV por activo.

Las cifras anteriores son rangos orientativos para estudiar, no recomendaciones de potencia ni promesas de retorno. La primera escala se define por cliente, recurso y permisos, no por un objetivo arbitrario de MW.

## 9. Criterios para elegir la primera demostradora

Puntuar, con pesos transparentes:
- Demanda y cliente ancla.
- Recurso disponible y datos históricos.
- Acceso a red y coste de conexión.
- Agua y permisos.
- Suelo, geotecnia, inundación y biodiversidad.
- Acceso logístico y proveedores.
- Complejidad regulatoria y tiempo.
- CAPEX y financiación.
- Potencial de réplica.
- Valor de aprendizaje para el simulador.

No elegir localización definitiva hasta disponer de alternativas verificadas. Vigo/Galicia puede explorarse como contexto geográfico si el usuario lo confirma como área de interés, pero no se presume parcela ni recurso concreto.
