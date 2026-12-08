# EIR-ARCH — Arquitectura modular, muelles y crecimiento vertical

**Versión:** 0.1 · 2026-12-08 · **Madurez:** conceptual.

## 1. Criterio arquitectónico

Diseñar un campus industrial modular con núcleo de cisternas y procesos, patios de seguridad separados y expansión en bandas. Evitar el edificio monolítico: una parada o ampliación no debe inutilizar todos los servicios.

## 2. Plano funcional por bandas

| Banda | Contenido | Interfaz |
|---|---|---|
| A — Recurso | captación marina, lluvia, agua recuperada | colectores de entrada |
| B — Agua | pretratamiento, RO, remineralización, UV | depósitos por calidad |
| C — Energía | PV, solar térmica, eólica, transformadores | bus AC/DC y EMS |
| D — Conversión | electrólisis, tratamiento ultrapuro, compresión | H₂/O₂/agua/calor |
| E — Almacenamiento | cisternas, BESS y H₂ en patios separados | colectores y control |
| F — Logística | expedición, carga, tuberías, conexión de red | clientes y redes |
| G — Control | SCADA, laboratorio, mantenimiento, seguridad | toda la estación |

## 3. Muelles de captación distribuida

### Configuración candidata
- 3–6 ramales de toma independientes para una estación industrial, número final calculado hidráulica y ambientalmente.
- Cabezas de toma sumergidas con rejilla de baja velocidad y protección contra organismos.
- Colector marino segmentado, válvulas de aislamiento y puntos de purga/limpieza.
- Bombas en configuración N+1, variadores de frecuencia y alimentación eléctrica redundante.
- Sensores de nivel, presión, caudal, temperatura, turbidez, conductividad y diferencial de filtros.
- Pasarela/muelle de inspección cuando la exposición al oleaje y navegación lo permita.

No se propone una malla superficial de tuberías abiertas ni una red de tomas que pueda atrapar fauna. Los paneles se interpretan como «paneles de captación»: conjuntos de módulos/tomas y colectores, no placas planas que filtren el mar por sí solas.

### Comparación de alternativas
1. Toma abierta convencional: simple y de alto caudal, pero expuesta a organismos, algas, sólidos y condiciones marinas.
2. Toma subsuperficial/pozos playeros: prefiltración natural potencial y menor impacto de arrastre; limitada por geología, permeabilidad y capacidad.
3. Galería filtrante: buena integración si hay sustrato adecuado; inversión civil y geotecnia pueden ser elevadas.
4. Panel de tomas distribuidas: redundancia y mantenimiento sectorizado; más conducciones, válvulas, inspección y potenciales puntos de corrosión.

La selección debe usar coste de ciclo de vida, impacto ecológico, disponibilidad, pérdida de carga, calidad del agua, resiliencia a temporales y mantenimiento. No se selecciona una alternativa sin estudio del emplazamiento.

## 4. Estadio-cisterna

El estadio-cisterna es una cubierta técnica de gran luz o campus de cubierta modular sobre depósitos separados. Puede incorporar:
- marquesinas FV y captación de lluvia;
- zona pública solo si existe separación física y análisis de riesgo;
- laboratorios, control y talleres en niveles superiores;
- galerías de tuberías y bandejas registrables;
- cisternas modulares a nivel de suelo/semienterradas;
- depósitos elevados pequeños para presión de servicio, no para almacenar grandes reservas.

### Cargas y geometría
La presión hidrostática crece con profundidad: p = ρ g h. Cada metro de columna de agua equivale aproximadamente a 9,81 kPa. Los depósitos deben comprobar cargas de agua, peso propio, sobrecargas, flotación, sismo, viento, asentamiento diferencial, empujes del terreno y fallo progresivo. El volumen bruto geométrico no equivale al volumen operativo útil.

## 5. Crecimiento vertical planificado

Cada estación tendrá un «vertical growth envelope»:
- altura máxima urbanística y aeronáutica;
- cargas futuras reservadas;
- capacidad de cimentación y estructura;
- huecos de montaje y retirada de equipos;
- grúas y rutas de izado;
- corredores de tuberías y bandejas con conexiones ciegas;
- subestación, protecciones y potencia reservada;
- sectorización contra incendios y evacuación;
- espacio para ampliar tratamiento y almacenamiento.

### Qué puede crecer verticalmente
- salas de control y laboratorio;
- módulos de membranas y skids industriales ligeros;
- plataformas de mantenimiento;
- inversores y electrónica en salas apropiadas;
- captación solar sobre cubiertas y marquesinas.

### Qué no debe apilarse sin justificación
- cisternas masivas;
- baterías en plantas ocupadas sin diseño específico;
- almacenamiento de hidrógeno sobre zonas de público;
- equipos de alta presión junto a salas de control;
- depósitos de agua encima de equipos críticos sin contención y análisis de rotura.

## 6. Secciones tipo

- **Sección A-A costera:** toma marina → colector → pretratamiento → RO → depósito de permeado → distribución.
- **Sección B-B estadio:** marquesina PV → cubierta técnica → salas de proceso → galerías → cisternas bajas compartimentadas.
- **Sección C-C patio energético:** subestación → BESS segregado → electrolizador → compresión → almacenamiento H₂ con distancias y ventilación calculadas.
- **Sección D-D crecimiento:** módulo inicial, bahía futura vacía, stub-outs, cimentación preparada y ampliación superior de equipos ligeros.

## 7. Criterios de diseño posteriores

Requiere anteproyecto arquitectónico y estructural con topografía, geotecnia, sismicidad, viento, inundabilidad, salinidad/corrosión, incendio, accesibilidad, operación y mantenimiento. Este documento no sustituye cálculo firmado ni normativa aplicable.
