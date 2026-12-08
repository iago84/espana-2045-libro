# PLANT-01A — Base de diseño preliminar: electrólisis renovable

**Estado:** caso de referencia conceptual cuantificado; no es diseño de ingeniería ni oferta comercial.  
**Base:** 100 MW eléctricos nominales, electrólisis alcalina o PEM; evaluación separada por proveedor.

## 1. Servicio y frontera

Producción de hidrógeno gaseoso a la salida del sistema de electrólisis. La frontera incluye rectificación, balance de planta, tratamiento de agua, refrigeración y auxiliares eléctricos de proceso cuando estén incluidos en el consumo específico. No incluye compresión final, almacenamiento, transporte ni dispensado, que se contabilizan aparte.

## 2. Caso de referencia y balance

| Parámetro | Valor de diseño | Naturaleza |
|---|---:|---|
| Potencia nominal AC | 100 MW | Hipótesis de escala |
| Horas equivalentes a plena carga | 4.000 / 6.000 / 8.000 h/año | Escenarios, no predicción |
| Consumo específico del sistema | 52 kWh/kg H₂ | Caso central; validar garantía de proveedor |
| Producción anual | 7.692 / 11.538 / 15.385 t H₂/año | Cálculo |
| Electricidad anual | 400 / 600 / 800 GWh/año | Cálculo |
| Agua de alimentación total | 17–22 L/kg H₂ | Rango publicado para alimentación y pretratamiento; refrigeración aparte según diseño |
| Agua anual | 131–169 / 196–254 / 262–338 mil m³/año | Cálculo para los tres escenarios |
| Oxígeno teórico | 8 kg O₂/kg H₂ | Estequiometría, no producción vendible garantizada |
| Calor residual | No acreditado | Requiere balance térmico y nivel de temperatura |

Cálculo central a 6.000 h/año:
- Electricidad: 100 MW × 6.000 h = 600.000 MWh.
- H₂: 600.000.000 kWh / 52 kWh/kg = **11.538.462 kg/año**.
- Agua de proceso: 196.000–254.000 m³/año, antes de añadir necesidades específicas de refrigeración, limpieza y servicios.
- O₂ teórico: aproximadamente **92.300 t/año**; no computar ingreso ni crédito ambiental sin recuperación, secado, compresión, pureza, almacenamiento, cliente y análisis de sustitución real.

## 3. Operación y flexibilidad

La utilización de 4.000, 6.000 u 8.000 horas no es intercambiable: modifica producción, coste fijo por kg, degradación, mantenimiento y necesidad de almacenamiento. Debe simularse con series horarias de generación renovable, precio/curtailment, restricciones de red, consumo mínimo estable, rampas, arranques y disponibilidad. No se puede asumir simultáneamente electricidad barata, factor de carga alto y adicionalidad renovable sin demostrarlo.

## 4. Tecnología y madurez

Alcalina y PEM son tecnologías comerciales. La elección debe evaluarse con eficiencia de sistema, rango de carga, presión de salida, dinámica, vida de stack, consumo de agua, degradación y cadena de suministro. SOEC tiene mayor eficiencia potencial cuando existe calor útil de alta temperatura, pero su madurez e integración no deben equipararse automáticamente a alcalina/PEM. AEM no debe usarse como base de despliegue masivo sin evidencia comercial equivalente.

TRL: no se asigna un número único a la instalación. La tecnología de stack puede ser comercial; el conjunto renovable-electrolizador-agua-compresión-almacenamiento-demanda es una integración específica pendiente de demostración.

## 5. Compresión y sistema downstream

La salida a 20–30 bar no equivale a suministro a 200, 350 o 500 bar. La compresión debe dimensionarse desde la presión real del electrolizador, caudal horario y destino. La fuente del Gobierno británico estima alrededor de 2,41 kWh/kg para compresión desde 30 a 500 bar en su escenario de referencia; se trata de un supuesto de estudio, no de garantía universal. Incluir compresores redundantes, refrigeración, secado, filtración, almacenamiento intermedio, medición y pérdidas.

## 6. CAPEX/OPEX — método requerido

No se asigna un coste total en euros sin fecha de oferta, alcance y localización. El CAPEX debe desglosarse en stack, rectificadores, transformadores, tratamiento de agua, refrigeración, compresión, almacenamiento, obra civil, edificios, conexión, ingeniería, EPC, contingencia y costes del propietario. Separar €/kW de electrólisis y coste total de planta. OPEX: electricidad (principal variable), agua/reactivos, personal, mantenimiento, reposición de stacks, compresores, seguros y conexión. Comparar escenarios de utilización y coste de electricidad con sensibilidad.

## 7. Riesgos y permisos

- Acceso y conexión, permisos de industria y evaluación ambiental.
- Agua con concesión/contrato y balance de cuenca; desalación no elimina el permiso de captación y vertido.
- ATEX, equipos a presión, detección de fugas, ventilación, separación de áreas y plan de emergencia.
- Adicionalidad, correlación temporal/geográfica y certificación del hidrógeno renovable conforme a normativa UE aplicable.
- Demanda y offtake firmes; no dimensionar solo por objetivo nacional.

## 8. Puerta de prefactibilidad

Avanzar únicamente con: perfil horario de electricidad; garantía de consumo específico y degradación; análisis de agua; demanda contratada; presión/pureza de entrega; layout de seguridad; conexión; permisos; cotización EPC comparable y modelo financiero con reposición de stacks.

## Fuentes técnicas

- Enagás, Observatorio Tecnológico del Hidrógeno, *Water resources and integration of electrolysis into the power system* (2025): 9 L/kg estequiométricos y 17–22 L/kg para consumo de agua de proceso: https://www.enagas.es/content/dam/enagas/en/files/transicion-energetica/red-hidrogeno/observatorio-tecnologico-hidrogeno/summary-report-electrolysis-oth-eng-dic2025.pdf
- IRENA, *Innovation Landscape for Smart Electrification* (2023), tabla de tecnologías, eficiencias y madurez: https://www.irena.org/-/media/Files/IRENA/Agency/Publication/2023/Jun/IRENA_Innovation_landscape_smart_electrification_2023.pdf
- IRENA, indicadores de consumo de electricidad por kg de H₂: https://www.irena.org/-/media/Files/IRENA/Agency/Publication/2022/Mar/IRENA_Tech_Innovation_Indicators_2022.pdf
- UK DESNZ, *Hydrogen Transport and Storage Cost Report*, compresión: https://assets.publishing.service.gov.uk/media/659e600b915e0b00135838a6/hydrogen-transport-and-storage-cost-report.pdf

**Decisión:** caso base cuantificado para prefactibilidad; no hay emplazamiento, presupuesto ni viabilidad de inversión demostrados.
