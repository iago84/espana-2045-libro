# Anexo C — Metodología de cálculo de balances energéticos y materiales

### C.1 Principio de frontera

Todo balance deberá declarar el sistema analizado, periodo, condiciones de operación, entradas, salidas, pérdidas, consumos auxiliares y base de energía. No se combinarán resultados de distintas fronteras ni se sumará energía eléctrica y química como si fueran un único producto de igual calidad.

### C.2 Bombeo hidroeléctrico

Energía potencial ideal:

\[
E_{pot}=\rho g V H
\]

Energía eléctrica recuperada:

\[
E_{salida}=\frac{\rho g V H\,\eta_{t}\eta_{g}}{3.6\times 10^9}
\]

si el resultado se expresa en MWh y se usan unidades SI. El rendimiento de ciclo completo se calcula como:

\[
\eta_{RT}=\frac{E_{descarga,útil}}{E_{carga,eléctrica}}
\]

La energía de descarga útil debe descontar consumos auxiliares y pérdidas situadas dentro de la frontera declarada.

**Ejemplo de referencia:** V = 50.000 m³; H = 200 m; ρ = 1.000 kg/m³; g = 9,81 m/s². La energía potencial ideal es aproximadamente 27,25 MWh. Con eficiencia turbina-generador del 78%, la energía recuperada sería aproximadamente 21,3 MWh antes de otras pérdidas. Si se consumieron 40 MWh en bombeo, la eficiencia implícita de ciclo completo es aproximadamente 53,2%. Este ejemplo es didáctico, no diseño de una central.

### C.3 Desalinización

Producción de permeado:

\[
V_{permeado}=\frac{E_{eléctrica}}{SEC}
\]

donde SEC es el consumo específico en kWh/m³. Debe especificarse si incluye captación, bombeo de alta presión, ERD, postratamiento, bombeo de distribución y auxiliares. La salmuera debe figurar como corriente independiente con caudal y composición.

No se puede traducir una eficiencia del intercambiador de recuperación de energía en ahorro total de planta sin modelar todos los equipos y condiciones.

### C.4 Electrólisis

Masa de hidrógeno:

\[
m_{H2}=\frac{E_{eléctrica}}{SEC_{H2}}
\]

si E está en kWh y SEC en kWh/kg. La energía química puede expresarse como:

\[
E_{H2,LHV}=m_{H2}\times LHV_{H2}
\]

El consumo eléctrico específico debe decir si incorpora tratamiento de agua, compresión, secado, purificación, refrigeración y auxiliares. La estequiometría aproxima 8,94 kg de agua por kg de H₂ y 8 kg de oxígeno por kg de H₂; los consumos reales de agua y recuperación de oxígeno requieren tratamiento y especificación.

### C.5 Balance integrado

Para cada periodo:

\[
E_{entrada}=E_{consumo}+E_{almacenado}+E_{transformado}+E_{exportado}+E_{pérdidas}
\]

La ecuación anterior es un esquema; cada término debe clasificarse y convertirse a una base compatible. Para agua y materiales se construirán balances de masa equivalentes. Los balances no pueden «cerrarse» asignando residuos no medidos a una categoría genérica.

### C.6 Resolución temporal y escenarios

La modelización anual permite comparar consumos y producción agregada, pero no garantiza equilibrio horario. Para integración de renovables, electrólisis y almacenamiento se recomienda simulación horaria y análisis subhorario en servicios de red. Deben incluirse años meteorológicos, extremos, indisponibilidad, degradación, restricciones de agua, congestión y crecimiento de demanda.

### C.7 Reglas de auditoría

Cada hoja de cálculo conservará: fuente; versión; autor; unidades; fórmulas; supuestos; incertidumbre; fecha de actualización; pruebas; sensibilidad; y reconciliación con los datos del texto. Todo cambio deberá reproducirse sin editar manualmente resultados exportados.
