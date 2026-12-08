# EIR-01B — Secciones arquitectónicas, cisternas y crecimiento vertical

**Versión:** 0.1 · **Fecha:** 2026-12-08 · **Madurez:** definición funcional y cargas preliminares, no cálculo estructural firmado.

## 1. Idea arquitectónica

El «estadio-cisterna» se define como una infraestructura de cubierta y plataformas técnicas sobre un conjunto de depósitos autónomos, compartimentados y mantenibles. No se propone una única cubeta gigante bajo un edificio ocupado.

### Sección funcional costera

```text
MAR        MUELLE TÉCNICO       COLECTOR        PROCESO
~~~~   [tomas T1..Tn]----[válvulas]----[cribas]----[SWRO]
                  |             |                   |
             inspección     bombeo N+1          permeado
                                                      |
                                  ┌───────────────────┴────────────┐
                                  │ depósitos separados por calidad│
                                  └───────────────┬────────────────┘
                                                  distribución
```

### Sección funcional estadio-cisterna

```text
             CUBIERTA FV / CAPTACIÓN DE LLUVIA
       ┌──────────────────────────────────────────┐
       │ sala control / laboratorio / oficinas    │  nivel +2
       ├──────────────────────────────────────────┤
       │ galerías / bandejas / pasarelas          │  nivel +1
       ├──────────────────────────────────────────┤
       │ skids RO / tratamiento / proceso ligero  │  nivel  0
       └───────────────┬──────────────────────────┘
                 losa técnica / apoyos
       ┌──────────┬──────────┬──────────┬──────────┐
       │ CIST A   │ CIST B   │ CIST C   │ CIST D   │ depósitos
       │ bruta    │ permeado │ potable  │ incendio │ a cota baja
       └──────────┴──────────┴──────────┴──────────┘
          drenaje, inspección, detección de fugas y contención
```

Esquemas funcionales, no planos a escala. Los depósitos pueden estar a nivel de suelo o semienterrados solo tras revisar geotecnia, nivel freático, flotación, inundabilidad y accesibilidad.

## 2. Cargas hidrostáticas de referencia

Para agua dulce:
- peso específico aproximado: 9,81 kN/m³;
- presión en el fondo a 5 m: 49,1 kPa;
- 100 m³ de agua: aproximadamente 100 toneladas;
- 1.000 m³ de agua: aproximadamente 1.000 toneladas.

La presión hidrostática actúa sobre paredes y fondo; las cargas de estructura, sismo, viento, terreno, empuje exterior, flotación y asentamiento se suman en las combinaciones normativas. El peso total del agua no se puede tratar como una carga puntual ni distribuir sin geometría estructural.

## 3. Tipología de cisterna

Cada depósito tendrá:
- compartimentación y posibilidad de aislamiento;
- acceso seguro, ventilación y detección;
- rebose, vaciado, drenaje y limpieza;
- control de nivel y calidad;
- prevención de conexiones cruzadas;
- protección frente a contaminación y entrada de fauna;
- instrumentación y telemetría;
- posibilidad de sustituir bombas y equipos sin vaciar toda la estación.

Las aguas brutas, permeadas, potables, industriales, regeneradas y contra incendios no compartirán depósitos sin separación física y sanitaria.

## 4. Crecimiento vertical

Se diseña desde la fase inicial:
- cimentación y estructura para cargas futuras identificadas;
- altura libre y gálibos de mantenimiento;
- bahías de montaje y retirada;
- grúa y rutas de izado;
- reserva de bandejas, tuberías y conducciones;
- pasarelas y escaleras independientes;
- sectorización contra incendios y evacuación;
- capacidad futura de subestación, cuadros y ventilación.

La verticalización preferente es de salas, control, laboratorio, galerías, pasarelas, cubiertas solares y skids ligeros compatibles. Los grandes depósitos se mantienen bajos. BESS y H₂ ocupan recintos exteriores segregados según normativa y análisis de riesgos.

## 5. Matriz de comprobaciones estructurales

| Elemento | Comprobaciones |
|---|---|
| Cimentación | capacidad portante, asientos, licuefacción cuando proceda, nivel freático |
| Depósitos | presión hidrostática, fisuración, estanqueidad, flotación, sismo |
| Estructura elevada | peso propio, sobrecargas, viento, sismo, vibración |
| Cubierta FV | viento, corrosión, drenaje, mantenimiento y fuego |
| Pasarelas | carga de uso, vibración, evacuación, accesibilidad |
| Interfaces | juntas, dilatación, asentamiento diferencial y compatibilidad química |

## 6. Normativa y validación

El diseño deberá verificarse por técnicos competentes conforme al marco español y europeo aplicable: Código Estructural, CTE en lo que corresponda, Eurocódigos y anexos nacionales, normativa de depósitos/instalaciones, seguridad contra incendios, accesibilidad, prevención de riesgos y normativa de agua potable. La aplicabilidad concreta depende del uso y clasificación de cada edificio.

## 7. Herramienta reproducible

`scripts/eir_structural_screen.py` calcula masa de agua, peso y presión hidrostática para geometrías rectangulares sencillas. No dimensiona armaduras, espesores, cimentaciones ni uniones; no es apta para construir sin proyecto y revisión profesional.
