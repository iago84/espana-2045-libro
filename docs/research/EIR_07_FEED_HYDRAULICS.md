# EIR-01A — FEED conceptual de captación marina e hidráulica

**Versión:** 0.1 · **Fecha:** 2026-12-08 · **Madurez:** cálculo paramétrico de cribado. No es diseño constructivo ni autorización marítima.

## 1. Objetivo

Comparar una captación convencional de gran conducción con una captación distribuida por paneles de tomas sumergidas y colectores segmentados. El objetivo es continuidad de servicio y mantenibilidad, no afirmar que más tomas siempre consumen menos energía o tienen menor impacto.

## 2. Base de dimensionamiento de referencia

Se toma la EIR-I con SWRO de 20.000 m³/día de producto y recuperación de membrana del 45%:
- Producto: 833,3 m³/h.
- Alimentación marina estimada: 1.851,9 m³/h = 0,5144 m³/s.
- Salmuera: 1.018,5 m³/h = 0,2829 m³/s.
- Caudal medio de producto y alimentación son valores nominales de proceso; deben aplicarse disponibilidad, lavado, retrolavado y márgenes operativos en el diseño definitivo.

### Ejemplo de paneles

Con cuatro ramales iguales, cada ramal transporta aproximadamente 0,1286 m³/s. Si un ramal se aísla y los tres restantes mantienen el caudal total, cada uno pasa a 0,1715 m³/s (+33,3%). Por tanto, N+1 no significa que la planta pueda mantener caudal nominal sin comprobar diámetro, velocidad, pérdida de carga y bomba disponible con un ramal fuera de servicio.

## 3. Ecuaciones hidráulicas de cribado

- Continuidad: Q = A·v.
- Darcy–Weisbach: h_f = f·(L/D)·(v²/(2g)).
- Pérdidas singulares: h_m = ΣK·(v²/(2g)).
- Altura dinámica total: H = H_estática + h_f + h_m + H_proceso.
- Potencia eléctrica de bombeo: P = ρ·g·Q·H/η_total.

El factor de fricción depende de Reynolds y rugosidad relativa; el cálculo preliminar usa Colebrook-White o una aproximación explícita. El NPSH disponible, sumergencia, cavitación, golpe de ariete, transitorios, corrosión, bioincrustación y oleaje requieren cálculos separados.

## 4. Topología recomendada para estudiar

1. Tomas sumergidas distribuidas y de baja velocidad de aproximación.
2. Rejas/cribas accesibles y protección biológica seleccionada por evaluación ecológica.
3. Ramales con válvulas de aislamiento, purga, drenaje y puntos de medida.
4. Colector común redundante o dos colectores seccionables.
5. Cámara de bombeo con bombas de velocidad variable y configuración N+1.
6. Instrumentación por ramal: caudal, presión, diferencial de filtro, temperatura, turbidez y conductividad.
7. Lógica de operación para aislar una toma ante contaminación, algas, sedimentos o mantenimiento.

El muelle técnico es una plataforma de inspección y mantenimiento. No debe convertirse en soporte improvisado de tuberías marinas sin comprobar oleaje, corrosión, fatiga, navegación, cimentación y cargas ambientales.

## 5. Alternativas a comparar

| Alternativa | Ventaja potencial | Limitación principal |
|---|---|---|
| Toma abierta única | Menos ramales y obra distribuida | Punto único de fallo; exposición biológica y a sólidos |
| Toma abierta multirramal | Aislamiento y mantenimiento sectorizado | Más conducciones, válvulas y puntos de corrosión |
| Pozos playeros | Filtración natural potencial | Geología y caudal disponible |
| Galería filtrante | Captación protegida | Obra civil y condiciones del sustrato |
| Toma mixta | Flexibilidad y contingencia | Mayor CAPEX y complejidad operativa |

## 6. Datos imprescindibles para FEED de emplazamiento

Batimetría, geotecnia costera, corrientes, oleaje y temporales, mareas, sedimentos, temperatura, salinidad, calidad microbiológica, blooms algales, biodiversidad, navegación, concesiones, trazado de tuberías, perfil topográfico, cotas de inundación y punto de descarga de salmuera.

## 7. Entregables de ingeniería siguientes

- Memoria de cálculo hidráulico por ramal y colector.
- Curvas de sistema y curvas certificadas de bombas.
- NPSHa/NPSHr en casos normal, mínimo nivel y toma parcialmente obstruida.
- Transitorios y golpe de ariete.
- Filosofía N+1 y matriz causa-efecto.
- Evaluación de captación y emisario en modelo hidrodinámico.
- CAPEX comparativo de ciclo de vida y disponibilidad.

## 8. Herramienta reproducible

`scripts/eir_hydraulic_screen.py` calcula caudales, velocidades, pérdidas Darcy–Weisbach, pérdidas singulares y potencia de bombeo con parámetros explícitos. Es una calculadora de cribado; no sustituye un modelo hidráulico de red ni un estudio marino.
