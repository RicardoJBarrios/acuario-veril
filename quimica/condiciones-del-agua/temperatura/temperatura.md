# Temperatura

[Control térmico de Veril](control-termico.md) · bandas del agua, Rowenta y protección del ICA.

[Área y métodos](../README.md) · [Investigar una discrepancia entre sonda y termómetro](#caso-temperatura)

[Cómo se mide](#cómo-se-mide) · [Ejercicio resuelto](#interpretar-una-lectura) · [Referencias](#referencias-para-interpretar-la-lectura)

## Qué es y qué mide

La temperatura describe el estado térmico del agua en un momento y una ubicación determinados. Condiciona la velocidad de muchas reacciones químicas, el metabolismo de los organismos, la actividad microbiana y la solubilidad de los gases.

La respuesta biológica no depende únicamente de la temperatura instantánea. También importan la duración de la exposición, la magnitud de la desviación respecto al régimen habitual, la velocidad con la que se alcanza y el historial térmico del organismo o la colonia.

### Qué aporta y por qué importa

La temperatura afecta a prácticamente todos los procesos del acuario:

- Modifica el metabolismo y el consumo de oxígeno
- Influye en la solubilidad de los gases
- Altera la velocidad de crecimiento, respiración y descomposición
- Participa en la química del sistema carbonato
- Modifica, junto con el pH y la salinidad, el equilibrio entre NH₄⁺ y NH₃ y la fracción de amoníaco no ionizado
- Modifica la densidad del agua y condiciona la interpretación de instrumentos dependientes de temperatura, como determinadas mediciones de gravedad específica, conductividad o refracción
- Condiciona el intercambio de calor entre el agua, los equipos y el ambiente

Las velocidades metabólicas y microbianas suelen depender de la temperatura dentro de determinados intervalos, pero la relación no es indefinidamente creciente: cada comunidad presenta rangos, óptimos y límites propios.

### Terminología y escalas

| Expresión | Qué representa |
| --- | --- |
| Temperatura del agua | Estado térmico medido en una muestra o ubicación concreta |
| Carga térmica | Aportes de calor que el sistema debe disipar |
| Inercia térmica | Resistencia del sistema a cambiar de temperatura por su masa térmica y su intercambio de calor |
| Amplitud diaria | Diferencia entre la temperatura máxima y mínima de un ciclo diario |
| Tasa de cambio | Variación de temperatura por unidad de tiempo |
| Estrés térmico | Respuesta biológica a una temperatura, desviación, duración o velocidad de cambio incompatibles o exigentes |
| Aclimatación | Ajuste fisiológico dentro de los límites de un organismo o colonia expuestos a nuevas condiciones |
| Adaptación | Cambio heredable a escala poblacional o evolutiva; no equivale a aclimatación individual |
| Histéresis | Banda de diferencia entre los puntos de activación y desactivación de un controlador |
| Infrarrojo | Medición de radiación superficial que no equivale directamente a la temperatura del agua en profundidad |

## Evolución en Veril

![Temperatura en Veril durante 2026. Datos en la tabla desplegable.](evolucion-temperatura.svg)

La banda muestra la [tolerancia declarada de la sonda](sonoff-snzb-02ld/sonoff-snzb-02ld.md) de ±0,5 °C donde el diario identifica la sonda de agua o la telemetría de Home Assistant (HA). La franja del 17 de septiembre representa el intervalo observado durante la ola de calor. La serie «Diario» conserva las lecturas comunicadas sin asignarles un instrumento. Las coincidencias entre series pueden corresponder a la misma toma. Se muestran las muestras documentadas en el diario, sin reconstruir el historial continuo de HA.

<details>
<summary>Consultar las lecturas del acuario y sus registros de origen</summary>

| Fecha de 2026 | Serie | Resultado (°C) | Detalle |
| --- | --- | ---: | --- |
| [5 sep](../../../operaciones/2026/09.md#dia-05) | Diario | 28,1 | Muestra |
| [17 sep](../../../operaciones/2026/09.md#dia-17) | Diario | 26–30 | Intervalo durante la ola de calor |
| [20 sep](../../../operaciones/2026/09.md#dia-20) | Sonda HA | 27,8 | 18:35 WEST |
| [22 sep](../../../operaciones/2026/09.md#dia-22) | Sonda HA | 27,8 | 05:42 WEST · dato antiguo |
| [23 sep](../../../operaciones/2026/09.md#dia-23) | Sonda HA | 26,4 | 14:48 WEST |
| [23 sep](../../../operaciones/2026/09.md#dia-23) | Sonda HA | 26,3 | Extremo alto de las trazas revisadas |
| [23 sep](../../../operaciones/2026/09.md#dia-23) | Sonda HA | 25,6 | Extremo bajo de las trazas revisadas |
| [24 sep](../../../operaciones/2026/09.md#dia-24) | Sonda HA | 26,6 | 06:51 y 07:22 UTC |
| [24 sep](../../../operaciones/2026/09.md#dia-24) | Sonda HA | 26,7 | 07:24 y 07:34 UTC |
| [26 sep](../../../operaciones/2026/09.md#dia-26) | Sonda HA | 28,2 | 17:14 WEST |
| [26 sep](../../../operaciones/2026/09.md#dia-26) | Sonda HA | 28,4 | Final del tramo del 24 al 26 |
| [27 sep](../../../operaciones/2026/09.md#dia-27) | Sonda HA | 28,9 | 16:23 WEST |
| [27 sep](../../../operaciones/2026/09.md#dia-27) | Sonda HA | 28,8 | 17:11 WEST |
| [29 sep](../../../operaciones/2026/09.md#dia-29) | Sonda HA | 26,6 | 19:14 UTC |
| [12 oct](../../../operaciones/2026/10.md#dia-12) | Sonda | 26,3 | — |
| [12 oct](../../../operaciones/2026/10.md#dia-12) | Sonda | 26,4 | 18:54 |
| [13 oct](../../../operaciones/2026/10.md#dia-13) | Sonda | 27 | 19:42 |
| [14 oct](../../../operaciones/2026/10.md#dia-14) | Diario | 27,1 | — |
| [15 oct](../../../operaciones/2026/10.md#dia-15) | Diario | 26,9 | — |
| [16 oct](../../../operaciones/2026/10.md#dia-16) | Diario | 26,5 | — |
| [17 oct](../../../operaciones/2026/10.md#dia-17) | Diario | 27,2 | — |
| [19 oct](../../../operaciones/2026/10.md#dia-19) | Diario | 26,6 | — |
| [19 oct](../../../operaciones/2026/10.md#dia-19) | Sonda HA | 26,6 | 19:43 WEST |
| [21 oct](../../../operaciones/2026/10.md#dia-21) | Sonda | 25,9 | 18:30 |
| [31 oct](../../../operaciones/2026/10.md#dia-31) | Diario | 26,6 | — |
| [31 oct](../../../operaciones/2026/10.md#dia-31) | Sonda HA | 26,6 | 10:39 WET |
| [1 nov](../../../operaciones/2026/11.md#dia-01) | Diario | 26,6 | — |
| [1 nov](../../../operaciones/2026/11.md#dia-01) | Sonda HA | 26,6 | 15:33 |
| [2 nov](../../../operaciones/2026/11.md#dia-02) | Diario | 26 | — |
| [2 nov](../../../operaciones/2026/11.md#dia-02) | Sonda HA | 26 | 17:41 |
| [3 nov](../../../operaciones/2026/11.md#dia-03) | Diario | 26,2 | — |
| [3 nov](../../../operaciones/2026/11.md#dia-03) | Sonda HA | 26,2 | 16:38 |
| [6 nov](../../../operaciones/2026/11.md#dia-06) | Diario | 26,6 | Antes del cambio |
| [6 nov](../../../operaciones/2026/11.md#dia-06) | Diario | 26,3 | Después del cambio |
| [6 nov](../../../operaciones/2026/11.md#dia-06) | Sonda HA | 26,7 | 16:51 |
| [6 nov](../../../operaciones/2026/11.md#dia-06) | Sonda HA | 26,3 | 18:10 y 18:25 |
| [7 nov](../../../operaciones/2026/11.md#dia-07) | Diario | 26,6 | Antes de la carga |
| [7 nov](../../../operaciones/2026/11.md#dia-07) | Sonda HA | 26,6 | 16:50 |
| [8 nov](../../../operaciones/2026/11.md#dia-08) | Diario | 26,1 | — |
| [8 nov](../../../operaciones/2026/11.md#dia-08) | Sonda HA | 26,1 | 18:52 |
| [9 nov](../../../operaciones/2026/11.md#dia-09) | Diario | 26,6 | — |
| [9 nov](../../../operaciones/2026/11.md#dia-09) | Sonda HA | 26,6 | 17:57 |
| [10 nov](../../../operaciones/2026/11.md#dia-10) | Diario | 26,4 | — |
| [10 nov](../../../operaciones/2026/11.md#dia-10) | Sonda HA | 26,4 | 21:11 |
| 1[7 nov](../../../operaciones/2026/11.md#dia-07) | Diario | 25,4 | — |
| 1[8 nov](../../../operaciones/2026/11.md#dia-08) | Diario | 25,7 | — |
| [20 nov](../../../operaciones/2026/11.md#dia-20) | Diario | 26,1 | — |
| [20 nov](../../../operaciones/2026/11.md#dia-20) | Sonda HA | 26,3 | 18:18 |
| 2[3 nov](../../../operaciones/2026/11.md#dia-03) | Diario | 25,8 | — |
| 2[3 nov](../../../operaciones/2026/11.md#dia-03) | Sonda HA | 25,8 | 19:12 |
| [24 nov](../../../operaciones/2026/11.md#dia-24) | Diario | 25,6 | — |
| [25 nov](../../../operaciones/2026/11.md#dia-25) | Diario | 24,8 | — |
| 2[8 nov](../../../operaciones/2026/11.md#dia-08) | Diario | 23,8 | — |
| [30 nov](../../../operaciones/2026/11.md#dia-30) | Diario | 25,7 | — |
| [1 dic](../../../operaciones/2026/12.md#dia-01) | Diario | 25,3 | — |
| [2 dic](../../../operaciones/2026/12.md#dia-02) | Diario | 25,3 | — |
| [5 dic](../../../operaciones/2026/12.md#dia-05) | Diario | 25,2 | — |
| 1[1 dic](../../../operaciones/2026/12.md#dia-01) | Diario | 25,4 | Tras el cambio |
| 1[2 dic](../../../operaciones/2026/12.md#dia-02) | Diario | 25,3 | — |
| 1[2 dic](../../../operaciones/2026/12.md#dia-02) | Sonda HA | 25,3 | 17:42 |
| [16 dic](../../../operaciones/2026/12.md#dia-16) | Sonda HA | 25,1 | 09:59 |
| [16 dic](../../../operaciones/2026/12.md#dia-16) | Diario | 25 | 10:00 |
| [16 dic](../../../operaciones/2026/12.md#dia-16) | Sonda HA | 25,1 | 13:00 |
| [16 dic](../../../operaciones/2026/12.md#dia-16) | Sonda HA | 25,2 | 13:36 |
| [16 dic](../../../operaciones/2026/12.md#dia-16) | Sonda HA | 25,2 | 21:38 |
| [16 dic](../../../operaciones/2026/12.md#dia-16) | Diario | 25,1 | 21:45 |
| [23 dic](../../../operaciones/2026/12.md#dia-23) | Diario | 24,8 | Antes del cambio |
| [31 dic](../../../operaciones/2026/12.md#dia-31) | Diario | 25,4 | Hora e instrumento no indicados |

</details>

## Referencias para interpretar la lectura

Compara los valores generales de esta ficha con los [referencias químicas de Veril](../../referencias-quimicas.md#referencias-químicas).

### Niveles orientativos

Como referencia operativa doméstica puede utilizarse aproximadamente **24–26 °C** para muchas comunidades tropicales de arrecife. Este intervalo no constituye un rango fisiológico universal ni permite establecer por sí solo un umbral de estrés térmico.

La estabilidad y la velocidad de cambio son importantes, pero no sustituyen la compatibilidad del valor absoluto con los organismos mantenidos. Una temperatura estable fuera de su intervalo tolerable sigue constituyendo una condición inadecuada.

No existe un umbral universal de blanqueamiento expresable como una única temperatura. El estrés depende en gran medida del régimen térmico habitual de procedencia, de la especie, la población, la colonia, los simbiontes y la duración e intensidad de la exposición.

## Fuentes y comportamiento

La temperatura puede variar:

- Entre el día y la noche
- Según la estación
- Por la iluminación, las bombas y otros equipos
- Por ventilación, evaporación o temperatura ambiente
- Por el uso de calefacción o refrigeración
- Por cambios en la circulación o en la mezcla del agua

Una variación pequeña y reproducible dentro de condiciones compatibles puede formar parte del régimen normal del sistema. El objetivo no debe ser eliminar toda variación, sino evitar exposiciones incompatibles, oscilaciones excesivas y cambios rápidos no controlados.

### Gradientes térmicos

En un sistema bien mezclado se espera una temperatura relativamente homogénea, pero pueden aparecer diferencias locales junto a calentadores, salidas calientes, superficies iluminadas o cámaras con renovación reducida. Un gradiente persistente debe interpretarse como información sobre la distribución térmica y la hidráulica, no únicamente como un problema del sensor.

### Exposición y estrés térmico

Una excursión breve y moderada puede producir una respuesta distinta de una exposición sostenida a la misma temperatura. Del mismo modo, los umbrales de estrés térmico no son idénticos entre especies, poblaciones, colonias o asociaciones simbióticas.

La aclimatación fisiológica de un individuo o una colonia no debe confundirse con la adaptación evolutiva de una población. La aclimatación puede modificar la respuesta dentro de ciertos límites, pero no convierte cualquier temperatura en compatible ni elimina el riesgo de estrés acumulado.

### Balance y carga térmica

La temperatura del agua resulta del balance entre ganancias y pérdidas de calor. La temperatura ambiente no determina por sí sola la temperatura del acuario: equipos sumergidos, iluminación, radiación, evaporación, ventilación, conducción y geometría del sistema pueden desplazarla respecto al ambiente.

La **carga térmica** representa el conjunto de aportes de calor que el sistema debe disipar, incluidos equipos sumergidos, iluminación, ambiente y radiación. Su importancia depende también de la capacidad de disipación por conducción, convección, evaporación y ventilación.

La iluminación puede incrementar la temperatura por transferencia de energía desde la luminaria y el entorno; este efecto debe distinguirse de la propia actividad fotosintética.

El enfriamiento evaporativo puede reducir eficazmente la temperatura, pero aumenta la pérdida de agua y hace más dependiente al sistema de una reposición correcta. La evaporación elimina principalmente agua, no una cantidad equivalente de sales, por lo que vincula directamente regulación térmica y estabilidad de salinidad.

### Temperatura y margen de oxígeno

El aumento de temperatura puede reducir simultáneamente la solubilidad del oxígeno y aumentar la demanda metabólica de los organismos y microorganismos. Por ello, el riesgo térmico puede reducir también el margen disponible frente a hipoxia, especialmente durante la oscuridad, ante una elevada carga respiratoria o tras un fallo de circulación.

El efecto térmico sobre el oxígeno debe interpretarse junto con salinidad y presión atmosférica cuando se compara una concentración medida con la saturación esperada. La relación con el oxígeno no permite establecer por sí sola un umbral térmico universal.

### Mecanismos de regulación

La temperatura se regula mediante calefacción, ventilación, enfriamiento o reducción de fuentes de calor. Las correcciones deben realizarse de forma controlada, evitando introducir una segunda perturbación térmica innecesariamente rápida. En una emergencia, la prioridad es recuperar condiciones compatibles mientras se controla la velocidad y la respuesta de los organismos.

Cuando las consecuencias de un fallo sean relevantes, la medición, el control y el corte de seguridad no deberían depender necesariamente de un único punto de fallo. La seguridad térmica debe considerar tanto el sobrecalentamiento como la pérdida de calefacción o un enfriamiento excesivo.

El control térmico suele utilizar una histéresis o banda de actuación para evitar ciclos rápidos de encendido y apagado. Una banda demasiado estrecha puede aumentar la frecuencia de conmutación sin proporcionar una mejora biológica relevante.

La capacidad de regulación depende del volumen, el ambiente, la evaporación, la iluminación, la carga térmica y la circulación. Un fallo de circulación puede alterar simultáneamente la mezcla térmica y el margen de oxígeno.

## Cómo se mide

- [Termómetro ICA KA21](termometro-cristal-ica-ka21/termometro-cristal-ica-ka21.md). Lectura manual, límites del instrumento y uso como contraste en Veril.
- [Sonda SONOFF SNZB-02LD](sonoff-snzb-02ld/sonoff-snzb-02ld.md). Especificaciones, instalación y manual de la sonda.
- [Integración con Home Assistant y Zigbee2MQTT](sonoff-snzb-02ld/sonoff-snzb-02ld-HA.md). Entidades, telemetría y comprobaciones de la integración.

- Termómetro digital con sonda sumergible
- Sonda electrónica integrada en un controlador, si se calibra y contrasta periódicamente
- Termómetro de vidrio con líquido adecuado, preferentemente sin mercurio, como comprobación independiente
- Termómetro infrarrojo, solo como referencia de superficies; no sustituye una medición del agua en profundidad

Un termómetro infrarrojo mide la radiación emitida por la superficie observada y no la temperatura del agua en profundidad. El vidrio, los reflejos y la emisividad pueden sesgar la lectura.

Anota si el valor procede de una lectura manual o de la telemetría y registra el momento de la medida.

### Unidad y conversión

| Método | Uso en Veril | Unidad de lectura | Unidad de destino | Regla | Condición | Escala y resolución | Exactitud o limitación |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [SONOFF SNZB-02LD](sonoff-snzb-02ld/sonoff-snzb-02ld.md) | Principal | °C | °C | Lectura directa | Referencia para el seguimiento del agua por telemetría. Conserva hora y ubicación. | Lectura en °C | Tolerancia declarada ±0,5 °C. |
| [Termómetro de cristal ICA KA21](termometro-cristal-ica-ka21/termometro-cristal-ica-ka21.md) | Contraste manual | °C | °C | Lectura directa | Conserva la hora y el punto de lectura. | Lectura en °C, divisiones sin confirmar | Exactitud sin cuantificar en la ficha. |

## Limitaciones de la medición

La lectura depende de la calibración, la resolución, el tiempo de respuesta, la posición del sensor y la mezcla del sistema. Debe evitarse colocar la sonda pegada al calentador, a una salida caliente, en una cámara con renovación insuficiente o en una zona que pueda quedar parcialmente expuesta al aire.

Un sensor puede registrar una zona local y no representar todo el volumen si existen gradientes térmicos o fuentes de calor cercanas. La medición y el control deben distinguirse: un controlador puede actuar correctamente sobre una lectura sesgada por la ubicación del sensor.

### Qué no demuestra una lectura aislada

Una lectura puntual describe el agua en un lugar y momento concretos.
Para valorar el estrés térmico hacen falta la duración de la exposición,
los extremos diarios y los posibles gradientes dentro del acuario.
El aspecto de los animales y la existencia de oscilaciones similares
en el medio natural aportan contexto a esa evaluación. La respuesta
depende de la comunidad y de las condiciones del sistema.

Interpreta el régimen térmico junto con oxígeno, salinidad, pH y
compuestos nitrogenados. Una temperatura dentro del rango orientativo
solo informa de la condición térmica medida.

### Errores comunes

- Perseguir una consigna como 25,0 °C mediante conmutaciones constantes
- Utilizar un único sensor sin contrastarlo
- Colocar la sonda junto al calentador o una salida caliente
- Ignorar máximas y mínimas diurnas y nocturnas
- Enfriar bruscamente una hipertermia sin controlar la respuesta
- Interpretar la temperatura ambiente como temperatura del agua
- Olvidar que los ventiladores aumentan la evaporación y la dependencia de la reposición
- Calibrar todos los sensores contra otro sensor no verificado
- Ignorar que un fallo de bomba puede alterar simultáneamente la mezcla térmica y el oxígeno

## Interpretación y respuesta

Medir con un termómetro fiable, comprobarlo periódicamente y registrar máximas y mínimas. Una serie térmica se describe mejor mediante temperatura media, máxima, mínima, amplitud diaria y velocidad de cambio que mediante una única lectura.

```text
ΔT_diaria = T_máxima − T_mínima
tasa de cambio = ΔT / Δt
```

No existe una tasa universalmente segura para todos los organismos, pero debe conservarse al interpretar incidentes, aclimataciones o intervenciones.

Una desviación debe interpretarse junto con máximas, mínimas, amplitud, velocidad del cambio, oxígeno, salinidad, pH y comportamiento de los organismos.

### Interpretación de desviaciones

#### Qué pasa si está bajo

Una temperatura baja puede reducir la velocidad metabólica y ralentizar procesos biológicos. Un descenso rápido puede causar estrés y modificar simultáneamente la solubilidad de los gases, los equilibrios químicos y la interpretación de instrumentos dependientes de temperatura; no modifica por sí solo la cantidad de sales presentes.

Un cambio térmico puede modificar el pH y la especiación del sistema carbonato aunque no exista una adición de ácido, base o CO₂. Por ello, las comparaciones químicas deben conservar la temperatura de medición o aplicar la corrección apropiada.

#### Qué pasa si está alto

Una temperatura alta puede acelerar el metabolismo y aumentar el consumo de oxígeno. Si coincide con pH elevado y nitrógeno amoniacal presente, debe vigilarse el equilibrio entre NH₄⁺ y NH₃ y la fracción de amoníaco no ionizado.

El sobrecalentamiento sostenido puede reducir la solubilidad del oxígeno, elevar la demanda respiratoria y producir estrés térmico acumulado. La importancia depende del valor, la duración, la velocidad de cambio y la comunidad afectada.

### Cómo evaluar la temperatura en funcionamiento

- **Medición:** Sensor contrastado, ubicación representativa, resolución suficiente y registro continuo o de máximas y mínimas
- **Régimen:** Media, máxima, mínima, amplitud diaria, tasa de cambio y patrón estacional cuando exista
- **Seguridad:** Control de sobretemperatura, detección de fallo de calefacción, respuesta ante pérdida de circulación y margen frente a máximas ambientales previsibles
- **Biología:** Comportamiento, respiración, respuesta de corales y relación con oxígeno y fotoperiodo

### Interpretar una lectura

**¿Cuánto duró el máximo?**

Dos jornadas simuladas alcanzan 26,4 °C. En una hay una sola lectura a ese valor. En la otra se repite durante dos horas. ¿Qué información perderías al conservar solo el máximo?

<details>
<summary>Contrastar la respuesta</summary>

Se perderían la duración observada y el recorrido hasta el máximo. Para compararlas revisa el intervalo de muestreo y las lagunas de la serie. En Veril, 26,4 °C está dentro de la banda normal adoptada y por encima de la zona preferida. Esas dos referencias tienen funciones diferentes.

</details>

[Interpretar una serie térmica](control-termico.md#leer-el-historial-del-controlador) · [Comparar varias magnitudes](../../medicion/interpretar-una-serie.md)

### Otros parámetros relacionados

[Sistema carbonato](../../sistema-carbonato/README.md) · [Salinidad](../salinidad/salinidad.md) · [Oxígeno disuelto](../oxigeno/oxigeno.md) · [Amonio y amoníaco](../../nutrientes-y-ciclo-del-nitrogeno/amonio/amonio.md)

- **pH y amonio:** La temperatura, el pH y la salinidad modifican el equilibrio entre NH₄⁺ y NH₃ y la fracción de amoníaco no ionizado
- **Oxígeno:** El agua caliente suele contener menos oxígeno en saturación y los organismos pueden aumentar su demanda metabólica
- **Salinidad:** La temperatura afecta a la densidad, la conductividad y la lectura de gravedad específica, pero no modifica por sí sola la cantidad de sales presentes
- **Sistema carbonato:** La temperatura modifica las constantes de equilibrio y los productos de solubilidad de las fases minerales, alterando la especiación y el estado de saturación incluso sin que cambien inicialmente TA o DIC
- **Metabolismo:** Una subida térmica puede aumentar consumo, producción de residuos y demanda de oxígeno dentro de los límites fisiológicos de la comunidad
- **Hidráulica:** La circulación distribuye el calor y condiciona la existencia de gradientes térmicos locales
- **Iluminación:** La luminaria puede aportar carga térmica independientemente de la actividad fotosintética

## Fuentes

- [USGS: Temperature and water](https://www.usgs.gov/water-science-school/science/temperature-and-water), efectos de la temperatura sobre solubilidad, reacciones y organismos acuáticos
- [NOAA: Temperature and oxygen tolerances of marine species](https://coastalscience.noaa.gov/news/temperature-and-oxygen-tolerances-of-marine-species-predict-their-distributions/), relación entre temperatura, oxígeno y tolerancia de organismos marinos
- [Berkelmans y van Oppen: The susceptibility and resilience of corals to thermal stress: adaptation, acclimatization or both?](https://doi.org/10.1111/j.1365-294X.2010.04575.x), susceptibilidad, resiliencia, aclimatación y asociaciones simbióticas
- [Sully et al., A global analysis of coral bleaching over the past two decades](https://doi.org/10.1038/s41467-019-09238-2), relación entre intensidad, frecuencia e historia del estrés térmico y blanqueamiento
- [ReefCalcs: Parámetros ideales de arrecife](https://reefcalcs.com/guides/ideal-reef-parameters/), referencia práctica de rango y estabilidad
- [ReefCalcs: Calculadora de refrigeración](https://reefcalcs.com/calculators/chiller-btu/), relación práctica entre temperatura, carga térmica y ambiente


## Casos prácticos

<a id="caso-temperatura"></a>

### ¿Qué demuestra una temperatura en pantalla?

La [configuración de Veril](../../../sistema/README.md) sitúa la sonda de agua en la cámara del espumador. El sistema también recibe temperaturas del despacho. Para averiguar qué ocurre en el agua hacen falta tanto el lugar como el momento de la lectura.

<a id="caso-temperatura-investiga-una-discrepancia"></a>

### Investiga una discrepancia

Los siguientes datos son **simulados**. No describen el estado actual de Veril.

| Hora | Dato disponible |
| --- | --- |
| 14:00 | La sonda de agua comunica 25,1 °C en la cámara del espumador. |
| 14:15 | El controlador registra una orden de refrigeración. |
| 14:30 | La pantalla sigue mostrando 25,1 °C. La última muestra recibida es la de las 14:00. |
| 14:30 | Una lectura manual en el display se estima en 26 °C. |

**Antes de abrir la solución**, decide si puedes afirmar que la sonda tiene un error de 0,9 °C, que el agua ha permanecido estable o que la refrigeración ha fallado.

<details>
<summary>Separar lo observado de lo que queda por comprobar</summary>

La resta da 0,9 °C entre dos cifras de momentos y lugares distintos. No permite estimar por sí sola el error de la sonda. La pantalla repite una muestra de media hora antes, así que tampoco demuestra estabilidad.

La orden acredita lo que pidió el controlador. Para evaluar el funcionamiento del equipo haría falta una comprobación de su respuesta. Para estudiar el efecto térmico se necesita además una serie posterior de lecturas válidas.

</details>

<a id="caso-temperatura-diseña-una-comparación-mejor"></a>

### Diseña una comparación mejor

Compara una lectura reciente de la sonda con otra manual en condiciones equivalentes de ubicación y tiempo. Registra ambos instrumentos, hora, lugar y resolución de lectura. Repite la comparación para comprobar si la diferencia se mantiene. El [termómetro ICA KA21](termometro-cristal-ica-ka21/termometro-cristal-ica-ka21.md#lectura-y-límites) aporta un contraste independiente, aunque su tolerancia concreta no está determinada en la ficha.

**¿Y si Home Assistant muestra más decimales?** La [integración de la sonda](sonoff-snzb-02ld/sonoff-snzb-02ld-HA.md) distingue entre presentación y precisión. Mostrar 25,100 en lugar de 25,1 no aporta una muestra nueva.

[Relacionar temperatura y oxígeno](../README.md) · [Volver a los casos](../../README.md)

[Reconstruir el episodio térmico del 27 de septiembre](control-termico.md#leer-el-historial-del-controlador)
