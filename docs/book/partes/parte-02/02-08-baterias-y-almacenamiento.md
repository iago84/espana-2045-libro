# Sección 2.8 — Baterías y almacenamiento multicapa

### 1. No existe una tecnología óptima para todas las duraciones

El almacenamiento se diseña para un servicio y una escala temporal concretos: respuesta rápida y regulación, desplazamiento intradiario, respaldo de varios días o almacenamiento estacional. La comparación debe considerar potencia, energía, duración, eficiencia, ciclos, vida útil, degradación, seguridad, materiales, reciclabilidad, emplazamiento y coste total.

### 2. Familias tecnológicas

**Ion-litio.** Tecnología comercial para respuesta rápida y almacenamiento de horas, con diferentes químicas y requisitos de gestión térmica y seguridad. La ficha de proyecto debe especificar química, garantía de capacidad, ciclos, límites de carga, degradación, sistema de extinción, reciclaje y condiciones de instalación.

**Baterías de flujo.** Almacenan energía en electrolitos líquidos y desacoplan parcialmente potencia y capacidad energética. Pueden resultar adecuadas para ciclos estacionarios y duraciones de varias horas, pero deben compararse eficiencia, bombas, membranas, electrolitos, espacio, costes y mantenimiento frente a alternativas.

**Sodio-ion.** Familia emergente con potencial para reducir dependencia de algunos materiales críticos. Su idoneidad depende de densidad energética, coste, vida útil, rendimiento, disponibilidad industrial y aplicación estacionaria concreta. No se asignará una ventaja económica sin cotizaciones y datos de campo.

**Hierro-aire y otras químicas de larga duración.** Están en desarrollo y demostración para duraciones prolongadas. La existencia de proyectos de demostración —incluidos ensayos de sistemas de 100 horas— no equivale a disponibilidad comercial general ni a rendimiento probado en el mercado español. Se exigirán garantías, curva de eficiencia, ciclos, degradación, seguridad y referencias operativas independientes.

**Aire comprimido, gravedad y almacenamiento térmico.** Son soluciones con requisitos geológicos, civiles o de integración térmica específicos. No deben agruparse con baterías electroquímicas: sus servicios, límites y métricas son distintos.

### 3. Arquitectura multicapa

Una arquitectura puede combinar baterías rápidas, almacenamiento diario, bombeo y almacenamiento químico. La combinación solo crea valor cuando cada tecnología presta un servicio complementario y el modelo horario evita que varios activos persigan simultáneamente el mismo ingreso. La jerarquía «flujo = horas, hierro-aire = días, gravedad = semanas» no se considera regla universal: debe demostrarse para cada sistema.

### 4. Economía y seguridad

La comparación se hará con coste de almacenamiento por energía entregada y vida útil, no solo €/kWh de capacidad inicial. Se incluirán inversores, conexión, obra civil, acondicionamiento térmico, control, reposición, seguros, financiación, reciclaje y costes de desmantelamiento.

La seguridad exige evaluación de riesgos, separación física, detección, ventilación, protección contra incendios, protocolos de emergencia y coordinación con servicios locales. Los requisitos dependerán de la química y de la normativa vigente.

### 5. Indicadores

Potencia MW; energía MWh; duración nominal y útil; eficiencia ida-vuelta; ciclos equivalentes/año; pérdida de capacidad; disponibilidad; respuesta; coste por MWh entregado; coste de reposición; huella de materiales; contenido reciclado; seguridad y emisiones de ciclo de vida.

### Fuentes

- IEA, *Spain 2026*: https://www.iea.org/files/e559d3e0-de5f-4524-b32c-f8e2898465d6/Spain2026.pdf
- MITECO, PNIEC y previsiones de almacenamiento: https://www.miteco.gob.es/content/dam/miteco/es/energia/files-1/planificacion/Planificacionelectricidadygas/h2030/1_EsAE_Planif_RdT_H2030_Memoria.pdf
- U.S. Department of Energy, demostración multiday iron-air MIND: https://www.energy.gov/sites/default/files/2025-04/CX-033539.pdf
