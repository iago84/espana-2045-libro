# EIR-FLOW — Diagramas funcionales y balances de materia y energía

**Versión:** 0.1 · **Estado:** balance de cribado, no simulación horaria.

## 1. Diagrama funcional

```mermaid
flowchart TD
  SEA[Mar / toma distribuida] --> INTAKE[Rejas y pretratamiento]
  RAIN[Lluvia / cubiertas] --> RAIN_T[Filtrado y primera lluvia]
  REUSE[Aguas recuperadas] --> REUSE_T[Tratamiento terciario]
  INTAKE --> RO[Ósmosis inversa]
  RO --> BRINE[Salmuera: control y emisario]
  RO --> WRAW[Agua producto]
  RAIN_T --> WRAIN[Depósito lluvia]
  REUSE_T --> WREUSE[Depósito regenerada]
  WRAW --> WQUAL[Remineralización / calidad]
  WQUAL --> CIST[Cisternas segregadas]
  CIST --> USERS[Municipal / industria / agricultura]
  CIST --> UPW[Agua ultrapura]
  UPW --> H2[Electrólisis]
  REN[PV / eólica / solar térmica] --> EMS[Microred / EMS]
  EMS <--> BESS[BESS]
  EMS --> LOADS[RO / bombas / auxiliares]
  EMS --> H2
  H2 --> H2COND[Secado / compresión]
  H2COND --> H2STORE[Almacenamiento H2]
  H2STORE --> H2LOG[Expedición / cliente / respaldo]
  H2 --> O2[Oxígeno: acondicionar solo con demanda]
  LOADS --> HEAT[Calor recuperable]
  H2 --> HEAT
  HEAT --> THERM[Almacenamiento / uso térmico]
```

## 2. Agua de electrólisis: evitar sobredimensionamiento

Base de cálculo heredada: electrolizador 100 MW, 6.000 h/año, 52 kWh/kg H₂.
- Electricidad: 600.000 MWh/año.
- H₂: 600.000.000 kWh / 52 = 11.538.462 kg/año.
- Agua de proceso: 17–22 L/kg = 196.154–253.846 m³/año, o 537–696 m³/día como promedio anual.

Una SWRO de 20.000 m³/día al 95% de disponibilidad produce 6,935 hm³/año. Es entre 27 y 35 veces la demanda de agua del electrolizador según la comparación de promedios; por ello debe existir demanda municipal/industrial adicional o reducirse el tamaño de desalación.

## 3. Desalación

Para 20.000 m³/día nominales y 95% de disponibilidad:
- producción anual: 6,935 millones m³.
- con consumo específico de cribado 3,5–4,9 kWh/m³ (base heredada de la ficha SWRO; frontera exacta de planta y auxiliares a confirmar): 24,27–34,0 GWh/año.
- la toma debe dimensionarse con recuperación de RO, calidad de agua, lavado, retrolavado y disponibilidad; no aplicar un único factor sin diseño de proceso.

La energía de captación y transporte hasta clientes puede elevar el consumo total. La cifra no incluye necesariamente bombeo de largas conducciones.

## 4. Captación distribuida

Caudal medio de producto a 20.000 m³/d = 833 m³/h. Con recuperación de membranas del 45% como hipótesis de cribado, alimentación aproximada = 1.852 m³/h y salmuera = 1.019 m³/h, antes de ajustes por disponibilidad y diseño. Distribuir tomas no cambia el balance de masa: reduce vulnerabilidad si la hidráulica, la calidad y el entorno permiten varios ramales.

## 5. Hidrógeno, oxígeno y calor

- H₂ teórico anual: 11.538 t.
- O₂ estequiométrico teórico: aproximadamente 8 kg por kg H₂, unos 92.300 t/año. No asumir venta: requiere pureza, compresión, almacenamiento, demanda y permisos.
- agua estequiométrica ideal ≈ 9 kg/kg H₂; el agua de proceso real incluye purgas y tratamiento.
- el calor de electrólisis y compresión solo se contabiliza como recuperable si existe temperatura, perfil horario y usuario compatibles.

## 6. Electricidad del sistema

Demanda anual conocida preliminar:
- electrólisis: 600 GWh/año;
- SWRO: 24,27–34,0 GWh/año (frontera de planta preliminar);
- compresión logística: mantener cálculo específico según presión, caudal y ciclo; no duplicar compresión del buffer;
- bombas de captación, distribución, auxiliares, tratamiento, refrigeración, iluminación y conversión: pendientes de ingeniería.

No sumar producción FV nominal y energía eólica nominal como si fueran energía firme. Se requiere simulación de 8.760 horas con series meteorológicas, degradación, restricciones de red, rampas, mínimos técnicos, almacenamiento y reserva.

## 7. Calidad y segregación de agua

Separar físicamente y por instrumentación:
- agua marina de alimentación;
- permeado RO;
- agua remineralizada potable;
- agua industrial;
- agua ultrapura para electrolizador;
- lluvia;
- agua regenerada;
- agua contra incendios.

Evitar conexiones cruzadas; instalar prevención de retorno, puntos de muestreo y gestión de contaminantes.

## 8. Salmuera y residuos

La salmuera no es automáticamente un producto comercial. Evaluar dilución, difusor, corrientes, hábitats, temperatura, antiincrustantes y acumulación local. La recuperación de sales/minerales solo se incluye en ingresos tras análisis químico, balance energético, mercado y evaluación ambiental.

## 9. Requisito de modelo horario

El siguiente modelo debe simular 8.760 horas con:
- perfiles horarios de demanda de agua y H₂;
- irradiación, temperatura, viento y olas;
- disponibilidad de tomas y planta;
- potencia FV/eólica y limitaciones de red;
- despacho de RO, electrolizador, BESS y almacenamiento;
- estado de carga, eficiencia y degradación;
- restricciones de rampas y mínimos técnicos;
- cortes y escenarios de estrés P50/P90.

No se declarará autonomía ni coste nivelado hasta disponer de este modelo y datos de emplazamiento.
