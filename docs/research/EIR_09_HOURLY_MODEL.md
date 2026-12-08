# EIR-01C — Modelo horario 8.760 h y estrategia de despacho

**Versión:** 0.1 · **Estado:** simulador de primer orden con perfiles sintéticos. No es pronóstico meteorológico ni garantía de autonomía.

## 1. Propósito

Calcular el acoplamiento horario entre generación renovable, cargas de agua, electrolizador, BESS y almacenamiento de agua/H₂. El modelo debe evolucionar desde perfiles sintéticos de estrés a series meteorológicas y de demanda de un emplazamiento.

## 2. Frontera funcional

Entradas horarias:
- factor de capacidad FV y eólica;
- demanda eléctrica no flexible;
- demanda de agua y H₂;
- disponibilidad de red y límite de importación;
- disponibilidad de equipos y recurso.

Estados:
- estado de carga de batería;
- inventario de agua;
- inventario de H₂;
- estado operativo de equipos.

Decisiones:
- generación renovable utilizada y vertida;
- importación de red;
- carga/descarga BESS;
- producción/despacho de agua;
- potencia de electrólisis y producción de H₂;
- reducción de carga cuando hay déficit.

## 3. Política de despacho inicial

1. Satisfacer Tier 0 y Tier 1.
2. Consumir renovables locales para cargas directas.
3. Cargar BESS hasta el límite configurado y conservar reserva mínima.
4. Producir agua para reponer inventario, sin superar almacenamiento ni capacidad.
5. Modular electrolizador con la potencia restante y sus límites mínimos/máximos.
6. Importar de red dentro del límite permitido.
7. Descargar batería para déficit residual, respetando potencia y SOC mínimo.
8. Registrar energía no servida, agua no servida, H₂ no producido y vertido renovable.

Esta política es una heurística determinista, no una optimización económica. El orden de cargas podrá cambiar según contratos, coste horario y seguridad.

## 4. Perfiles de entrada

El modelo acepta CSV horario con columnas:
`hour,pv_cf,wind_cf,water_demand_m3,h2_demand_kg,other_load_mw,grid_available`.

Se requieren exactamente 8.760 filas para año no bisiesto o una variante adaptada a calendario bisiesto. Los factores de capacidad deben estar entre 0 y 1. Los perfiles sintéticos incluidos solo sirven para comprobar el funcionamiento del motor.

## 5. Indicadores

- generación renovable, autoconsumo y vertido;
- importación de red;
- energía no servida;
- producción y demanda de agua, déficit y horas de reserva;
- producción y demanda de H₂, déficit;
- ciclos equivalentes de batería, SOC mínimo/máximo;
- horas de electrolizador y factor de utilización;
- autonomía de agua y H₂;
- emisiones solo si se cargan factores horarios verificables.

## 6. Escenarios

A — Conectado: importación limitada y exportación/vertido.
B — Isla: sin importación de red.
C — Red débil: límite de importación reducido y fallos de disponibilidad.
D — Recurso adverso: series renovables P90 o stress test sintético.
E — Expansión: módulos incrementales S/M/I/X, manteniendo demanda y recursos coherentes.

## 7. Límites conocidos del prototipo

- No modela arranques, rampas, mínimos técnicos ni degradación del electrolizador.
- No resuelve hidráulica de redes ni presiones.
- No representa restricciones de calidad de agua ni salmuera.
- No optimiza costes, mercado eléctrico ni contratos.
- No representa correlaciones meteorológicas reales ni secuencias históricas extremas.
- No incluye indisponibilidades aleatorias ni mantenimiento programado.
- No certifica autonomía ni dimensiona generación.

## 8. Próxima mejora

Incorporar PVGIS/ERA5 o fuentes equivalentes con metadatos de emplazamiento, series de viento validadas, demanda real, curvas de potencia de fabricantes, modelo de batería con degradación, restricciones de proceso, precios y emisiones horarios; después comparar despacho heurístico con optimización lineal/mixta.
