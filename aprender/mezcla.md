# ¿Alcanza un barril para tres cambios de agua?

[Aprender con Veril · Nivel 2](README.md#movimiento-y-renovación-del-agua) · [Estación de mezcla](../quimica/salinidad/estacion-de-mezcla-de-agua-salada.md#alcance-del-volumen-útil) · [Cambios de agua](../cambios-de-agua.md)

El diseño de Veril parte de un barril de 30 L y una preparación de 27 L. Para planificar tres entregas de 7,5 L hay que comprobar por separado la composición del agua y cuánto se puede extraer.

## Leer la misma mezcla en dos escalas

Imagina dos anotaciones de la misma muestra, «35 ppt» y «1,0264». La primera expresa salinidad en la escala de partes por mil. La segunda puede expresar gravedad específica, el cociente entre la densidad de la muestra y la del agua pura.

Consulta las [equivalencias](../quimica/salinidad/salinidad.md#escalas-y-equivalencias). Ambos números son compatibles aproximadamente para agua marina a 25 °C con referencia SG 25/25. El segundo 25 indica la temperatura del agua pura. Si solo encuentras «1,0264», recupera la escala y la referencia antes de atribuir una diferencia a la mezcla. En el [manual D-D](../quimica/salinidad/dd-atc-natural-sea-water-refractometer.md#calibración) puedes revisar cómo se ajusta el instrumento.

## ¿Cambió el acuario o cambió la lectura?

El [calendario](../planes-y-procedimientos/operacion-recurrente/05_mantenimiento-preventivo.md#al-revisar-instrumentos-y-equipos) incluye una comprobación mensual del refractómetro con referencia de 35 ppt. El [manual D-D](../quimica/salinidad/dd-atc-natural-sea-water-refractometer.md#calibración) distingue el ajuste a cero y el uso de una disolución de referencia. Comprueba las condiciones de temperatura especificadas para la referencia y el instrumento.

**Ejercicio simulado.** El acuario marcaba 35 ppt en la revisión anterior. Hoy marca 36 ppt. Una referencia de 35 ppt marca también 36 ppt. Tras revisar el instrumento conforme al manual, la referencia marca 35 ppt y una nueva muestra del acuario marca 35 ppt. ¿Cuánto habría cambiado la salinidad si solo miraras las dos primeras lecturas del acuario?

<details>
<summary>Comparar la referencia antes de interpretar el cambio</summary>

Habrías anotado una subida aparente de 1 ppt. La referencia presentó la misma diferencia. Al repetir la medición tras la revisión, el agua vuelve a dar 35 ppt. El episodio pone en duda la primera lectura de hoy. Si solo guardaras la referencia final, perderías la pista que explica por qué se repitió la prueba.

Conserva las lecturas previas y posteriores con sus condiciones. Este contraste en un punto no permite descontar 1 ppt de todo el historial. Para detectar restos de sal de otra muestra, revisa también la [limpieza del prisma y la pipeta](../quimica/salinidad/dd-atc-natural-sea-water-refractometer.md#cómo-medir-la-salinidad-del-acuario).

</details>

## Seguir el volumen previsto

| Momento | Agua en el barril según el cálculo |
| --- | ---: |
| Preparación | 27 L |
| Tras la primera entrega | 19,5 L |
| Tras la segunda | 12 L |
| Tras la tercera | 4,5 L |

Los 3 L entre la capacidad nominal y la preparación quedan libres al principio. Los 4,5 L del final son agua que quedaría dentro si se completaran las tres entregas sin otras pérdidas.

## Práctica hipotética

La bomba deja de entregar agua cuando quedan 5 L. Las dos primeras entregas fueron completas. ¿Cuánto podrá entregar en la tercera si despreciamos el agua retenida en la manguera?

<details>
<summary>Calcular el límite y elegir dónde medir</summary>

Quedan 12 L y solo se pueden extraer 12 − 5 = 7 L. Faltan 0,5 L para la tercera entrega. Mide lo que llega al recipiente de destino y lo que queda en el barril. Si la manguera termina con más agua que al inicio, parte de lo extraído tampoco habrá llegado al destino.

Para documentar la prueba conserva por separado el volumen previsto, el entregado y la salinidad medida antes de usar el agua.

</details>

¿Qué cambia en [el cálculo de dilución](dilucion.md) si utilizas el volumen entregado?
