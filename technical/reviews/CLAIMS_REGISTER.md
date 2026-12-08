# Registro de afirmaciones cuantitativas y técnicas pendientes de evidencia

**Estado:** backlog de auditoría; ninguna cifra de esta tabla queda validada por el mero hecho de aparecer en el manuscrito.  
**Regla:** no sustituir una cifra por otra sin conservar fuente, fecha, unidad, definición y método.

## A. Macroeconomía y demografía

| Afirmación actual | Documento | Evidencia necesaria | Fuente primaria prioritaria | Estado |
|---|---|---|---|---|
| Población 48,6–49,0 M | Manuscrito, módulo 1.1 | Población residente y fecha exacta | INE, Cifras de Población / Estadística Continua de Población | Pendiente |
| Deuda pública >101–105% PIB | Manuscrito, módulo 1.1 | PDE, periodo, deuda bruta consolidada y denominador | Banco de España / Eurostat | Pendiente |
| Productividad 90–93% Eurozona | Manuscrito, módulo 1.1 | Indicador elegido (por hora/ocupado), PPS, año y área de comparación | Eurostat / INE | Pendiente |
| I+D 1,45–1,50% PIB | Manuscrito, módulo 1.1 | Gasto interior bruto en I+D / PIB y año | INE / Eurostat | Pendiente |
| Dependencia energética 67–70% | Manuscrito, módulo 1.1 y 4.2 | Definición Eurostat de dependencia, energía primaria/final y año | Eurostat Energy Balances / MITECO | Pendiente |
| >70% del territorio en riesgo de desertificación | Manuscrito, módulo 1.1 | Definición cartográfica, escenario y año de referencia | MITECO / Inventario Nacional de Erosión de Suelos / AEMA | Pendiente |

## B. Energía, agua e instalaciones

| Afirmación actual | Documento | Evidencia necesaria | Fuente primaria prioritaria | Estado |
|---|---|---|---|---|
| Recuperador ERD devuelve hasta 95% de energía de salmuera | Catálogo, planta 02 | Definir eficiencia del dispositivo, configuración, presión y punto de medida | Manuales técnicos de fabricantes + publicaciones revisadas por pares | Pendiente |
| Ósmosis inversa marina a 55–70 bar | Catálogo, planta 02 | Rango por salinidad, temperatura, recuperación y diseño | IDAE / desalination research / documentación técnica | Pendiente |
| LCOH objetivo <3 €/kg en 2035 | Catálogo, planta 01 | Sistema, electricidad, factor de carga, CAPEX, coste financiero, agua, compresión y frontera de entrega | IEA / IRENA / JRC / Comisión Europea | Pendiente |
| ~8 kg O₂ por kg H₂ | Catálogo, planta 04 | Estequiometría teórica frente a producción real y pureza | Literatura técnica de electrólisis / normas industriales | Pendiente |
| Mezcla de H₂ del 5–20% en red de gas | Catálogo, planta 01 | Porcentaje en volumen o energía, red, materiales, equipos, regulación y usos finales | ENAGAS / MIBGAS / normas UNE-EN / regulación UE | Pendiente |
| Litio, magnesio y cloro recuperables de salmuera | Catálogo, planta 23 | Concentración, recuperación, reactivos, pureza, coste y residuo final | Publicaciones revisadas por pares / proyectos demostradores | Pendiente |
| Hierro-aire para almacenamiento de días | Catálogo, planta 31 | Tecnología concreta, duración, eficiencia, ciclos, degradación y estado comercial | Fabricantes + estudios independientes + DOE / NREL | Pendiente |
| Almacenamiento por gravedad de semanas | Catálogo, plantas 10 y 31 | Tecnología, potencia/energía, eficiencia, emplazamiento y evidencia de operación | Estudios independientes y proyectos demostradores | Pendiente |
| WEC + ósmosis inversa en boya integrada | Catálogo, planta 24 | Potencia, disponibilidad, mantenimiento, calidad de agua y coste nivelado | Ocean Energy Europe / literatura revisada por pares | Pendiente |

## C. Modelo financiero y metas nacionales

| Afirmación actual | Documento | Evidencia necesaria | Fuente primaria prioritaria | Estado |
|---|---|---|---|---|
| Inversión total 380.000 M€ (2026–2045) | Módulo 4.2 / JSON | Modelo bottom-up por proyecto, año de precios, contingencia y calendario | Modelo propio reproducible + estadísticas oficiales de inversión | Pendiente |
| Media 19.000 M€/año | Módulo 4.2 | Coherencia aritmética con inversión y horizonte temporal | Cálculo reproducible | Pendiente |
| ROI sectoriales 2,5x–5,0x | Módulo 4.2 | Definición ROI, flujos, descuento, horizonte, externalidades y contrafactual | Modelo propio con sensibilidad y revisión independiente | Pendiente |
| Multiplicador agregado >3,1x | Módulo 4.2 | Método de agregación, doble contabilización y evidencia causal | Modelo macroeconómico documentado | Pendiente |
| Liberar 18.000–25.000 M€/año mediante reasignación del 3–4% | Módulo 4.1 | Base presupuestaria, perímetro, partidas realmente discrecionales y coste de oportunidad | IGAE / Presupuestos Generales / AIReF | Pendiente |
| Deuda pública ≤60% PIB en 2045 | Módulos 4.2 y 5.2 | Trayectoria de saldo primario, crecimiento, tipos, deuda inicial y shocks | Banco de España / AIReF / Comisión Europea + modelo fiscal | Pendiente |
| Agua desalinizada y regenerada >3.500 hm³/año | Módulo 4.2 | Separar desalación y regeneración, capacidad instalada y producción efectiva | MITECO / organismos de cuenca / operadores | Pendiente |
| Cuota ferroviaria de mercancías ≥20% | Módulos 3.2 y 4.2 | Definición modal, toneladas-km y comparabilidad territorial | MITMA / Eurostat | Pendiente |

## D. Reglas para cerrar una fila

Una fila solo podrá pasar a **verificada** cuando:
1. Se localice una fuente primaria o evidencia técnica independiente adecuada.
2. La definición de la fuente coincida con la afirmación o se documente la diferencia.
3. El dato tenga fecha y unidad.
4. Se conserve URL, título, fecha de consulta y fragmento relevante.
5. Se documente cualquier conversión o cálculo.
6. Se indique incertidumbre y límites de aplicación.

Estados permitidos: `pendiente`, `en_revision`, `verificada`, `corregida`, `retirada`.

## E. No confundir madurez tecnológica con madurez del proyecto

Cada instalación debe registrar por separado:
- madurez de cada componente;
- madurez de la integración completa;
- existencia de demostrador operativo;
- evidencia de rendimiento en condiciones reales;
- madurez comercial y disponibilidad de proveedores;
- permisos, aceptación social y viabilidad del emplazamiento.

Un componente comercial no convierte automáticamente en comercial una instalación integrada que combina varias tecnologías.
