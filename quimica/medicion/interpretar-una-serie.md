# ¿Qué cambió en el agua de Veril?

[Química del agua](../README.md) · [Mediciones fechadas](../../estado-del-sistema.md#mediciones-fechadas) · [Aprender a comparar resultados](../../README.md#casos-por-tema)

Una tabla de últimos resultados permite localizar una cifra. Para explicar un cambio hay que reconstruir el orden de las muestras y de las intervenciones. Practica primero con los datos de Veril y después con un cambio de agua simulado.

## Pregunta y contexto

Se comparan muestras e intervenciones de diciembre de 2026 para distinguir cambios observados de explicaciones posibles. Los ejercicios simulados están identificados en el texto.

## Datos originales

### Reconstruir dos fechas

En la [tabla de mediciones de diciembre de 2026](../../estado-del-sistema.md#mediciones-fechadas), agrupa las diez filas por fecha. **¿Podrías determinar la fracción de amoníaco libre del día 12 con el pH de la tabla?**

<details>
<summary>Ordenar los resultados por fecha y magnitud</summary>

| Muestra | Qué puedes comparar |
| --- | --- |
| [12 de diciembre](../../operaciones/2026/12.md#dia-12) | Localiza amoníaco total y nitrito. Comprueba qué resultado de nitrito procede del diario. |
| [23 de diciembre, antes del cambio](../../operaciones/2026/12.md#dia-23) | Las otras ocho filas proceden de esta muestra. El acuario y el agua preparada dieron 35 ppt por separado. |

Para reconstruir la semana anterior al cambio del 23, consulta también las dos muestras del día 16.

| Muestra | Qué puedes comparar |
| --- | --- |
| [16 de diciembre, 10:00](../../operaciones/2026/12.md#dia-16) | Lee juntos pH, alcalinidad, calcio y magnesio. Distingue la muestra de Veril de la mezcla del barril. |
| 16 de diciembre, 21:45 | Contrasta temperatura, salinidad, alcalinidad, nitrato y fósforo con la ronda de la mañana. El fosfato se calcula a partir del fósforo. |

La [proporción de NH₃ dentro del total](../nutrientes-y-ciclo-del-nitrogeno/amonio/amonio.md) depende del pH, la temperatura y la salinidad de la muestra. Los valores del día 23 no reconstruyen las condiciones del 12. Además, el 0,0 comunicado conserva la resolución del ensayo. Atribuirle una concentración exacta de NH₃ libre excedería lo que aporta el test.

</details>

### Entre los cambios del 16 y el 23

Compara las muestras de Veril del [16](../../operaciones/2026/12.md#dia-16) y del [23 de diciembre](../../operaciones/2026/12.md#dia-23). Las columnas de los extremos corresponden al agua del acuario antes de cada cambio de 7,5 L. La central recoge la primera ronda disponible después del cambio del 16.

| Parámetro | 16 · 10:00 | 16 · 21:45 | 23 · Antes del cambio |
| --- | --- | --- | --- |
| Temperatura (°C) | 25 | 25,1 | 24,8 |
| Salinidad (ppt) | 35 | 35,5 | 35 |
| NO₃ (mg/L) | ≈18 | 16 | ≈17 |
| P (ppb) | 30 | 27 | 26 |
| PO₄ calculado (ppm) | 0,092 | 0,083 | 0,080 |
| pH | 8,0 | — | 8,0 |
| KH (dKH) | 7,3 | 7,3 | 7,3 |
| Ca (ppm) | 410 | — | 430 |
| Mg (ppm) | 1.350 | — | 1.380 |

**Nutrientes.** El nitrato del 23 queda entre las dos lecturas del 16. Las estimaciones de 17 y 18 mg/L caen entre los mismos parches de 10 y 25 mg/L. La diferencia entre 27 y 26 ppb de fósforo equivale a un solo paso de pantalla del [HI736](../nutrientes-y-ciclo-del-nitrogeno/fosfato/hanna-hi736/hanna-hi736.md#especificaciones). Estas diferencias aportan poca evidencia de acumulación o descenso sostenido.

**Alcalinidad, calcio y magnesio.** El KH se repite en las tres tomas. Entre las muestras previas a los cambios, ambas a 35 ppt, el calcio subió 20 ppm y el magnesio 30 ppm. Falta una medida de ambos tras el cambio del 16 para separar el efecto de la mezcla de la evolución posterior. El KH coincidente tampoco permite calcular el consumo diario.

## Comparabilidad y cálculos

### Comparar con la referencia adecuada

Las [referencias químicas](../referencias-quimicas.md#referencias-químicas) responden a preguntas distintas. Prueba a interpretar estas tres diferencias antes de decidir si interesa repetir la medida.

| Comparación del 16 de diciembre | Cálculo | Lectura |
| --- | --- | --- |
| Salinidad frente al objetivo | 35,5 − 35 = +0,5 ppt | Describe la distancia al objetivo. Para investigar una posible concentración del agua interesa conocer el nivel, la reposición y la escala del instrumento. |
| KH frente a la banda de comparación | 7 ≤ 7,3 ≤ 8 dKH | El resultado cae dentro de la banda local. Para estimar una variación diaria hace falta otra fecha comparable. |
| Calcio frente al nominal | ≈419 − 420 ≈ −1 mg/L | El resultado está dentro de 380–450 mg/L. La resta compara con una referencia aproximada. El [ejercicio de corrección](../referencias-quimicas.md#caso-valorar-correccion) explica por qué importa la unidad. |

### Separar el efecto de la mezcla

**Ejercicio simulado.** Las cifras siguientes son inventadas y se expresan como concentraciones de un modelo ideal. Usamos los [75 L nominales y el cambio de 7,5 L](../referencias-quimicas.md#aplicación-adoptada) de Veril. Suponemos mezcla completa, retirada y reposición del mismo volumen y ausencia de otros procesos durante la mezcla.

| Parámetro | Antes | Agua nueva | Al mezclar, según el modelo | 48 horas después, dato simulado |
| --- | ---: | ---: | ---: | ---: |
| Nitrato (mg/L) | 20 | 0 | ¿? | 20 |
| Alcalinidad (dKH) | 8,0 | 7,0 | ¿? | 7,6 |
| Calcio (mg/L) | 400 | 450 | ¿? | 405 |

**¿Puede bajar el nitrato y subir el calcio en el mismo cambio de agua? ¿Qué parte del descenso de KH explica la mezcla?**

<details>
<summary>Calcular las tres predicciones</summary>

La fracción sustituida es 7,5 ÷ 75 = 0,10. Para estas magnitudes, la [predicción de mezcla](../condiciones-del-agua/preparacion-y-cambios/casos-de-agua.md#caso-dilucion) suma el aporte del 90 % que permanece y el del 10 % que entra.

| Parámetro | Cálculo al mezclar | Diferencia entre el dato de 48 h y la predicción |
| --- | --- | --- |
| Nitrato | 0,90 × 20 + 0,10 × 0 = 18 mg/L | 20 − 18 = +2 mg/L |
| Alcalinidad | 0,90 × 8,0 + 0,10 × 7,0 = 7,9 dKH | 7,6 − 7,9 = −0,3 dKH |
| Calcio | 0,90 × 400 + 0,10 × 450 = 405 mg/L | 405 − 405 = 0 mg/L |

El agua nueva contiene menos nitrato y más calcio que la inicial. La mezcla explica que se muevan en sentidos distintos. Del descenso total de 0,4 dKH, el modelo explica 0,1 dKH. Los 0,3 dKH restantes son una diferencia respecto a una predicción. Para llamarla consumo habría que contrastar la mezcla real, las demás entradas y salidas y la variabilidad del test.

El nitrato coincide al principio y al final. Entre medias pudo bajar y volver a subir. El calcio final coincide con la predicción incluso si hubo aportes y consumos que se compensaron.

</details>

## Interpretación y límites

Conserva por separado las mediciones del acuario, las de la mezcla y los resultados de los ejercicios. Los ejercicios prueban por qué el momento de la toma y la escala pueden cambiar la interpretación.

## Próxima comprobación

### Elegir una muestra que distinga explicaciones

Si solo pudieras añadir una ronda de mediciones al ejercicio, ¿cuándo la harías?

<details>
<summary>Comparar dos historias compatibles con el resultado final</summary>

Mide tras homogeneizar el agua y anota cuánto tiempo ha pasado. Si el nitrato da 18 mg/L y después 20 mg/L, el cambio posterior merece investigación. Si ya da 20 mg/L tras mezclar, revisa primero la predicción, el volumen efectivo y las muestras de partida.

Antes de elegir entre ambas historias comprueba si el método distingue 18 de 20 mg/L. Una lectura que abarque ambos valores deja la cuestión abierta. En el [cambio del 6 de noviembre](../nutrientes-y-ciclo-del-nitrogeno/nitrato/nitrato.md#caso-nitrato-y-cambio) puedes ver cómo un intervalo admite predicciones distintas.

</details>

Para repetir el análisis usa la [ficha de intervención](../../sistema/mantenimiento.md#ficha-para-copiar). Conserva por separado la lectura inicial, el agua entrante, la predicción, la medición tras mezclar y la evolución posterior. Para estudiar una oscilación de pH, sigue el [ejercicio sobre pH y KH](../sistema-carbonato/ph/ph.md#caso-ph-y-kh) en lugar de promediar valores de pH con esta fórmula.

[Comparar el cambio del 16 de diciembre con el del 6 de noviembre](#caso-cambio-del-16-de-diciembre)

## Fuentes

Lecturas fechadas del 16 y 23 de diciembre y tablas reproducidas en esta ficha. Consulta las [referencias químicas](../referencias-quimicas.md) y el [plan transversal de medición](procedimiento.md) para criterios, instrumentos y escalas.

## Casos prácticos

<a id="caso-cambio-del-16-de-diciembre"></a>

### ¿Cuánto explica el cambio de agua del 16 de diciembre?

El 16 de diciembre de 2026 se renovaron 7,5 L. ¿Bastaría la mezcla de las dos aguas para explicar las lecturas de la noche? Vamos a reconstruir la comparación mirando primero los datos que se conocían por la mañana. Las predicciones son un ejercicio retrospectivo.

<a id="caso-cambio-del-16-de-diciembre-1-predice-antes-de-mirar-el-resultado"></a>

### 1. Predice antes de mirar el resultado

A las 10:00 se analizaron el acuario y la [mezcla preparada la víspera](../../operaciones/2026/12.md#dia-15). El cambio se hizo a las 13:00. Usa los 75 L nominales de Veril y supone que las concentraciones de las dos muestras se mantuvieron hasta entonces.

| Magnitud | Veril a las 10:00 | Mezcla a las 10:00 |
| --- | ---: | ---: |
| Nitrato, Salifert con estimación colorimétrica asistida | ≈18 mg/L | ≈0,15 mg/L |
| Fósforo, Hanna HI736 | 30 ppb | 16 ppb |
| Alcalinidad, Salifert | 7,3 dKH (0,52 mL) | 8,0 dKH (0,48 mL) |

¿Qué bajaría, qué subiría y qué diferencia podría quedar oculta en la escala del test? Para estimar el efecto inmediato, supone una única retirada y reposición, mezcla completa y ausencia de otros aportes o consumos durante el intercambio.

<details>
<summary>Calcular el efecto de la mezcla</summary>

La [fracción renovada](../condiciones-del-agua/preparacion-y-cambios/casos-de-agua.md#caso-dilucion) es 7,5 ÷ 75 = 0,10. Por cada diez partes del volumen final, nueve proceden del acuario y una de la mezcla.

| Magnitud | Cálculo | Predicción inmediata |
| --- | --- | ---: |
| NO₃ | 0,90 × 18 + 0,10 × 0,15 | ≈16,2 mg/L |
| P | 0,90 × 30 + 0,10 × 16 | 28,6 ppb |
| KH | 0,90 × 7,3 + 0,10 × 8,0 | 7,37 dKH |

El cambio previsto en KH es de solo 0,07 dKH. La [resolución declarada del test](../sistema-carbonato/alcalinidad/salifert-carbonate-hardness-alcalinity-profi-test/salifert-carbonate-hardness-alcalinity-profi-test.md#resolución-variación-y-desviación) es de 0,3 dKH. Sería posible obtener la misma fila de la tabla antes y después.

</details>

<a id="caso-cambio-del-16-de-diciembre-2-contrasta-las-predicciones-con-la-noche"></a>

### 2. Contrasta las predicciones con la noche

<details>
<summary>Abrir la ronda de las 21:45</summary>

Transcurrieron **8 h 45 min desde el cambio** y **11 h 45 min entre análisis**. El [diario](../../operaciones/2026/12.md#dia-16) recoge además 0,75 mL de Easybooster Nano tras arrancar las bombas, limpieza e incorporación de cuatro grupos de zoas.

| Magnitud | Lectura a las 21:45 | Qué permite concluir |
| --- | ---: | --- |
| NO₃ | 16 mg/L | La lectura es compatible con la dilución estimada. El 18 inicial se estimó entre los parches de 10 y 25 mg/L y el 0,15 de la mezcla quedó por debajo del primer parche positivo de la escala lateral. La diferencia de unas décimas no permite cuantificar consumo. |
| P | 27 ppb | La lectura queda 1,6 ppb por debajo de la predicción. El [HI736](../nutrientes-y-ciclo-del-nitrogeno/fosfato/hanna-hi736/hanna-hi736.md#especificaciones) declara una exactitud de ±5 ppb ±5 % de la lectura a 25 °C. Esa diferencia aislada aporta poca evidencia de una retirada adicional de fósforo. |
| KH | 7,3 dKH (0,52 mL) | Se repitió la posición final del émbolo. El cambio previsto era menor que la resolución. Queda abierta la evolución entre las dos tomas. |

Los 27 ppb de P equivalen a **0,083 ppm de PO₄** al redondear 27 × 3,066 ÷ 1.000. Ambas cifras proceden de una sola lectura. Contarlas como dos pruebas independientes duplicaría la evidencia.

</details>

<a id="caso-cambio-del-16-de-diciembre-3-elige-la-siguiente-comprobación"></a>

### 3. Elige la siguiente comprobación

Imagina que en otro cambio ordinario puedes añadir una sola ronda de análisis. ¿La situarías justo antes del cambio, una vez mezclada el agua o a la mañana siguiente? Explica qué incertidumbre reducirías.

<details>
<summary>Elegir la hora según la pregunta</summary>

Si interesa distinguir el efecto inmediato de la evolución posterior, elegiría una toma **una vez completada la mezcla**, anotando la hora y los aportes que ya se hayan hecho. Compararía esa muestra con la de la noche usando el mismo método y punto de toma.

- Si la primera lectura coincide con el balance y la nocturna se aparta de forma reproducible, investigaría qué ocurrió entre ambas.
- Si la primera ya se aparta, revisaría los volúmenes, el tiempo de mezcla y la representatividad de las muestras iniciales.
- Si la diferencia resulta demasiado pequeña para el método, dejaría abierta la comparación.

Una toma justo antes del cambio sería más útil para comprobar si las tres horas transcurridas desde el análisis inicial alteraron la referencia. La mañana siguiente serviría para estudiar persistencia. Cada opción responde a una pregunta diferente.

</details>

<a id="caso-cambio-del-16-de-diciembre-aplica-el-criterio-a-otro-día"></a>

### Aplica el criterio a otro día

El [6 de noviembre](../../operaciones/2026/11.md#dia-06) se cambiaron 16,5 L. El acuario marcó 5,7 dKH antes y después y el agua nueva, 3,8 dKH. ¿Tiene el mismo significado repetir la lectura en ambos cambios?

<details>
<summary>Comparar el tamaño de las dos diferencias esperadas</summary>

Con los mismos supuestos, 16,5 ÷ 75 = 0,22. La mezcla daría 0,78 × 5,7 + 0,22 × 3,8 = **5,282 dKH**, aproximadamente **5,3 dKH**. La bajada prevista de ≈0,42 dKH supera el paso de 0,3 dKH del test. En diciembre se esperaban apenas 0,07 dKH de subida.

En noviembre merece más atención la diferencia entre cálculo y lectura. La resolución por sí sola no determina la exactitud de las tres mediciones. El propietario no conservó la muestra de agua nueva. En una comparación futura sería útil repetir esa medición sobre la misma mezcla antes de atribuir la diferencia al lote de sal.

</details>

[Estudiar el nitrato del 6 de noviembre](../nutrientes-y-ciclo-del-nitrogeno/nitrato/nitrato.md#caso-nitrato-y-cambio) · [Evaluar los aportes de esos días](#caso-evaluar-aportes-seis-aportes-y-una-observación)

<a id="caso-evaluar-aportes"></a>

### ¿Qué podemos atribuir a un aporte?

Imagina que encuentras la anotación «5 mL». Para interpretarla necesitas el nombre del producto, el periodo y el origen de la cifra. Incluso con esos datos queda otra pregunta. ¿Qué cambio esperabas poder observar?

<a id="caso-evaluar-aportes-tres-cantidades-que-se-parecen"></a>

### Tres cantidades que se parecen

| Producto | Qué se documentó | Qué expresa la cantidad |
| --- | --- | --- |
| [AF Life Source](../../biologia/alimentacion/productos/aquaforest-life-source.md) | Depósito mineral natural. El envase adquirido indica 1000 g. | La síntesis de Veril recoge **5 mL semanales** como pauta. |
| [Easybooster Nano](../../biologia/alimentacion/productos/easy-reefs-easybooster-nano.md) | Gel de fitoplancton estabilizado. Presentación de 250 mL. | La misma síntesis recoge **0,75 mL diarios** como pauta. |
| [Fitoplancton vivo ERK](../../biologia/alimentacion/productos/fitoplancton-elite-reef-kanarias-unidad.md) | Aportes comunicados el 30 de noviembre, el 1 y el 2 de diciembre de 2026. | **50 mL**, **50 mL** y **aproximadamente 50 mL**, respectivamente. |

**¿Qué cifras se pueden sumar para reconstruir una cantidad comunicada? ¿Qué cálculo solo permite hacer una previsión?**

<details>
<summary>Conservar el producto, el periodo y la precisión</summary>

Los tres aportes de ERK suman **aproximadamente 150 mL**. La última cantidad es aproximada y esa incertidumbre se mantiene en el total. La compra de 1 L del [3 de diciembre](../../operaciones/2026/12.md#dia-03) es posterior a esas tres fechas. Descontar los 150 mL de esa compra alteraría la cronología.

Siete días a 0,75 mL/día de Easybooster Nano darían **5,25 mL** si se siguiera la pauta todos los días. La cercanía a los 5 mL semanales de Life Source es una coincidencia de volumen. Cada producto aporta materiales distintos. Para calcular la masa de un componente haría falta conocer su concentración en cada uno.

</details>

<a id="caso-evaluar-aportes-seis-aportes-y-una-observación"></a>

### Seis aportes y una observación

Del [16](../../operaciones/2026/12.md#dia-16) al [21 de diciembre](../../operaciones/2026/12.md#dia-21) se añadieron 0,75 mL diarios de Easybooster Nano. El [día 20](../../operaciones/2026/12.md#dia-20) el propietario también describió una buena apertura de los zoas al encenderse la luz.

¿Cuánto producto se puede sumar? ¿La apertura demuestra que los pólipos respondieron al alimento?

<details>
<summary>Separar la cantidad administrada de la respuesta biológica</summary>

Los seis aportes suman **6 × 0,75 mL = 4,50 mL**.

Para estudiar si la apertura sigue al encendido o al aporte, anota ambos horarios en las próximas observaciones habituales. Si los pólipos ya están abiertos antes del aporte de ese día, esa dosis no pudo iniciar la apertura. Si ambos eventos coinciden siempre, la comparación queda abierta.

En la primera jornada también hubo un [cambio de agua](#caso-cambio-del-16-de-diciembre) y los zoas acababan de llegar. Compara la [misma base en la misma fase de luz](../../biologia/coraliformes/zoanthus/README.md#medir-apertura-y-crecimiento) y distingue apertura de ingestión.

</details>

<a id="caso-evaluar-aportes-cuántas-tomas-hay-el-día-del-cambio"></a>

### ¿Cuántas tomas hay el día del cambio?

El [calendario](../../sistema/mantenimiento.md) menciona el fitoplancton vivo en la rutina diaria y en el mantenimiento biológico semanal. También incluye Nitribiotic. **Ejercicio simulado.** El registro de la mañana ya recoge 3 mL de fitoplancton vivo. Por la tarde solo tienes delante el calendario. ¿Qué cantidad puedes atribuir a cada producto al cerrar el día?

<details>
<summary>Localizar la condición de la segunda mención</summary>

El recordatorio semanal depende de que siga sin administrarse la toma diaria. El registro del ejemplo acredita **3 mL** de fitoplancton vivo. Duplicar el renglón daría 6 mL por error. Los 0,4 mL semanales de Nitribiotic son una referencia del calendario. La cantidad efectivamente administrada queda abierta hasta consultar el registro correspondiente.

Para comparar semanas, reúne las entradas por producto y fecha. Una casilla vacía deja abierta la cantidad. Un cero documentado indica que se registró expresamente la ausencia de aporte.

</details>

<a id="caso-evaluar-aportes-qué-comprobaría-un-seguimiento-de-nitribiotic"></a>

### ¿Qué comprobaría un seguimiento de Nitribiotic?

[Tropic Marin](https://www.tropic-marin-smartinfo.com/nitribiotic?lang=en) presenta Nitribiotic como un preparado con bacterias probióticas y nitrificantes. Una finalidad declarada es apoyar la nitrificación. El calendario de Veril incluye el producto y el diario permite averiguar qué se administró en una fecha concreta.

**Ejercicio hipotético.** Se registró una aplicación. Las lecturas de amoníaco total y nitrito ya estaban por debajo del límite de detección antes del aporte y volvieron a quedar por debajo después. ¿Se puede cuantificar una mejora?

<details>
<summary>Interpretar dos resultados por debajo del límite</summary>

En ambas rondas los tests describen concentraciones inferiores a lo que podían distinguir. Una reducción adicional podría quedar oculta. Tampoco se conoce la velocidad de transformación a partir de dos concentraciones bajas.

Para interpretar una serie del diario, compara método, límite, hora y carga del sistema. Sitúa las renovaciones de agua y los cambios de alimentación entre muestras. Incluso si disminuyen las lecturas, hay que considerar la dilución y la actividad del biofiltro existente antes de atribuir el cambio al producto. [Qué demostró el ciclado de Veril](../nutrientes-y-ciclo-del-nitrogeno/ciclado/seguimiento-del-ciclado.md#caso-ciclado).

</details>

<a id="caso-evaluar-aportes-dos-referencias-para-life-source"></a>

### Dos referencias para Life Source

La [pauta publicada por Aquaforest](../../biologia/alimentacion/productos/aquaforest-life-source.md#dosificación-e-incorporación-según-el-fabricante) expresa 10 mL por 100 L al menos una vez por semana. Aplicada a los 75 L nominales de Veril, la cantidad por aplicación sería 10 × 75 ÷ 100 = **7,5 mL**. ¿Por qué la tabla anterior conserva 5 mL?

<details>
<summary>Distinguir la referencia comercial de la pauta local</summary>

Los 7,5 mL proceden de una operación aritmética. Los 5 mL proceden de la síntesis del sistema. Si se compara una sola aplicación semanal, la diferencia es de 2,5 mL. La resta deja abiertos el motivo de la elección local y la cantidad administrada un día concreto.

Tampoco se puede dividir la masa del envase en gramos entre un volumen en mililitros para deducir cuántas aplicaciones quedan. Para estimar la duración habría que conocer el volumen utilizable o la masa correspondiente a una aplicación.

</details>

<a id="caso-evaluar-aportes-qué-cambió-cuando-el-agua-volvió-a-verse-clara"></a>

### ¿Qué cambió cuando el agua volvió a verse clara?

**Ejercicio simulado.** Aquaforest describe la posible turbidez tras un aporte de Life Source. Imagina que dispones de estas tres anotaciones. Los tiempos se han inventado para practicar la interpretación.

| Momento | Observación |
| --- | --- |
| Antes del aporte | Se distingue el borde completo de la roca trasera. |
| Diez minutos después | Desde el mismo sitio se distingue solo la parte superior. |
| Dos horas después | Vuelve a verse el borde completo. Se aprecia material en el fondo de la cámara técnica. |

**¿Se puede afirmar que el espumador retiró el material o que aumentó la diversidad microbiana?**

<details>
<summary>Separar tres explicaciones</summary>

La visibilidad volvió al aspecto inicial en la última toma. El material del fondo podría haber sedimentado o estar allí desde antes. Una imagen previa de la misma cámara ayudaría a distinguir ambas posibilidades.

Para estudiar la exportación, compara el contenido de la copa durante intervalos equivalentes y distingue lo recogido de lo que se retiró al vaciarla. Incluso así, la copa puede contener material de varias procedencias.

La diversidad microbiana requiere información sobre qué organismos hay y cómo se compararon las muestras. La transparencia del agua solo responde a la pregunta visual. [Seguir el destino de las partículas](../../sistema/procesamiento/README.md#qué-le-ocurre-a-la-materia).

</details>

<a id="caso-evaluar-aportes-elegir-una-comprobación-para-cada-producto"></a>

### Elegir una comprobación para cada producto

| Pregunta | Comparación útil | Qué quedaría abierto |
| --- | --- | --- |
| ¿El alimento pasa junto a la colonia? | Trayectoria visible y posición de la colonia con el mismo ajuste de circulación. | Cuánto ingirió cada organismo. |
| ¿Se siguen viendo copépodos? | [Mismos refugios, duración y fase de luz](../../biologia/microfauna/copepodos/README.md#seguimiento-en-agua-cristal-y-refugios) en fechas sucesivas. | Cuántos ejemplares permanecen ocultos y qué parte procede de reproducción. |
| ¿Cambió el fosfato durante una pauta? | [Serie de mediciones](interpretar-una-serie.md) con método, horas, aportes, limpiezas y cambios de agua. | La contribución de cada entrada cuando coinciden varias. |

[Preparar una comparación](../../sistema/mantenimiento.md#ficha-para-copiar) · [Revisar el resultado](../../sistema/circulacion/movimiento-del-display.md#interpretar-un-depósito-nuevo)

<a id="caso-tests-discrepantes"></a>

### Dos tests de nitrato dan 50 y 1 mg/L. ¿Qué hacemos con la diferencia?

Antes del cambio de agua del 6 de noviembre de 2026 hay dos cifras de nitrato en la misma fila. Para investigar la discrepancia, empieza por seguir los encabezados de la tabla. En las columnas de Salifert aparece primero el nitrito. En las de Tetra el orden se invierte.

<a id="caso-tests-discrepantes-reconstruir-qué-se-leyó"></a>

### Reconstruir qué se leyó

| Momento del 6 de noviembre | Salifert NO₂⁻ | Salifert NO₃⁻ | Tetra 7in1 NO₃⁻ | Tetra 7in1 NO₂⁻ |
| --- | --- | --- | --- | --- |
| Antes del cambio | 0–0,1, más cerca de 0 | 50 | 1 | 0 |
| Después del cambio | 0 | 25–50 | — | — |

Todas las concentraciones están en mg/L. La raya indica que esa casilla carece de lectura. La coincidencia en una fila sitúa los resultados en la misma ronda. Para asegurar que proceden de una única muestra dividida haría falta conocer la toma.

<a id="caso-tests-discrepantes-pudo-cambiar-el-orden-de-las-columnas"></a>

#### ¿Pudo cambiar el orden de las columnas?

La inversión de encabezados ofrece una pista para revisar la transcripción. La propia tabla advierte que conserva el nitrato de Tetra tal como se comunicó. Mantén el **1** en la columna original. Para justificar una corrección haría falta contrastarlo con la evidencia de aquella lectura, por ejemplo una imagen de la tira junto a su escala tomada en el momento de lectura.

<a id="caso-tests-discrepantes-pudo-influir-el-método"></a>

#### ¿Pudo influir el método?

La [tira Tetra](tetra-test-7-en-1/tetra-test-7-en-1.md#límites) aporta una referencia orientativa. En el [test Salifert](../nutrientes-y-ciclo-del-nitrogeno/nitrato/salifert-nitrate-profi-test/salifert-nitrate-profi-test.md) importa desde dónde se mira el vial. Para investigar una diferencia, conserva el color elegido, el modo de lectura, la escala y el tiempo de reacción de cada método. La [ficha de nitrato](../nutrientes-y-ciclo-del-nitrogeno/nitrato/nitrato.md#limitaciones-de-la-medición) explica por qué también interesa conocer el nitrito y las interferencias específicas del método.

<a id="caso-tests-discrepantes-práctica-con-el-registro-real"></a>

### Práctica con el registro real

Un lector promedia 50 y 1, obtiene 25,5 mg/L y observa que el resultado posterior de 25–50 incluye su promedio. Concluye que el cambio de agua apenas afectó al nitrato. ¿Qué comparación elegirías?

<details>
<summary>Reconstruir una comparación antes y después</summary>

Compara **50 con 25–50 mg/L** dentro de la serie Salifert. El intervalo posterior admite tanto una bajada como un resultado igual al de partida. Para la serie Tetra solo hay un dato de esa ronda previa. El promedio de métodos introduce un valor que ninguno produjo y cambia la referencia a mitad de la comparación.

El [balance del cambio de 16,5 L](../nutrientes-y-ciclo-del-nitrogeno/nitrato/nitrato.md#caso-nitrato-y-cambio) permite comprobar qué resultados serían compatibles con una dilución ideal. Por sí solo tampoco decide qué test se acercó más al valor real.

</details>

<a id="caso-tests-discrepantes-si-la-discrepancia-reaparece"></a>

### Si la discrepancia reaparece

Imagina una nueva muestra homogénea repartida entre ambos métodos. Dos repeticiones de cada uno vuelven a dar valores muy próximos dentro de cada método y muy apartados entre métodos. ¿Qué habrías aprendido?

<details>
<summary>Distinguir repetibilidad y exactitud</summary>

La dispersión dentro de cada método sería pequeña en esa prueba. Un error sistemático de lectura o una interferencia podrían repetirse igual. Para estudiar la exactitud serviría una referencia independiente de concentración conocida y compatible con el agua marina y los métodos. Una comparación futura caracteriza esa prueba futura. La discrepancia histórica sigue identificada en su fecha.

</details>
