# Salinidad

[Área y métodos](../README.md) · [Consultar otro parámetro](../../README.md#consultar-un-parámetro)

[Cómo se mide](#cómo-se-mide) · [Ejercicio resuelto](#interpretar-una-lectura) · [Referencias](#referencias-para-interpretar-la-lectura)

## Qué es y qué mide

La salinidad describe el contenido salino del agua. Condiciona el
equilibrio de agua y sales de los organismos marinos y ayuda a interpretar
las concentraciones de calcio, magnesio y alcalinidad. Si estos parámetros
bajan a la vez, comprueba la salinidad antes de corregirlos por separado.

### Escalas y equivalencias

| Magnitud o convención | Símbolos y abreviaturas | Qué expresa |
| --- | --- | --- |
| Salinidad Práctica | `S_P` (Sₚ), «PSU» o «psu» | Magnitud adimensional derivada de la conductividad relativa mediante PSS-78. «PSU» es una etiqueta informal. |
| Salinidad de Referencia | `S_R` (Sᵣ), g/kg o g·kg⁻¹ | Para agua de composición de referencia, `S_P = 35` corresponde aproximadamente a **35,165 g/kg**. |
| Salinidad Absoluta | `S_A`, g/kg o g·kg⁻¹ | Magnitud que TEOS-10 utiliza para representar propiedades termodinámicas y considerar anomalías de composición. |
| Partes por mil | **‰**, «ppt» | El glifo **‰** se lee «por mil». En escalas de salinidad, «ppt» también puede aparecer como etiqueta de una estimación instrumental, así que conviene comprobar qué convención usa el aparato. |
| Gravedad específica o densidad relativa | **SG**, **S.G.**, **d** | Cociente adimensional de densidades a temperaturas definidas. Por ejemplo, **SG 1,025**. |
| Densidad | **ρ**, kg/m³ o g/cm³ | Masa por unidad de volumen. Algunas escalas marcan densidad y otras, densidad relativa. |
| Conductividad | **κ** o «EC», mS/cm o µS/cm | Para agua próxima a `S_P = 35`, **53 mS/cm a 25 °C** es una referencia aproximada. **1 mS/cm = 1000 µS/cm**. |

El agua oceánica superficial suele tomarse como referencia alrededor de **`S_P = 35`**. En acuariofilia puedes tomar **35 ppt a 25 °C** como referencia práctica para comparar lecturas. Para agua marina próxima a esa salinidad, la conductividad ronda **53 mS/cm a 25 °C** y la gravedad específica ronda **1,0264** si tanto el agua de mar como el agua pura de referencia están a 25 °C (SG 25/25). Aquí usamos **25 °C** como temperatura de referencia para comparar lecturas en las mismas condiciones. Puedes medir a otras temperaturas siguiendo las indicaciones del instrumento y teniendo en cuenta su compensación. La temperatura y la salinidad que mantengas en el acuario dependen de sus habitantes y de las condiciones del sistema. [TEOS-10](https://www.teos-10.org/pubs/gsw/v3_06/pdf/TEOS-10_Manual.pdf) · [UNESCO, PSS-78](https://www.jodc.go.jp/info/ioc_doc/UNESCO_tech/047932eb.pdf)

Puedes encontrar la densidad relativa expresada con dos temperaturas, como **25/20** o **25/25**. La primera corresponde a la muestra de agua de mar y la segunda al agua pura de referencia. El resultado es el cociente entre las dos densidades, expresadas en las mismas unidades. Si mantienes la muestra a **35 ppt y 25 °C** y cambias solo la referencia de agua pura, obtienes valores distintos para la misma muestra:

| Temperatura del agua pura de referencia | Densidad relativa aproximada |
| --- | ---: |
| 20 °C (SG 25/20) | 1,0252 |
| 25 °C (SG 25/25) | 1,0264 |

Por eso, si comparas dos valores de densidad relativa, anota ambas temperaturas cuando se conozcan. Para seguir el contenido de sales entre instrumentos, usa la salinidad en una escala marina comparable cuando esté disponible. Muchos densímetros de vidrio muestran solo densidad relativa. [Ejemplo de cálculo de densidad relativa](https://www.theaquariumsolution.com/measuring-salinity-and-specific-gravity-your-aquarium)

### Lectura de las dos escalas del D-D

Todas las mediciones manuales comunicadas se realizaron con el [refractómetro D-D AQPR001](dd-atc-natural-sea-water-refractometer/dd-atc-natural-sea-water-refractometer-unidad.md). El límite entre las zonas clara y azul señala simultáneamente la salinidad en ppt y la gravedad específica SG 20/20. El manual especifica **35 ppt = SG 1,0266 (20/20)**. Las demás equivalencias se leen de forma aproximada en la imagen de la escala, interpolando entre sus marcas. La precisión depende de las divisiones y la calidad gráfica.

La [tabla de equivalencias del refractómetro](dd-atc-natural-sea-water-refractometer/dd-atc-natural-sea-water-refractometer.md#tabla-de-equivalencias-de-la-escala-d-d) reúne las marcas de 30 a 40 ppt y permite consultarlas en ambos sentidos.

Las equivalencias aproximadas se redondean a cuatro decimales en SG o a 0,1 ppt cuando se interpola. Las parejas estimadas son lecturas de la misma posición de la escala, no mediciones independientes. Si el diario conserva simultáneamente valores que no coinciden con la correspondencia de la escala, conserva ambos valores comunicados y señala la discrepancia.

## Evolución en Veril

![Salinidad en Veril durante 2026. Datos en la tabla desplegable.](evolucion-salinidad.svg)

La primera gráfica conserva los intervalos en ppt del 5 de septiembre y del 31 de octubre. La segunda recoge la densidad relativa (SG) tal como se registró. El 26 de septiembre el refractómetro quedó fuera de escala y el monitor mostró 1,067. Se conservan ambas lecturas por separado. El 19 de octubre se citó la salinidad anterior sin una nueva toma.

<details>
<summary>Consultar las lecturas del acuario y sus registros de origen</summary>

| Fecha de 2026 | Serie | Resultado (ppt o SG) | Detalle | Equivalencia D-D 20/20 |
| --- | --- | ---: | --- | --- |
| [5 sep](../../../operaciones/2026/09.md#dia-05) | Salinidad | ≈35,5–36 | Provisional | SG ≈1,0270–1,0274 |
| [13 sep](../../../operaciones/2026/09.md#dia-13) | Salinidad | ≈36 | — | SG ≈1,0274 |
| [20 sep](../../../operaciones/2026/09.md#dia-20) | SG | ≈1,031 | — | Fuera del tramo impreso; >40 ppt |
| [26 sep](../../../operaciones/2026/09.md#dia-26) | SG | ≈1,032 | Fuera de escala | Fuera de escala |
| [26 sep](../../../operaciones/2026/09.md#dia-26) | Monitor | 1,067 | SG · off-sns-09 | No aplica a esta lectura |
| [3 oct](../../../operaciones/2026/10.md#dia-03) | Salinidad | ≈35 | — | SG 1,0266 (escala) |
| [11 oct](../../../operaciones/2026/10.md#dia-11) | Salinidad | 35 | Agua retirada de Veril | SG 1,0266 (escala) |
| [12 oct](../../../operaciones/2026/10.md#dia-12) | Salinidad | 35,5 | — | SG ≈1,0270 |
| 1[3 oct](../../../operaciones/2026/10.md#dia-03) | Salinidad | 35 | — | SG 1,0266 (escala) |
| [14 oct](../../../operaciones/2026/10.md#dia-14) | Salinidad | 35 | — | SG 1,0266 (escala) |
| [16 oct](../../../operaciones/2026/10.md#dia-16) | Salinidad | 35 | — | SG 1,0266 (escala) |
| [21 oct](../../../operaciones/2026/10.md#dia-21) | Salinidad | 35 | — | SG 1,0266 (escala) |
| [21 oct](../../../operaciones/2026/10.md#dia-21) | SG | 1,025 | Anotado como 1025 | ≈33 ppt |
| [31 oct](../../../operaciones/2026/10.md#dia-31) | Salinidad | 35–36 | Referencia 35,5 | SG ≈1,0266–1,0274 |
| [3 nov](../../../operaciones/2026/11.md#dia-03) | Salinidad | 35,5 | — | SG ≈1,0270 |
| [6 nov](../../../operaciones/2026/11.md#dia-06) | Salinidad | 35 | Antes del cambio | SG 1,0266 (escala) |
| [6 nov](../../../operaciones/2026/11.md#dia-06) | SG | 1,0265 | Antes del cambio | ≈35 ppt |
| [6 nov](../../../operaciones/2026/11.md#dia-06) | Salinidad | 35 | Después del cambio | SG 1,0266 (escala) |
| [6 nov](../../../operaciones/2026/11.md#dia-06) | SG | 1,026 | Después del cambio | ≈34,2 ppt |
| [7 nov](../../../operaciones/2026/11.md#dia-07) | Salinidad | 35 | Antes de la carga | SG 1,0266 (escala) |
| [7 nov](../../../operaciones/2026/11.md#dia-07) | SG | 1,026 | Antes de la carga | ≈34,2 ppt |
| [8 nov](../../../operaciones/2026/11.md#dia-08) | Salinidad | 35 | — | SG 1,0266 (escala) |
| [9 nov](../../../operaciones/2026/11.md#dia-09) | Salinidad | 35 | — | SG 1,0266 (escala) |
| [20 nov](../../../operaciones/2026/11.md#dia-20) | SG | 1,025 | — | ≈33 ppt |
| 2[8 nov](../../../operaciones/2026/11.md#dia-08) | SG | 1,025 | — | ≈33 ppt |
| [5 dic](../../../operaciones/2026/12.md#dia-05) | Salinidad | ≈34 | — | SG ≈1,0258 |
| [5 dic](../../../operaciones/2026/12.md#dia-05) | SG | ≈1,026 | — | ≈34,2 ppt |
| [11 dic](../../../operaciones/2026/12.md#dia-11) | Salinidad | 35 | Tras el cambio | SG 1,0266 (escala) |
| [16 dic](../../../operaciones/2026/12.md#dia-16) | Salinidad | 35 | 10:00 | SG 1,0266 (escala) |
| [16 dic](../../../operaciones/2026/12.md#dia-16) | Salinidad | 35,5 | 21:45 | SG ≈1,0270 |
| [23 dic](../../../operaciones/2026/12.md#dia-23) | Salinidad | 35 | Antes del cambio | SG 1,0266 (escala) |
| [31 dic](../../../operaciones/2026/12.md#dia-31) | Salinidad | 35 | Antes del cambio | SG 1,0266 (escala) |
</details>

## Referencias para interpretar la lectura

Compara los valores generales de esta ficha con los [referencias químicas de Veril](../../referencias-quimicas.md#referencias-químicas).

### Niveles orientativos

El objetivo de Veril es **35 ppt**, equivalentes a **SG 1,0266 en la escala D-D 20/20**. Conserva la lectura histórica de 1,025 en su escala original. Para comparar, identifica la referencia térmica del aparato.

## Fuentes y comportamiento

Cuando el agua se evapora, las sales se quedan en el acuario y se concentran. Para compensarlo, repón el volumen perdido con agua sin sales añadidas. El espumado húmedo, las salpicaduras, el mantenimiento y la aclimatación pueden retirar agua salada. Si repones esa pérdida con agua dulce, la salinidad baja. También pueden desplazarla una mezcla mal pesada o disuelta, un cambio con agua incompatible o la variabilidad del agua marina natural. La dosificación continuada de soluciones iónicas puede producir deriva de sales incluso si el parámetro dosificado permanece estable. Confirma la lectura y la causa antes de corregir de forma gradual.

## Cómo se mide

- [Refractómetro D-D ATC](dd-atc-natural-sea-water-refractometer/dd-atc-natural-sea-water-refractometer.md). Escala marina, calibración, lectura y manual del instrumento.

Los aparatos de uso habitual estiman la salinidad a partir de propiedades distintas del agua. El refractómetro se basa en cómo se desvía la luz, la sonda mide cómo conduce la corriente y el densímetro aprovecha cómo flota un objeto. Para comparar resultados, comprueba qué escala usa cada uno y cómo tiene en cuenta la temperatura.

**Refractómetro.** Al pasar por la muestra, la luz cambia de dirección. El aparato mide ese efecto y lo traduce a una escala de salinidad o de densidad relativa. Puedes medir con unas gotas, lo que resulta práctico para comprobar una mezcla. Busca una escala calibrada para agua de mar. Una escala pensada para disoluciones de cloruro sódico puede dar una lectura distinta con la misma muestra marina. Limpia el prisma, evita las burbujas y usa un patrón adecuado cerca del valor que quieres medir. El ajuste a cero solo comprueba ese punto. Si el aparato tiene compensación automática de temperatura (ATC), deja que la muestra y el prisma se estabilicen dentro del rango de trabajo.

**Sonda de conductividad.** Mide la facilidad con la que pasa la corriente eléctrica entre sus sensores. Los iones disueltos permiten ese paso y la temperatura también afecta a la lectura. Según el equipo, puedes ver la conductividad en mS/cm, la conductividad compensada a una temperatura de referencia o la salinidad calculada. Calibra la sonda con un patrón adecuado para su rango, mantén los sensores limpios y comprueba que no queden burbujas al sumergirlos. Puedes usarla para lecturas puntuales o para seguir la evolución si tu equipo admite medición continua.

**Densímetro de brazo oscilante.** Al llenar la cámara, la flotación desplaza un brazo que señala un valor en la escala, normalmente de densidad relativa. Es sencillo de leer, pero una burbuja adherida puede levantar el brazo y dar una lectura demasiado alta. Llena la cámara hasta su marca, coloca el aparato nivelado y retira las burbujas. Enjuágalo después de usarlo, porque los depósitos de sal pueden dificultar que el brazo se mueva libremente.

**Densímetro flotante de vidrio.** Cuanto más densa sea el agua, menos se hunde. Lee la escala a la altura de la superficie con el instrumento flotando libremente en un recipiente suficientemente alto y ancho. Evita que toque el fondo o las paredes y sigue las instrucciones sobre dónde leer el menisco, la curvatura de la superficie junto al vidrio. Busca la temperatura de uso grabada en el densímetro y consulta a qué temperatura se define la densidad del agua pura que usa como referencia. Si el fabricante indica una temperatura de muestra o proporciona una tabla de corrección, sigue esas instrucciones. El vidrio es frágil y necesita un recipiente transparente que permita leer la escala con el instrumento flotando libremente.

**Picnómetro.** Es un recipiente de volumen conocido que permite calcular la densidad pesando cuánto líquido cabe en él. Puedes usarlo como método de contraste si dispones de una balanza precisa y controlas la temperatura, el llenado y las burbujas. La densidad obtenida se puede relacionar con la salinidad mediante una escala adecuada al agua marina.

### Unidad y conversión

| Método | Uso en Veril | Unidad de lectura | Unidad de destino | Regla | Condición | Escala y resolución | Exactitud o limitación |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [D-D ATC Natural Sea Water Refractometer](dd-atc-natural-sea-water-refractometer/dd-atc-natural-sea-water-refractometer.md) | Principal | ppt | ppt | Lectura directa | Usa la escala marina de salinidad. | 0–40 ppt en la escala marina. SG con referencia 20/20 en su propia escala. | Exactitud sin cuantificar en la ficha. |
| [D-D ATC Natural Sea Water Refractometer](dd-atc-natural-sea-water-refractometer/dd-atc-natural-sea-water-refractometer.md) | Otra escala | SG 20/20 | SG 20/20 | Lectura directa | Conserva la densidad relativa si esa fue la escala usada. Para obtener ppt consulta la escala marina del instrumento. | 0–40 ppt en la escala marina. SG con referencia 20/20 en su propia escala. | Exactitud sin cuantificar en la ficha. |

## Limitaciones de la medición

Si dos aparatos parecen discrepar, mide la **misma muestra**, revisa la calibración y compara los resultados en una escala común con las temperaturas de referencia correspondientes. Así puedes distinguir una diferencia real de una conversión entre escalas o un problema de lectura. Para seguir tendencias, registra qué has medido, con qué instrumento y a qué temperatura. La salinidad puede estar en el valor buscado y, aun así, el agua puede tener un KH, un pH o una composición distintos de los esperados. [Holmes-Farley, gravedad específica](https://reefs.com/magazine/chemistry-and-the-aquarium-specific-gravity-oh-how-complicated/)

Para medir con el D-D AQPR001, consulta la [calibración](dd-atc-natural-sea-water-refractometer/dd-atc-natural-sea-water-refractometer.md#calibración) y la [lectura de la muestra](dd-atc-natural-sea-water-refractometer/dd-atc-natural-sea-water-refractometer.md#cómo-medir-la-salinidad-del-acuario).

Para contrastar una lectura también se puede recurrir a un picnómetro o a un densímetro de laboratorio.

## Interpretación y respuesta

### Interpretación de desviaciones

| Si observas… | Comprueba primero… |
| --- | --- |
| Diferencia entre agua nueva y acuario | Mide ambas muestras con el mismo instrumento y escala. Revisa la disolución y los ajustes de la tanda antes de incorporarla. |
| Dos instrumentos que discrepan | Contrasta la misma muestra y revisa calibración, magnitud, escala y temperatura de referencia antes de convertir los valores. |

Anota **qué agua mediste, el resultado original, la escala, el instrumento
y la temperatura**. Si confirmas una desviación, identifica la causa
antes de ajustar la salinidad. Para cantidades, preparación y comprobaciones
previas a un cambio, consulta la
[guía de agua salada](../preparacion-y-cambios/preparacion-y-control-del-agua-salada.md).

### Interpretar una lectura

**¿La diferencia aparece en toda la urna?**

Después de una reposición simulada, la cámara técnica marca 34 ppt y el agua abierta 35 ppt. ¿Tiene sentido promediar ambas lecturas?

<details>
<summary>Contrastar la respuesta</summary>

La media aritmética daría el mismo peso a dos zonas de volumen diferente. Repite en ambos puntos con el mismo instrumento tras la mezcla. Si convergen, la primera diferencia encaja con una distribución transitoria. Si persiste, contrasta escala, calibración y circulación entre zonas.

</details>

[Seguir el agua de reposición](#caso-reposicion) · [Comparar varias magnitudes](../../medicion/interpretar-una-serie.md)

### Otros parámetros relacionados

[Preparación del agua](../preparacion-y-cambios/preparacion-y-control-del-agua-salada.md) · [Temperatura](../temperatura/temperatura.md) · [Calcio](../../sistema-carbonato/calcio/calcio.md) · [Magnesio](../../sistema-carbonato/magnesio/magnesio.md) · [Alcalinidad](../../sistema-carbonato/alcalinidad/alcalinidad.md)

## Fuentes

- [TEOS-10, manual de referencia](https://www.teos-10.org/pubs/gsw/v3_06/pdf/TEOS-10_Manual.pdf).
- [D-D, manual original del refractómetro marino](dd-atc-natural-sea-water-refractometer/dd-atc-natural-sea-water-refractometer-manual.pdf).

### Otras lecturas sobre escalas y contexto ambiental

- [ReefCalcs: Parámetros ideales de arrecife](https://reefcalcs.com/guides/ideal-reef-parameters/), Referencia práctica de salinidad y gravedad específica
- [ReefCalcs: Convertidor de salinidad](https://reefcalcs.com/calculators/salinity/), Relación práctica entre ppt, gravedad específica y conductividad
- [NOAA: Monitorización de estuarios](https://oceanservice.noaa.gov/education/tutorial_estuaries/est10_monitor.html), Relación entre salinidad, temperatura, pH y oxígeno en la observación de aguas marinas


## Casos prácticos

<a id="caso-reposicion"></a>

### Si falta un litro, ¿qué ha salido con él?

Una marca en el cristal indica hasta dónde llegaba el agua. Si el nivel baja, la marca por sí sola no explica si se evaporó agua, se retiró mezcla salada o cambió el reparto entre cámaras.

<a id="caso-reposicion-haz-el-balance-con-diez-fichas"></a>

### Haz el balance con diez fichas

Imagina un recipiente con 10 L de agua homogénea. Usa diez fichas para representar toda la sal disuelta. Este modelo sirve para contar la sal que permanece. No pretende convertir litros en una lectura del refractómetro.

| Qué ocurre | Agua que queda | Sal que queda |
| --- | ---: | ---: |
| Se evapora 1 L | 9 L | 10 fichas |
| Se retira 1 L de mezcla homogénea del recipiente inicial | 9 L | 9 fichas |

**Predice el resultado.** Si en los dos casos añades un litro de agua sin sal, ¿en cuál recuperas también la concentración inicial?

<details>
<summary>Contar las fichas después de reponer</summary>

Después de la evaporación vuelven a quedar 10 fichas en 10 L. Tras retirar mezcla y añadir agua sin sal quedan 9 fichas en 10 L. En este modelo, esa segunda concentración es el 90 % de la inicial.

La [configuración química](../../referencias-quimicas.md#aplicación-adoptada) indica que se repone la evaporación con agua de partida sin sal. UNEX-NEUTREX fue el agua de garrafa usada antes de instalar el RO/DI. El [procedimiento de cambio de agua](../preparacion-y-cambios/cambios-de-agua.md#retirada-y-reposición) distingue la retirada deliberada de agua salada y su reposición con mezcla preparada.

</details>

<a id="caso-reposicion-el-sensor-observa-un-nivel"></a>

### El sensor observa un nivel

El sistema de reposición automática se conoce como ATO, de *automatic top-off*. En el diseño de Veril la referencia de nivel corresponde a la cámara de retorno. Si se detiene la circulación, parte del agua puede redistribuirse entre el display y la zona técnica aunque la cantidad total siga igual. Por eso interesa comparar niveles con el mismo régimen de funcionamiento.

La [ficha del DDATO2](../../../sistema/circulacion/dd-h2ocean-compact-ato-gen-2/dd-h2ocean-compact-ato-gen-2-unidad.md) documenta la instalación del 31 de octubre de 2026. La [infraestructura](../../../sistema/urna-vistas/display.md#volúmenes-de-referencia) distingue la capacidad de 15 L del barril de los aproximadamente 10 L comunicados en ese momento.

**¿Cuántos días durará el depósito?**

<details>
<summary>Identificar los datos que faltan para calcular la autonomía</summary>

Hay que conocer el volumen utilizable por la bomba y cuánto se repone al día en condiciones comparables. Por ejemplo, con 8 L utilizables y 0,8 L diarios constantes, la estimación sería 8 ÷ 0,8 = 10 días. Son datos ficticios. El llenado inicial y la capacidad del barril, por sí solos, no establecen la autonomía real de Veril.

</details>

<a id="caso-reposicion-se-pueden-restar-dos-llenados"></a>

### ¿Se pueden restar dos llenados?

El [5 de noviembre](../../../operaciones/2026/11.md#dia-05) se rellenó el depósito del ATO hasta 15 L. El [21 de noviembre](../../../operaciones/2026/11.md#dia-21) se volvió a rellenar. El [4 de diciembre](../../../operaciones/2026/12.md#dia-04) se rellenó hasta 13,5 L. ¿Qué representan los 1,5 L de diferencia entre las dos cifras?

<details>
<summary>Reconstruir lo que salió del depósito</summary>

Son dos niveles finales de llenado. Para estimar cuánto salió entre dos visitas, parte del volumen inicial, suma las recargas intermedias y resta el volumen restante **antes** del siguiente llenado. Si hubo otras retiradas, sepáralas para estimar la parte transferida por el ATO.

**Ejemplo simulado.** Al inicio hay 10 L. Durante cuatro días se añaden 3 L y al terminar quedan 9 L. Salieron 10 + 3 − 9 = **4 L**, una media de **1 L/día**. Ignorar la recarga daría 0,25 L/día. Para atribuir toda la salida a reposición automática habría que descartar otras salidas del depósito.

Si se revisa el sensor, compara también el [nivel de la cámara de retorno](../../../sistema/circulacion/nivel-y-reposicion.md#nivel-reposición-y-reinicio) con la bomba en el mismo régimen. El volumen que falta en el barril y la respuesta del sensor son comprobaciones distintas.

</details>

[De dónde viene el agua RO/DI](../tds/tds.md#agua-de-partida-y-ósmosis) · [Comparar niveles entre cámaras](../../../sistema/urna-vistas/sump.md#niveles-observados)

[Comparar los niveles de las cuatro zonas](../../../sistema/circulacion/nivel-y-reposicion.md#nivel-reposición-y-reinicio)
