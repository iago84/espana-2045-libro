# EIR-AUTONOMY — Microred, operación aislada y resiliencia

**Versión:** 0.1 · **Estado:** especificación funcional preliminar.

## 1. Modos operativos

1. **Conectado:** intercambio normal con red; importación/exportación según contrato.
2. **Autoconsumo optimizado:** prioridad a cargas locales y almacenamiento.
3. **Soporte de red:** respuesta a frecuencia/tensión y flexibilidad cuando esté habilitado.
4. **Isla planificada:** separación controlada para mantenimiento o contingencia.
5. **Isla de emergencia:** cargas críticas, reducción de procesos flexibles y recuperación gradual.
6. **Arranque en negro:** restablecimiento sin red externa mediante fuente y secuencia específicamente diseñadas.

## 2. Jerarquía de cargas

- Tier 0: seguridad, detección, control, comunicaciones, ventilación de seguridad y protección.
- Tier 1: agua potable crítica, bombas de incendio, tratamiento mínimo y servicios sanitarios.
- Tier 2: proceso de agua necesario para continuidad, refrigeración y auxiliares.
- Tier 3: producción de H₂ flexible y cargas industriales no críticas.
- Tier 4: exportación, carga flexible y procesos aplazables.

El orden real se validará con análisis de seguridad de proceso. Nunca desconectar ventilación, detección, instrumentación o equipos necesarios para mantener un estado seguro.

## 3. Fuentes y almacenamiento

- FV distribuida y en marquesinas.
- Eólica cuando recurso y permisos lo permitan.
- Solar térmica para calor útil; espejos/heliostatos solo con receptor, seguimiento, control de deslumbramiento y mantenimiento justificados.
- BESS para respuesta rápida, calidad de suministro y desplazamiento intradiario.
- Almacenamiento térmico para desacoplar calor de demanda.
- H₂ y pila de combustible/turbina compatible para respaldo de larga duración, con penalización de conversión y coste.
- Conexión a red como respaldo cuando esté disponible.

No considerar la batería como almacenamiento estacional ni el hidrógeno como energía primaria. El almacenamiento de H₂ requiere energía de producción, acondicionamiento y reconversión.

## 4. Lógica de despacho EMS

1. Mantener servicios de seguridad y cargas Tier 0–1.
2. Satisfacer demanda de agua con reservas y producción disponible.
3. Respetar límites de BESS y mantener reserva mínima configurable.
4. Ajustar desalación y bombeo a ventanas energéticas, manteniendo calidad y presión.
5. Modular electrolizador dentro de límites del fabricante y contratos de H₂.
6. Producir agua y H₂ para almacenamiento solo si existen capacidad y demanda.
7. Reducir cargas flexibles antes de agotar reservas críticas.
8. Activar respaldo y protocolos de emergencia según previsión y estado de equipos.

## 5. Autonomía: métricas obligatorias

Publicar autonomía separada:
- electricidad crítica: horas;
- agua potable: días a demanda crítica;
- agua industrial: horas/días;
- H₂: toneladas y días de contrato;
- comunicaciones y control: horas;
- combustible de emergencia: días, si existe;
- tiempo de recuperación tras fallo: horas;
- disponibilidad anual y energía no suministrada.

## 6. Escenarios de estrés

- 72 h de baja generación renovable;
- 7 días de recurso adverso;
- 14 días de sequía/ola de calor y demanda máxima;
- fallo de un tren RO;
- pérdida de un ramal de captación;
- indisponibilidad de transformador;
- incendio/aislamiento de un bloque BESS;
- fuga de H₂ y aislamiento de patio;
- pérdida de comunicaciones externas;
- fallo de bomba crítica;
- corte prolongado de red y recuperación black-start.

Las duraciones son escenarios de prueba, no afirmaciones de que la planta pueda soportarlas.

## 7. Ciberseguridad y control

Separar redes IT/OT, segmentar zonas y conduits, aplicar mínimo privilegio, MFA para acceso remoto, inventario de activos, copias offline de configuraciones, gestión de parches, registro de eventos y respuesta a incidentes. La seguridad funcional no debe depender únicamente del SCADA o de una nube externa.

## 8. Criterio de aceptación

Una EIR no se declarará autónoma hasta demostrar, mediante simulación horaria y pruebas FAT/SAT, que cubre la demanda crítica definida durante el escenario de diseño, con degradación controlada y sin violar límites de seguridad.
