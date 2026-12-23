# ¿Qué cambió en el agua de Veril?

[Química del agua](README.md) · [Mediciones fechadas](../estado-del-sistema.md#mediciones-fechadas) · [Aprender a comparar resultados](../aprender/README.md#relacionar-biología-y-química)

Una tabla de últimos resultados permite localizar una cifra. Para explicar un cambio hay que reconstruir el orden de las muestras y de las intervenciones. Practica primero con los datos de Veril y después con un cambio de agua simulado.

## Reconstruir dos fechas

En la [tabla de mediciones de diciembre de 2026](../estado-del-sistema.md#mediciones-fechadas), agrupa las diez filas por fecha. **¿Podrías determinar la fracción de amoníaco libre del día 12 con el pH de la tabla?**

<details>
<summary>Ordenar los resultados por fecha y magnitud</summary>

| Muestra | Qué puedes comparar |
| --- | --- |
| [12 de diciembre](../operaciones/2026/12.md#dia-12) | Localiza amoníaco total y nitrito. Comprueba qué resultado de nitrito procede del diario. |
| [23 de diciembre, antes del cambio](../operaciones/2026/12.md#dia-23) | Las otras ocho filas proceden de esta muestra. El acuario y el agua preparada dieron 35 ppt por separado. |

Para reconstruir la semana anterior al cambio del 23, consulta también las dos muestras del día 16.

| Muestra | Qué puedes comparar |
| --- | --- |
| [16 de diciembre, 10:00](../operaciones/2026/12.md#dia-16) | Lee juntos pH, alcalinidad, calcio y magnesio. Distingue la muestra de Veril de la mezcla del barril. |
| 16 de diciembre, 21:45 | Contrasta temperatura, salinidad, alcalinidad, nitrato y fósforo con la ronda de la mañana. El fosfato se calcula a partir del fósforo. |

La [proporción de NH₃ dentro del total](amonio/amonio.md) depende del pH, la temperatura y la salinidad de la muestra. Los valores del día 23 no reconstruyen las condiciones del 12. Además, el 0,0 comunicado conserva la resolución del ensayo. Atribuirle una concentración exacta de NH₃ libre excedería lo que aporta el test.

</details>

## Comparar con la referencia adecuada

Las [referencias de maduración](../sistema/01_dimensiones/05_quimica.md#referencias-químicas-para-la-maduración) responden a preguntas distintas. Prueba a interpretar estas tres diferencias antes de decidir si interesa repetir la medida.

| Comparación del 16 de diciembre | Cálculo | Lectura |
| --- | --- | --- |
| Salinidad frente al objetivo | 35,5 − 35 = +0,5 ppt | Describe la distancia al objetivo. Para investigar una posible concentración del agua interesa conocer el nivel, la reposición y la escala del instrumento. |
| KH frente a la banda de comparación | 7 ≤ 7,3 ≤ 8 dKH | El resultado cae dentro de la banda local. Para estimar una variación diaria hace falta otra fecha comparable. |
| Calcio frente al nominal | ≈419 − 420 ≈ −1 mg/L | El resultado está dentro de 380–450 mg/L. La resta compara con una referencia aproximada. El [ejercicio de corrección](../aprender/valorar-correccion.md) explica por qué importa la unidad. |

## Entre los cambios del 16 y el 23

Compara las muestras de Veril del [16](../operaciones/2026/12.md#dia-16) y del [23 de diciembre](../operaciones/2026/12.md#dia-23). Las columnas de los extremos corresponden al agua del acuario antes de cada cambio de 7,5 L. La central recoge la primera ronda disponible después del cambio del 16.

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

**Nutrientes.** El nitrato del 23 queda entre las dos lecturas del 16. Las estimaciones de 17 y 18 mg/L caen entre los mismos parches de 10 y 25 mg/L. La diferencia entre 27 y 26 ppb de fósforo equivale a un solo paso de pantalla del [HI736](fosfato/hanna-hi736.md#especificaciones). Estas diferencias aportan poca evidencia de acumulación o descenso sostenido.

**Alcalinidad, calcio y magnesio.** El KH se repite en las tres tomas. Entre las muestras previas a los cambios, ambas a 35 ppt, el calcio subió 20 ppm y el magnesio 30 ppm. Falta una medida de ambos tras el cambio del 16 para separar el efecto de la mezcla de la evolución posterior. El KH coincidente tampoco permite calcular el consumo diario.

## Separar el efecto de la mezcla

**Ejercicio simulado.** Las cifras siguientes son inventadas y se expresan como concentraciones de un modelo ideal. Usamos los [75 L nominales y el cambio de 7,5 L](../sistema/01_dimensiones/05_quimica.md#aplicación-adoptada) de Veril. Suponemos mezcla completa, retirada y reposición del mismo volumen y ausencia de otros procesos durante la mezcla.

| Parámetro | Antes | Agua nueva | Al mezclar, según el modelo | 48 horas después, dato simulado |
| --- | ---: | ---: | ---: | ---: |
| Nitrato (mg/L) | 20 | 0 | ¿? | 20 |
| Alcalinidad (dKH) | 8,0 | 7,0 | ¿? | 7,6 |
| Calcio (mg/L) | 400 | 450 | ¿? | 405 |

**¿Puede bajar el nitrato y subir el calcio en el mismo cambio de agua? ¿Qué parte del descenso de KH explica la mezcla?**

<details>
<summary>Calcular las tres predicciones</summary>

La fracción sustituida es 7,5 ÷ 75 = 0,10. Para estas magnitudes, la [predicción de mezcla](../aprender/dilucion.md) suma el aporte del 90 % que permanece y el del 10 % que entra.

| Parámetro | Cálculo al mezclar | Diferencia entre el dato de 48 h y la predicción |
| --- | --- | --- |
| Nitrato | 0,90 × 20 + 0,10 × 0 = 18 mg/L | 20 − 18 = +2 mg/L |
| Alcalinidad | 0,90 × 8,0 + 0,10 × 7,0 = 7,9 dKH | 7,6 − 7,9 = −0,3 dKH |
| Calcio | 0,90 × 400 + 0,10 × 450 = 405 mg/L | 405 − 405 = 0 mg/L |

El agua nueva contiene menos nitrato y más calcio que la inicial. La mezcla explica que se muevan en sentidos distintos. Del descenso total de 0,4 dKH, el modelo explica 0,1 dKH. Los 0,3 dKH restantes son una diferencia respecto a una predicción. Para llamarla consumo habría que contrastar la mezcla real, las demás entradas y salidas y la variabilidad del test.

El nitrato coincide al principio y al final. Entre medias pudo bajar y volver a subir. El calcio final coincide con la predicción incluso si hubo aportes y consumos que se compensaron.

</details>

## Elegir una muestra que distinga explicaciones

Si solo pudieras añadir una ronda de mediciones al ejercicio, ¿cuándo la harías?

<details>
<summary>Comparar dos historias compatibles con el resultado final</summary>

Mide tras homogeneizar el agua y anota cuánto tiempo ha pasado. Si el nitrato da 18 mg/L y después 20 mg/L, el cambio posterior merece investigación. Si ya da 20 mg/L tras mezclar, revisa primero la predicción, el volumen efectivo y las muestras de partida.

Antes de elegir entre ambas historias comprueba si el método distingue 18 de 20 mg/L. Una lectura que abarque ambos valores deja la cuestión abierta. En el [cambio del 6 de noviembre](../aprender/nitrato-y-cambio.md) puedes ver cómo un intervalo admite predicciones distintas.

</details>

Para repetir el análisis usa la [ficha de intervención](../conocimiento/08_practicas/05_aprender-de-una-intervencion.md#ficha-para-copiar). Conserva por separado la lectura inicial, el agua entrante, la predicción, la medición tras mezclar y la evolución posterior. Para estudiar una oscilación de pH, sigue el [ejercicio sobre pH y KH](../aprender/ph-y-kh.md) en lugar de promediar valores de pH con esta fórmula.

[Comparar el cambio del 16 de diciembre con el del 6 de noviembre](../aprender/cambio-del-16-de-diciembre.md)
