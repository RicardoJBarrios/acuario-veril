# Referencias químicas

> La [dimensión química](dimension-quimica.md) define cómo interpretar composición, relaciones, tendencias y estabilidad. Esta ficha registra la aplicación prevista en Veril sin repetir las fichas generales de parámetros.

## Alcance y estado

<a id="aplicación-adoptada"></a>

Criterios documentados para la maduración de Veril. La tabla distingue objetivos adoptados y bandas de comparación. El [plan de medición](medicion/procedimiento.md#mediciones-de-la-semana) fija las rondas previstas. La serie de cada parámetro recoge las tomas realizadas.

El [RO/DI de Veril](condiciones-del-agua/tds/sistema-ro-di/sistema-ro-di.md#inventario-y-puesta-en-servicio) se instaló el 29/12/2026 y dio **0 TDS** en las primeras pruebas. Antes se usaba [agua desionizada de garrafa](condiciones-del-agua/tds/unex-neutrex-agua-desionizada/unex-neutrex-agua-desionizada.md) para el [ATO Gen 2](../sistema/circulacion/dd-h2ocean-compact-ato-gen-2/dd-h2ocean-compact-ato-gen-2-unidad.md) y para preparar mezclas. El primer uso del agua del nuevo equipo queda por registrar. Solo se añade sal al preparar agua salada. La [pauta de cambio](condiciones-del-agua/preparacion-y-cambios/preparacion-y-control-del-agua-salada.md) es de **7,5 L semanales**, el 10 % de **75 L nominales** del sistema. Los **60 L del display** están incluidos en esos 75 L. El volumen efectivo inicial sigue sin determinarse.

## Valores y condiciones

<a id="referencias-químicas"></a>

Estas referencias sirven para comparar las mediciones de Veril durante la
maduración y preparar las primeras incorporaciones. La ficha distingue
los objetivos adoptados, el criterio práctico del escenario y las bandas
orientativas acordadas como herramienta de comparación. La decisión de
actuar se apoya en la calidad de la medida, su tendencia y la carga presente.

| Parámetro | Estado | Mínimo | Máximo | Unidad | Aplicación en Veril |
| --- | --- | ---: | ---: | --- | --- |
| [Salinidad](condiciones-del-agua/salinidad/salinidad.md) | Objetivo adoptado | 35 | 35 | ppt | Escala marina. Compara agua preparada y acuario con un instrumento calibrado. |
| [Temperatura](condiciones-del-agua/temperatura/temperatura.md) | Zona preferida adoptada | 25 | 26 | °C | Zona preferida del régimen térmico. La sonda SONOFF declara ±0,5 °C. Una lectura cerca de 25 o 26 °C puede solapar el límite. |
| [Temperatura](condiciones-del-agua/temperatura/temperatura.md) | Banda normal adoptada | 24,5 | 26,5 | °C | Banda normal del régimen térmico. |
| [Alcalinidad (KH)](sistema-carbonato/alcalinidad/alcalinidad.md) | Nominal aproximado del escenario | 7 | 7 | dKH | Referencia nominal del escenario. |
| [Alcalinidad (KH)](sistema-carbonato/alcalinidad/alcalinidad.md) | Banda orientativa | 7 | 8 | dKH | Seguimiento del tampón y el consumo. |
| [pH](sistema-carbonato/ph/ph.md) | Banda orientativa | 7,8 | 8,4 | adimensional | Compara a una hora similar y contrasta con KH. La carta Salifert no tiene parches en los dos extremos de esta banda. |
| [Amoníaco total](nutrientes-y-ciclo-del-nitrogeno/amonio/amonio.md) | No detectable | — | — | mg/L de NH₃ + NH₄⁺ | Seguimiento tras el ciclado. Usa la categoría de la carta y su sensibilidad. |
| [nitrito](nutrientes-y-ciclo-del-nitrogeno/nitrito/nitrito.md) | No detectable | — | — | mg/L de NO₂⁻ | Seguimiento tras el ciclado. Usa la categoría de la carta y el modo de lectura. |
| [Nitrato (NO₃)](nutrientes-y-ciclo-del-nitrogeno/nitrato/nitrato.md) | Banda orientativa local | 5 | 25 | mg/L de NO₃⁻ | Interpreta junto al fosfato, la tendencia y la carga. |
| [Fosfato (PO₄)](nutrientes-y-ciclo-del-nitrogeno/fosfato/fosfato.md) | Banda orientativa local | 0,03 | 0,10 | mg/L de PO₄ | Según la equivalencia volumétrica de la ficha de fosfato, la banda corresponde a ≈9,8–32,6 ppb de P en el HI736. A 10 ppb de P y 25 °C, la exactitud declarada es ±5,5 ppb de P, ≈±0,017 mg/L de PO₄. Esa lectura solapa el extremo inferior. |
| [Calcio (Ca)](sistema-carbonato/calcio/calcio.md) | Banda orientativa | 380 | 450 | mg/L de Ca | Sigue la demanda de los calcificadores junto con KH. Equivale a ≈371–440 ppm de Ca en la tabla Salifert. Su paso de 10 ppm equivale a 10,23 mg/L con la densidad de referencia. |
| [Calcio (Ca)](sistema-carbonato/calcio/calcio.md) | Nominal orientativo aproximado | 420 | 420 | mg/L de Ca | Referencia central de comparación. |
| [Magnesio (Mg)](sistema-carbonato/magnesio/magnesio.md) | Banda orientativa | 1250 | 1400 | mg/L de Mg | Compara la salinidad antes de interpretar una desviación. Equivale a ≈1222–1369 ppm de Mg en la tabla Salifert. Su paso de 30 ppm equivale a 30,69 mg/L con la densidad de referencia. |
| [Magnesio (Mg)](sistema-carbonato/magnesio/magnesio.md) | Nominal orientativo aproximado | 1300 | 1300 | mg/L de Mg | Referencia para el seguimiento junto con Ca y KH. |
| [Oxígeno disuelto](condiciones-del-agua/oxigeno/oxigeno.md) | Sin valor local fijado | — | — | — | Distingue mg/L de O₂ y porcentaje de saturación. |
| [TDS](condiciones-del-agua/tds/tds.md) | Sin valor local fijado | — | — | — | Sigue cada etapa y origen del agua de aporte. |

Los nominales de Ca y Mg sirven como referencias de lectura. El criterio
del [escenario unificado](../biologia/seleccion-y-recepcion.md#componer-la-comunidad)
es plantear dosificación de Ca, Mg y K cuando haya consumo medido. Las
bandas de nutrientes son propuestas locales de comparación, sin umbrales
automáticos de corrección. Como referencia general se emplean las
[recomendaciones de química de arrecife de Randy Holmes-Farley](https://www.reef2reef.com/ams/optimal-parameters-for-a-coral-reef-aquarium-by-randy-holmes-farley.79/).
Los métodos, la frecuencia y la interpretación de los tests se detallan
en el [plan de mediciones](medicion/procedimiento.md).

## Justificación

La última columna identifica cómo aplicar cada referencia. Cuando el mínimo y el máximo coinciden, la fila representa un solo valor. En Ca y Mg compara los **mg/L** con los valores convertidos según la [tabla de cada kit](sistema-carbonato/README.md#caso-calcio-y-magnesio). Para la temperatura, las respuestas del control corresponden al [Régimen térmico adoptado](../sistema/README.md).

El [oxígeno disuelto](condiciones-del-agua/oxigeno/oxigeno.md) requiere temperatura, salinidad y presión para interpretar la saturación. Los [TDS](condiciones-del-agua/tds/tds.md) se siguen por origen y etapa del agua de aporte. Ninguno tiene una banda local de maduración fijada en esta tabla.

### Agua del arranque biológico

El llenado se hizo con agua de mar filtrada con UV de Elite Reef Kanarias. Los recipientes, la corrección sobre el volumen y la recepción del RO6CB se conservan en [Material y estado documentados](../sistema/urna-vistas/display.md#llenado-inicial). La base nominal de cálculo sigue siendo **75 L**; durante el ciclado se contrastó el agua con la referencia `S_P = 35` mediante salinidad, temperatura, pH y alcalinidad.

El ciclado empezó el [12 de octubre](../operaciones/2026/10.md#dia-12). La preparación previa tomaba como referencia **24,5–26,5 °C**, preferentemente **25–26 °C**; ahora las cargas, dosis y seguimiento se consultan en el [plan](nutrientes-y-ciclo-del-nitrogeno/ciclado/ciclado.md#cargas-y-confirmación) y su [procedimiento](nutrientes-y-ciclo-del-nitrogeno/ciclado/ciclado.md#ronda-de-seguimiento).

El llenado aporta la matriz salina. El registro distingue ese aporte de la inoculación con FritzZyme 9. El agua RO/DI de reposición del ATO tampoco contiene sal y no se utilizará para preparar las cargas de Fishless Fuel.

### Justificación de la salinidad objetivo

El objetivo operativo de salinidad de Veril es **35 ppt**. La medición histórica de
**1,025** tras el [cambio de agua del 20 de noviembre de 2026](../operaciones/2026/11.md#dia-20)
se conserva en su escala original.

La referencia `S_P = 35` corresponde al ciclado y se conserva en su historial.
Las tablas del fabricante a 33 y 35 ppt siguen siendo referencias de
composición en sus propias escalas. Véase la [ficha de salinidad](condiciones-del-agua/salinidad/salinidad.md).

## Cuándo revisar

Repite una lectura si el método, la muestra o la escala son dudosos. Si el resultado se confirma, revisa la tendencia, el agua de aporte, la alimentación y las intervenciones antes de decidir. Vuelve a evaluar las bandas al cambiar de fase, carga o consumo. Los planes de [ciclado](nutrientes-y-ciclo-del-nitrogeno/ciclado/ciclado.md#cargas-y-confirmación) y [maduración](../biologia/dimension-biologica.md#maduración-de-veril) conservan los criterios de cada etapa.

## Fuentes

La pauta local procede de la configuración química de Veril y del escenario unificado. El [plan de medición](medicion/procedimiento.md) identifica métodos y alternativas. Las [series del acuario](medicion/README.md#gráficas-de-veril) conservan las lecturas originales y sus fechas.

## Casos prácticos

<a id="caso-valorar-correccion"></a>

### ¿Qué falta antes de calcular una corrección química?

El [diario del 16 de diciembre](../operaciones/2026/12.md#dia-16) recoge aproximadamente **419 mg/L de calcio**. La referencia de Veril para la maduración abarca **380–450 mg/L**. ¿Por qué una hoja de cálculo podría sugerir un ajuste incluso con un resultado dentro del intervalo?

Si la hoja resta la lectura de un único valor elegido como objetivo, casi siempre encontrará alguna diferencia. Para interpretar esa diferencia interesa saber por qué se eligió el objetivo, qué precisión tiene el método y si existe un consumo medido. El [escenario de Veril](../biologia/seleccion-y-recepcion.md#componer-la-comunidad) vincula la valoración de aportes de calcio, magnesio y potasio al consumo observado.

<a id="caso-valorar-correccion-revisar-una-hoja-de-cálculo"></a>

### Revisar una hoja de cálculo

| Dato | Pregunta de comprobación | Qué error detecta |
| --- | --- | --- |
| Lectura original | ¿Qué test, versión, unidad y fecha la acompañan? | Restar ppm a mg/L como si fueran cifras de la misma escala. |
| Referencia elegida | ¿Es un intervalo, un valor orientativo o una meta adoptada? | Convertir una referencia en una orden de ajuste. |
| Serie comparable | ¿Qué pasó entre las muestras, incluida la salinidad y los cambios de agua? | Atribuir a consumo una diferencia que también podría explicar la mezcla. |
| Volumen | ¿Se habla del display, del sistema nominal o del volumen efectivo de agua? | Aplicar al conjunto el volumen de una sola zona. |
| Producto | ¿La etiqueta corresponde a la formulación y presentación disponibles? | Trasladar una equivalencia de un producto a otro de nombre parecido. |
| Concentración y límites | ¿Qué cantidad del elemento aporta cada unidad de producto y qué condiciones establece el fabricante? | Confundir masa de compuesto con masa del elemento o volumen de envase con concentración. |

<a id="caso-valorar-correccion-práctica-de-unidades-con-un-ejemplo-ficticio"></a>

### Práctica de unidades con un ejemplo ficticio

Una hoja de prueba trabaja con una diferencia hipotética de **2 mg/L** de un elemento. Una celda usa 60 L y otra 75 L. ¿Qué representan los dos resultados? ¿Alguno permite conocer los mililitros de producto?

<details>
<summary>Seguir las unidades hasta donde permiten llegar</summary>

Al multiplicar mg/L por L quedan miligramos del elemento. La primera celda da 120 mg y la segunda 150 mg. Usar 60 en vez de 75 reduce el resultado un 20 % respecto al cálculo de 150 mg.

En Veril, [60 L y 75 L son referencias nominales](../sistema/urna-vistas/display.md#volúmenes-de-referencia) del display y del sistema, respectivamente. La masa calculada cambia con el volumen elegido. Para expresarla como volumen de una solución haría falta conocer cuántos miligramos de ese mismo elemento contiene cada mililitro de la formulación concreta. El ejemplo cuantifica la diferencia entre supuestos, sin proponer una dosis.

</details>

<a id="caso-valorar-correccion-cabe-la-corrección-en-un-día"></a>

### ¿Cabe la corrección en un día?

**Simulación de una hoja de cálculo para otro acuario de 100 L efectivos.** La [ficha oficial de Tropic Marin Calcium, referencia 28864](https://www.tropic-marin-smartinfo.com/calcium?lang=en) describe una solución concentrada. En 100 L, el fabricante relaciona 50 mL de producto con una subida de 10 mg/L de calcio. El máximo indicado para ese volumen es de 150 mL diarios, equivalentes a 30 mg/L.

Una hoja calcula una diferencia hipotética de 40 mg/L y propone repartir el total en dos tomas iguales el mismo día. ¿Qué comprobación falla? ¿Qué cambiaría si ya se hubiera añadido parte de la cantidad diaria?

<details>
<summary>Comprobar el total diario y la medida siguiente</summary>

La equivalencia de la ficha da 40 ÷ 10 × 50 = **200 mL**. Dos tomas de 100 mL el mismo día siguen sumando 200 mL. Rebasan el máximo de 150 mL. Si ya se hubieran contabilizado 60 mL ese día, el margen aritmético sería 150 − 60 = **90 mL**.

En la hoja, dos jornadas de 100 mL cada una respetarían el límite por día si no hubiera otros aportes de ese producto. Para comprobar por qué conviene recalcular, imagina que después de la primera jornada el análisis confirmado deja una diferencia de solo 10 mg/L. La equivalencia teórica restante sería 50 mL. Repetir automáticamente los 100 mL iniciales duplicaría esa cantidad.

El máximo limita el cálculo. La decisión depende del rango, la necesidad confirmada, la salinidad, la medición posterior y la formulación concreta. Para Veril, el calcio del ejemplo inicial de esta página ya está dentro del intervalo de referencia. Este ejercicio no establece una dosis para el acuario.

</details>

[Estudiar una demanda sostenida](sistema-carbonato/alcalinidad/alcalinidad.md#caso-consumo-kh-dos-semanas-y-un-cambio-de-agua) · [Comparar puntos de aporte](../sistema/circulacion/movimiento-del-display.md#adónde-llega-un-aporte)

<a id="caso-valorar-correccion-práctica-de-interpretación"></a>

### Práctica de interpretación

Una sola muestra de calcio aparece en dos columnas de un informe, una con 400 ppm y otra con 409,20 mg/L. La hoja interpreta la segunda como medición posterior y calcula una subida. ¿Qué comprobarías antes de investigar el producto?

<details>
<summary>Volver a la identidad de la muestra</summary>

El [ejemplo del kit Salifert](sistema-carbonato/README.md#caso-calcio-y-magnesio-leer-y-convertir) muestra que 400 × 1,023 = 409,20 bajo la hipótesis de densidad de 1,023 kg/L. Ambas columnas pueden describir la misma determinación. Comprueba el identificador de muestra y conserva el dato original junto a su conversión. Para calcular una tendencia necesitas mediciones de momentos distintos.

</details>

[Investigar una caída de alcalinidad](sistema-carbonato/alcalinidad/alcalinidad.md#caso-consumo-kh) · [Contrastar con un informe de laboratorio](medicion/icp/README.md#caso-informe-icp)
