# Revisión técnica inicial — ciclo físico, agua, hidrógeno y almacenamiento

**Fecha de corte:** 8 de diciembre de 2026.  
**Estado:** revisión preliminar de coherencia y madurez; no es una ingeniería de detalle ni una certificación de proyecto.

## 1. Hallazgos principales

### 1.1 Recuperación de energía en ósmosis inversa (ERD)
**Texto actual:** «el recuperador de energía devuelve hasta el 95% de la energía de la salmuera».

**Evaluación:** el orden de magnitud del 95% puede corresponder a la eficiencia de transferencia de presión de un intercambiador isobárico, no al 95% de toda la energía consumida por la desaladora ni al 95% de toda la energía contenida en la salmuera como magnitud universal.

Una revisión técnica publicada en *Frontiers in Sustainable Cities* recoge eficiencias del orden del 95–97% para cámaras isobáricas, y ahorros energéticos del 25–40% frente a configuraciones sin ERD. La eficiencia del dispositivo y el consumo específico de la planta son magnitudes diferentes.

**Acción editorial:** cambiar la frase por una formulación del tipo: «los intercambiadores isobáricos modernos pueden transferir alrededor del 95–97% de la presión hidráulica del concentrado bajo condiciones de diseño; el ahorro neto de la planta depende de recuperación, caudales, salinidad, bombas, pretratamiento y auxiliares».

Fuente: https://www.frontiersin.org/journals/sustainable-cities/articles/10.3389/frsc.2020.00009/full

### 1.2 Agua requerida por electrólisis
**Texto actual:** el electrolizador requiere aproximadamente 9–15 L/kg H₂ sumando tratamiento.

**Evaluación:** la estequiometría requiere aproximadamente 9 kg de agua por kg de H₂. La IEA estima unos 10 L/kg H₂ de agua de alimentación y un consumo total de 30–70 L/kg H₂ al incluir refrigeración, según tecnología y clima. Por tanto, 9–15 L/kg describe aproximadamente el agua de alimentación/proceso, no necesariamente el consumo total del emplazamiento.

**Acción editorial:** separar al menos tres variables:
- agua estequiométrica: ~9 L/kg H₂;
- agua de alimentación tratada: aproximadamente 10 L/kg H₂, según purificación y pérdidas;
- consumo total de la instalación: incluir refrigeración, purgas y servicios auxiliares; usar rango específico por tecnología y clima.

Fuente: IEA, Global Hydrogen Review 2024: https://iea.blob.core.windows.net/assets/89c1e382-dc59-46ca-aa47-9f7d41531ab5/GlobalHydrogenReview2024.pdf

### 1.3 Oxígeno coproducto de electrólisis
**Texto actual:** ~8 kg O₂ por kg H₂.

**Evaluación:** el cociente es correcto como relación estequiométrica de la reacción 2 H₂O → 2 H₂ + O₂ (masa molar: 32 kg O₂ / 4 kg H₂ = 8). No implica que todo el oxígeno sea recuperable, tenga pureza comercial, pueda transportarse o encuentre un comprador local.

**Acción editorial:** etiquetar 8 kg/kg como coproducto teórico; descontar pérdidas, ventilación, acondicionamiento, compresión y disponibilidad real. No contabilizar ingresos por oxígeno en el modelo financiero sin contrato, calidad y coste de acondicionamiento.

Fuente estequiométrica y de proceso: https://iea-amf.com/app/webroot/files/file/Annex%20Reports/AMF_Task_64.pdf

### 1.4 Mezcla de hidrógeno en redes de gas (blending)
**Texto actual:** inyección de 5–20% de H₂ en red de gas ciudad como salida estándar de la planta.

**Evaluación:** no existe un porcentaje universal aplicable a todas las redes y usos. La tolerancia depende de materiales, compresores, válvulas, contadores, calidad del gas, equipos finales y normativa. La regulación europea de 2024 califica la mezcla como solución de último recurso, porque reduce el valor del hidrógeno y afecta a infraestructura, aplicaciones e interoperabilidad; prioriza el hidrógeno puro y las redes dedicadas. En interconexiones transfronterizas, el marco armonizado establece un umbral del 2% en volumen para el mecanismo de aceptación/gestión de flujos, sin imponer a cada Estado la obligación de mezclar.

En España, Enagás publica un procedimiento de asignación de capacidad para conectar proyectos de hidrógeno a las redes de gas, conforme a la Circular CNMC 2/2025 y la Resolución de 13 de junio de 2025.

**Acción editorial:** eliminar la formulación «5–20%» como regla general. Describir blending como opción caso por caso, sujeto a capacidad de conexión, autorización, límites técnicos, calidad, interoperabilidad y equipos finales. Dar prioridad a usos industriales directos y redes dedicadas cuando sean más eficientes.

Fuentes:
- Reglamento (UE) 2024/1789: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=celex%3A32024R1789
- Enagás, conexión de hidrógeno a la red: https://www.enagas.es/es/gestion-tecnica-sistema/procesos-sistema-gasista/conexion-hidrogeno/
- Revisión técnica de compatibilidad de mezclas: https://www.sciencedirect.com/science/article/pii/S0306261925017878

### 1.5 Almacenamiento hidroeléctrico por bombeo
**Texto actual:** 40 MWh de bombeo elevan 50.000 m³ a 200 m y se recuperan 31,2 MWh con «rendimiento del 78%».

**Evaluación:** la energía potencial gravitatoria del volumen y desnivel es 27,25 MWh. Una turbina al 78% generaría aproximadamente 21,3 MWh antes de otras pérdidas. Si el 78% pretendía ser rendimiento de ciclo completo, el ejemplo sigue siendo incompatible con el volumen y la altura especificados: la salida no puede superar la energía potencial almacenada.

**Acción editorial:** declarar si cada rendimiento corresponde a bomba, motor, turbina, generador o ciclo completo. Añadir pérdidas hidráulicas, transformadores, auxiliares, variación de altura y límites de operación. Recalcular el volumen, el desnivel o la entrada si se desea conservar una salida objetivo distinta.

Fuente metodológica: https://doi.org/10.3390/en16041705

### 1.6 Baterías hierro-aire
**Texto actual:** hierro-aire como almacenamiento de días; madurez agregada «demostración/piloto» dentro de un bloque que incluye flujo, gravedad y aire comprimido.

**Evaluación:** el hierro-aire tiene demostraciones multidiarias de 100 horas en fase de planificación, permisos y desarrollo, además de programas de fabricación comercial en despliegue. No debe describirse como una tecnología universalmente disponible a escala comercial en España. Tampoco se debe atribuir la misma madurez al hierro-aire, baterías de flujo, almacenamiento gravitacional y aire comprimido.

**Acción editorial:** crear una ficha por tecnología con proveedor/proyecto, potencia, energía, duración, eficiencia, ciclos, degradación, estado real del proyecto, geografía, fecha y fuente. Mantener separadas madurez de componente e integración en el nodo español.

Fuentes:
- DOE, demostración multidiaria hierro-aire: https://www.energy.gov/sites/default/files/2024-06/FactSheet_LDESAward_Xcel_6.5.24_v3.pdf
- DOE, proyecto industrial Form Energy: https://s3cbpmap.loanprograms.energy.gov/Content/Documents/Form%20Energy%20updated%201.14.25.pdf

## 2. Riesgos de integración en el catálogo

El catálogo actual agrupa tecnologías de madurez y función distintas bajo una única «planta». Para cada ID se deberá distinguir:
- componentes y subsistemas;
- interfaz física y energética;
- insumos y calidades requeridas;
- producto principal y coproductos;
- consumos auxiliares y residuos;
- capacidad nominal frente a producción anual;
- madurez de componente y de sistema integrado;
- permisos y condicionantes del emplazamiento;
- costes de inversión, operación, reposición y desmantelamiento;
- evidencia operacional y referencia de proveedor/proyecto.

En particular:
- **01 Electrolizador:** separar alcalino, PEM y SOEC; no transferir la madurez de alcalino/PEM al sistema SOEC integrado.
- **02 Desalinización:** separar SWRO, pretratamiento, postratamiento, ERD y gestión de salmuera.
- **04 Acuicultura:** el uso de O₂ electrolítico exige calidad, logística y evaluación sanitaria/ambiental; no es una conexión automática.
- **10 Mina reutilizada:** distinguir bombeo hidroeléctrico subterráneo, almacenamiento gravitacional y aire comprimido; no son equivalentes.
- **12 Algas y CO₂:** separar captura biológica, producción de biomasa y conversión a producto; contabilizar nutrientes, energía, cosecha y destino del carbono.
- **17 Puerto H₂:** distinguir estación de repostaje, terminal de derivados, almacenamiento, compresión/licuefacción y suministro marítimo.
- **23 PRO + minerales:** generación osmótica y recuperación de minerales son procesos diferentes; evaluar por separado concentraciones, selectividad, reactivos, energía y mercado.
- **24 FPV/agrivoltaica/WEC:** son tecnologías distintas y no deben compartir una única ficha de madurez.
- **26 Gasificación + CHP + CCS:** gasificación, generación combinada y captura de CO₂ pueden tener madureces y balances distintos; documentar residuos y emisiones de ciclo de vida.
- **28 Estabilización de red:** diferenciar servicios de respuesta rápida, almacenamiento y refuerzos de red.
- **29 H₂ constante:** identificar si el «colchón» es almacenamiento físico de gas, batería eléctrica que alimenta el electrolizador, o ambos; son balances distintos.
- **31 Almacenamiento de larga duración:** dividir por tecnología; no sumar potencia, energía y duración como si fueran un único activo.
- **33 Bombeo inteligente:** distinguir central de bombeo, almacenamiento hidráulico local y recuperación de presión en redes.
- **36 Microgeneración:** definir potencia, agregación, conexión y servicios de red.

## 3. Criterio de aceptación técnica

Una afirmación técnica solo pasa a «verificada» cuando:
1. se especifica la tecnología concreta y su configuración;
2. la unidad, frontera del sistema y condición de operación están claras;
3. se aporta fuente primaria o evidencia independiente pertinente;
4. el balance de masa y energía cierra dentro de tolerancias;
5. se identifican auxiliares, pérdidas, residuos y límites;
6. la madurez se refiere a la escala y aplicación descritas;
7. la viabilidad económica se evalúa por separado de la posibilidad física.
