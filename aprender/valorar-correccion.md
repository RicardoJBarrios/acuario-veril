# ¿Qué falta antes de calcular una corrección química?

[Aprender con Veril · Nivel 3](README.md#investigar-una-discrepancia) · [Referencias químicas de Veril](../sistema/01_dimensiones/05_quimica.md#referencias-químicas-para-la-maduración) · [Unidades de calcio y magnesio](calcio-y-magnesio.md)

El [resumen del 16 de diciembre](../estado-del-sistema.md#mediciones-fechadas) recoge aproximadamente **419 mg/L de calcio**. La referencia de Veril para la maduración abarca **380–450 mg/L**. ¿Por qué una hoja de cálculo podría sugerir un ajuste incluso con un resultado dentro del intervalo?

Si la hoja resta la lectura de un único valor elegido como objetivo, casi siempre encontrará alguna diferencia. Para interpretar esa diferencia interesa saber por qué se eligió el objetivo, qué precisión tiene el método y si existe un consumo medido. El [escenario de Veril](../sistema/03_biologia/03_escenarios/01_escenario-unificado-veril.md#parámetros-y-criterios-de-diseño) vincula la valoración de aportes de calcio, magnesio y potasio al consumo observado.

## Revisar una hoja de cálculo

| Dato | Pregunta de comprobación | Qué error detecta |
| --- | --- | --- |
| Lectura original | ¿Qué test, versión, unidad y fecha la acompañan? | Restar ppm a mg/L como si fueran cifras de la misma escala. |
| Referencia elegida | ¿Es un intervalo, un valor orientativo o una meta adoptada? | Convertir una referencia en una orden de ajuste. |
| Serie comparable | ¿Qué pasó entre las muestras, incluida la salinidad y los cambios de agua? | Atribuir a consumo una diferencia que también podría explicar la mezcla. |
| Volumen | ¿Se habla del display, del sistema nominal o del volumen efectivo de agua? | Aplicar al conjunto el volumen de una sola zona. |
| Producto | ¿La etiqueta corresponde a la formulación y presentación disponibles? | Trasladar una equivalencia de un producto a otro de nombre parecido. |
| Concentración y límites | ¿Qué cantidad del elemento aporta cada unidad de producto y qué condiciones establece el fabricante? | Confundir masa de compuesto con masa del elemento o volumen de envase con concentración. |

## Práctica de unidades con un ejemplo ficticio

Una hoja de prueba trabaja con una diferencia hipotética de **2 mg/L** de un elemento. Una celda usa 60 L y otra 75 L. ¿Qué representan los dos resultados? ¿Alguno permite conocer los mililitros de producto?

<details>
<summary>Seguir las unidades hasta donde permiten llegar</summary>

Al multiplicar mg/L por L quedan miligramos del elemento. La primera celda da 120 mg y la segunda 150 mg. Usar 60 en vez de 75 reduce el resultado un 20 % respecto al cálculo de 150 mg.

En Veril, [60 L y 75 L son referencias nominales](urna.md) del display y del sistema, respectivamente. La masa calculada cambia con el volumen elegido. Para expresarla como volumen de una solución haría falta conocer cuántos miligramos de ese mismo elemento contiene cada mililitro de la formulación concreta. El ejemplo cuantifica la diferencia entre supuestos, sin proponer una dosis.

</details>

## ¿Cabe la corrección en un día?

**Simulación de una hoja de cálculo para otro acuario de 100 L efectivos.** La [ficha oficial de Tropic Marin Calcium, referencia 28864](https://www.tropic-marin-smartinfo.com/calcium?lang=en) describe una solución concentrada. En 100 L, el fabricante relaciona 50 mL de producto con una subida de 10 mg/L de calcio. El máximo indicado para ese volumen es de 150 mL diarios, equivalentes a 30 mg/L.

Una hoja calcula una diferencia hipotética de 40 mg/L y propone repartir el total en dos tomas iguales el mismo día. ¿Qué comprobación falla? ¿Qué cambiaría si ya se hubiera añadido parte de la cantidad diaria?

<details>
<summary>Comprobar el total diario y la medida siguiente</summary>

La equivalencia de la ficha da 40 ÷ 10 × 50 = **200 mL**. Dos tomas de 100 mL el mismo día siguen sumando 200 mL. Rebasan el máximo de 150 mL. Si ya se hubieran contabilizado 60 mL ese día, el margen aritmético sería 150 − 60 = **90 mL**.

En la hoja, dos jornadas de 100 mL cada una respetarían el límite por día si no hubiera otros aportes de ese producto. Para comprobar por qué conviene recalcular, imagina que después de la primera jornada el análisis confirmado deja una diferencia de solo 10 mg/L. La equivalencia teórica restante sería 50 mL. Repetir automáticamente los 100 mL iniciales duplicaría esa cantidad.

El máximo limita el cálculo. La decisión depende del rango, la necesidad confirmada, la salinidad, la medición posterior y la formulación concreta. Para Veril, el calcio del ejemplo inicial de esta página ya está dentro del intervalo de referencia. Este ejercicio no establece una dosis para el acuario.

</details>

[Estudiar una demanda sostenida](consumo-kh.md#dos-semanas-y-un-cambio-de-agua) · [Comparar puntos de aporte](circulacion.md#adónde-llega-un-aporte)

## Práctica de interpretación

Una sola muestra de calcio aparece en dos columnas de un informe, una con 400 ppm y otra con 409,20 mg/L. La hoja interpreta la segunda como medición posterior y calcula una subida. ¿Qué comprobarías antes de investigar el producto?

<details>
<summary>Volver a la identidad de la muestra</summary>

El [ejemplo del kit Salifert](calcio-y-magnesio.md#leer-y-convertir) muestra que 400 × 1,023 = 409,20 bajo la hipótesis de densidad de 1,023 kg/L. Ambas columnas pueden describir la misma determinación. Comprueba el identificador de muestra y conserva el dato original junto a su conversión. Para calcular una tendencia necesitas mediciones de momentos distintos.

</details>

[Investigar una caída de alcalinidad](consumo-kh.md) · [Contrastar con un informe de laboratorio](informe-icp.md)
