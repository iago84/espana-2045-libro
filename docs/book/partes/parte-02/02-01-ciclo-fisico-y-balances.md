<!-- ESPAÑA 2045 | sección 2.1 | fuente original: modulos/04_MODULO_2_1_CICLO_FISICO_CASCADA.md -->
<!-- Copia de trabajo desde el módulo fuente; el módulo original permanece intacto. -->

# Sección 2.1 — Termodinámica y balances del ciclo físico

### 1. Principio de conservación y calidad de la energía
En ingeniería energética no basta con sumar megavatios; hay que respetar la **Primera Ley de la Termodinámica** (la energía ni se crea ni se destruye, solo se transforma) y la **Segunda Ley** (toda transformación real tiene pérdidas por irreversibilidad/entropía).

En el sistema de *España 2045*, el objetivo no es obtener "energía gratis", sino **convertir excedentes renovables de bajo coste marginal o baja demanda instantánea en recursos almacenables y útiles**:
1. **Agua dulce** (almacenada en depósitos/embalses o usada directamente).
2. **Energía eléctrica firme** (mediante bombeo hidroeléctrico reversible).
3. **Vectores químicos / gases** (hidrógeno renovable y derivados; el oxígeno es un subproducto estequiométrico potencial, no un suministro útil asegurado).
4. **Reúso en cascada** (aprovechando cada metro cúbico y cada flujo térmico/material antes de su retorno ambiental).

---

### 2. Balance energético paso a paso (Valores de referencia de ingeniería)

Tomemos como unidad de análisis **100 MWh de electricidad renovable excedentaria** (por ejemplo, generación solar/eólica en horas de vertido potencial o precio mayorista deprimido) y veamos cómo se distribuye y transforma en cada rama del ciclo.

#### Rama A: Producción de Agua + Batería Gravitatoria (Bombeo Hidroeléctrico)
1. **Desalinización por Ósmosis Inversa de Agua de Mar (SWRO):**
   * Consumo específico de referencia: **3,0 kWh / $m^3$** (rango real moderno con recuperación de energía: 2,8–3,5 kWh/$m^3$).
   * Con **30 MWh** dedicados a SWRO se producen:
     $$\frac{30.000\text{ kWh}}{3,0\text{ kWh}/\text{m}^3} = 10.000\text{ m}^3\text{ de agua desalinizada}$$
2. **Bombeo Hidroeléctrico Reversible (almacenamiento gravitatorio):**
   * Supongamos un salto neto útil de **200 m** (con pérdidas hidráulicas y electromecánicas): el consumo específico de bombeo ronda **0,75–0,90 kWh / $m^3$** por cada 200 m de elevación (dependiendo del rendimiento de bomba y tubería).
   * Con **40 MWh** dedicados a bombeo (a 0,80 kWh/$m^3$ para 200 m):
     $$\frac{40.000\text{ kWh}}{0,80\text{ kWh}/\text{m}^3} = 50.000\text{ m}^3\text{ elevados a cota alta}$$
   * Al turbinar esos **50.000 m³** con una eficiencia de turbina-generador del **78%**, la energía eléctrica recuperada sería aproximadamente **21,3 MWh** (27,25 × 0,78), antes de considerar otras pérdidas o consumos auxiliares.
   * Si los 40 MWh representan la entrada eléctrica al bombeo, el rendimiento de ciclo completo implícito sería aproximadamente **53,2%** (21,3 / 40). El 78% no debe etiquetarse como rendimiento *round-trip* en este ejemplo.

#### Rama B: Batería Química — Electrólisis de Hidrógeno Verde y Síntesis
1. **Electrólisis del agua (PEM o Alcalina avanzada):**
   * Consumo específico de referencia: **52 kWh / kg $H_2$** (rango real: 50–55 kWh/kg $H_2$, equivalente a ~1,56–1,65 kWh/Nm³).
   * Con **30 MWh** dedicados a electrólisis:
     $$\frac{30.000\text{ kWh}}{52\text{ kWh}/\text{kg}} \approx 576,9\text{ kg de } H_2\text{ verde}$$
   * *Contenido energético del $H_2$ producido:* Usando el Poder Calorífico Inferior (LHV $\approx$ 33,33 kWh/kg), $576,9\text{ kg} \times 33,33\text{ kWh/kg} \approx 19,23\text{ MWh}$ químicos (eficiencia eléctrica directa ~64%).
   * *Agua consumida en electrólisis:* Estequiométricamente ~8,94 kg de agua por kg de $H_2$, y con purificación/rechazo real unos **12–15 L/kg**, es decir, **~7–8,7 m³ de agua de alimentación purificada**. El volumen disponible en la Rama A puede cubrir esa cantidad, pero deben especificarse calidad del agua, tratamiento y pérdidas del sistema.
   * *Subproducto Oxígeno ($O_2$):* La estequiometría produce ~8 kg de $O_2$ por kg de $H_2$ (~4,6 toneladas teóricas en este ejemplo). No se contabiliza como suministro útil ni ingreso: requiere recuperación, purificación, compresión, seguridad, logística y una demanda compatible.

#### Resumen del balance de 100 MWh excedentarios (ejemplo ilustrativo)
* **Entrada:** 100 MWh eléctricos excedentarios.
* **Salidas útiles combinadas:**
  * **10.000 $m^3$** de agua nueva dulce (vía desalinización).
  * **~21,3 MWh** de electricidad recuperada por turbinación (vía bombeo reversible, del bloque de 40 MWh; rendimiento de ciclo completo implícito ~53,2%).
  * **~577 kg** de $H_2$ verde (~19,2 MWh químicos LHV, del bloque de 30 MWh) + ~4,6 t de $O_2$ estequiométrico, no contabilizado como producto recuperado o vendible.
  * **Pérdidas y consumos no recuperados:** deben calcularse por subsistema y no resumirse como una única cifra sin cerrar todos los balances, a cambio de resolver la **desincronización temporal** entre generación renovable y demanda de agua, electricidad firme e industria.

---

### 3. Captación de agua del aire (AWG): Balance energético y papel exacto
A diferencia de la desalinización de agua de mar (~3,0 kWh/$m^3$), la **captación atmosférica de agua (AWG)** por condensación frigorífica exige enfriar el aire por debajo de su punto de rocío, lo que implica un gasto energético mucho mayor:
* **Consumo real:** Habitualmente entre **250 y 450 kWh / $m^3$** (en condiciones favorables de alta humedad relativa y temperatura templada puede acercarse a ~200–250 kWh/$m^3$; en aire seco dispara el consumo).
* **Implicación para el balance:** Con los mismos **30 MWh** que producen **10.000 $m^3$** por desalinización marina, una condensadora atmosférica a 300 kWh/$m^3$ produciría solo **100 $m^3$** (100 veces menos).
* **Por tanto:** La AWG **no es un sustituto masivo de embalses ni desalinizadoras** para grandes regadíos; su lugar en *España 2045* es **táctico y descentralizado** (puntos remotos sin red, reservas de emergencia/incendios, invernaderos con recuperación de humedad o micro-aplicaciones donde el coste de llevar tubería o camión cisterna sea superior).

---

### 4. El Ciclo de Reúso en Cascada (Cierre de ciclo)
Una vez que el agua y los vectores energéticos cumplen su primera función, el sistema evita el vertido lineal:
1. **Agua potable y urbana** $\rightarrow$ **Regeneración terciaria** $\rightarrow$ **Riego agrícola de precisión / industria / recarga ambiental**.
2. **Calor residual** de electrolizadores, compresores o procesos industriales $\rightarrow$ **Redes térmicas locales, secado agroindustrial o precalentamiento de procesos**.
3. **Residuos orgánicos / biogás** $\rightarrow$ **Biometano + digestato fertilizante**, cerrando el vínculo entre campo, agua y energía.
