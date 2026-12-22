# ¿Cuánto explica el cambio de agua del 16 de diciembre?

[Aprender con Veril · Nivel 3](README.md#cómo-investigar-una-pregunta) · [Registro del día](../operaciones/2026/12.md#dia-16) · [Ficha para otra intervención](../conocimiento/08_practicas/05_aprender-de-una-intervencion.md#ficha-para-copiar)

El 16 de diciembre de 2026 se renovaron 7,5 L. ¿Bastaría la mezcla de las dos aguas para explicar las lecturas de la noche? Vamos a reconstruir la comparación mirando primero los datos que se conocían por la mañana. Las predicciones son un ejercicio retrospectivo.

## 1. Predice antes de mirar el resultado

A las 10:00 se analizaron el acuario y la [mezcla preparada la víspera](../operaciones/2026/12.md#dia-15). El cambio se hizo a las 13:00. Usa los 75 L nominales de Veril y supone que las concentraciones de las dos muestras se mantuvieron hasta entonces.

| Magnitud | Veril a las 10:00 | Mezcla a las 10:00 |
| --- | ---: | ---: |
| Nitrato, Salifert con estimación colorimétrica asistida | ≈18 mg/L | ≈0,15 mg/L |
| Fósforo, Hanna HI736 | 30 ppb | 16 ppb |
| Alcalinidad, Salifert | 7,3 dKH (0,52 mL) | 8,0 dKH (0,48 mL) |

¿Qué bajaría, qué subiría y qué diferencia podría quedar oculta en la escala del test? Para estimar el efecto inmediato, supone una única retirada y reposición, mezcla completa y ausencia de otros aportes o consumos durante el intercambio.

<details>
<summary>Calcular el efecto de la mezcla</summary>

La [fracción renovada](dilucion.md) es 7,5 ÷ 75 = 0,10. Por cada diez partes del volumen final, nueve proceden del acuario y una de la mezcla.

| Magnitud | Cálculo | Predicción inmediata |
| --- | --- | ---: |
| NO₃ | 0,90 × 18 + 0,10 × 0,15 | ≈16,2 mg/L |
| P | 0,90 × 30 + 0,10 × 16 | 28,6 ppb |
| KH | 0,90 × 7,3 + 0,10 × 8,0 | 7,37 dKH |

El cambio previsto en KH es de solo 0,07 dKH. La [resolución declarada del test](../quimica/alcalinidad/salifert-carbonate-hardness-alcalinity-profi-test.md#resolución-variación-y-desviación) es de 0,3 dKH. Sería posible obtener la misma fila de la tabla antes y después.

</details>

## 2. Contrasta las predicciones con la noche

<details>
<summary>Abrir la ronda de las 21:45</summary>

Transcurrieron **8 h 45 min desde el cambio** y **11 h 45 min entre análisis**. El [diario](../operaciones/2026/12.md#dia-16) recoge además 0,75 mL de Easybooster Nano tras arrancar las bombas, limpieza e incorporación de cuatro grupos de zoas.

| Magnitud | Lectura a las 21:45 | Qué permite concluir |
| --- | ---: | --- |
| NO₃ | 16 mg/L | La lectura es compatible con la dilución estimada. El 18 inicial se estimó entre los parches de 10 y 25 mg/L y el 0,15 de la mezcla quedó por debajo del primer parche positivo de la escala lateral. La diferencia de unas décimas no permite cuantificar consumo. |
| P | 27 ppb | La lectura queda 1,6 ppb por debajo de la predicción. El [HI736](../quimica/fosfato/hanna-hi736.md#especificaciones) declara una exactitud de ±5 ppb ±5 % de la lectura a 25 °C. Esa diferencia aislada aporta poca evidencia de una retirada adicional de fósforo. |
| KH | 7,3 dKH (0,52 mL) | Se repitió la posición final del émbolo. El cambio previsto era menor que la resolución. Queda abierta la evolución entre las dos tomas. |

Los 27 ppb de P equivalen a **0,083 ppm de PO₄** al redondear 27 × 3,066 ÷ 1.000. Ambas cifras proceden de una sola lectura. Contarlas como dos pruebas independientes duplicaría la evidencia.

</details>

## 3. Elige la siguiente comprobación

Imagina que en otro cambio ordinario puedes añadir una sola ronda de análisis. ¿La situarías justo antes del cambio, una vez mezclada el agua o a la mañana siguiente? Explica qué incertidumbre reducirías.

<details>
<summary>Elegir la hora según la pregunta</summary>

Si interesa distinguir el efecto inmediato de la evolución posterior, elegiría una toma **una vez completada la mezcla**, anotando la hora y los aportes que ya se hayan hecho. Compararía esa muestra con la de la noche usando el mismo método y punto de toma.

- Si la primera lectura coincide con el balance y la nocturna se aparta de forma reproducible, investigaría qué ocurrió entre ambas.
- Si la primera ya se aparta, revisaría los volúmenes, el tiempo de mezcla y la representatividad de las muestras iniciales.
- Si la diferencia resulta demasiado pequeña para el método, dejaría abierta la comparación.

Una toma justo antes del cambio sería más útil para comprobar si las tres horas transcurridas desde el análisis inicial alteraron la referencia. La mañana siguiente serviría para estudiar persistencia. Cada opción responde a una pregunta diferente.

</details>

## Aplica el criterio a otro día

El [6 de noviembre](../operaciones/2026/11.md#dia-06) se cambiaron 16,5 L. El acuario marcó 5,7 dKH antes y después y el agua nueva, 3,8 dKH. ¿Tiene el mismo significado repetir la lectura en ambos cambios?

<details>
<summary>Comparar el tamaño de las dos diferencias esperadas</summary>

Con los mismos supuestos, 16,5 ÷ 75 = 0,22. La mezcla daría 0,78 × 5,7 + 0,22 × 3,8 = **5,282 dKH**, aproximadamente **5,3 dKH**. La bajada prevista de ≈0,42 dKH supera el paso de 0,3 dKH del test. En diciembre se esperaban apenas 0,07 dKH de subida.

En noviembre merece más atención la diferencia entre cálculo y lectura. La resolución por sí sola no determina la exactitud de las tres mediciones. El propietario no conservó la muestra de agua nueva. En una comparación futura sería útil repetir esa medición sobre la misma mezcla antes de atribuir la diferencia al lote de sal.

</details>

[Estudiar el nitrato del 6 de noviembre](nitrato-y-cambio.md) · [Evaluar los aportes de esos días](evaluar-aportes.md#cuatro-aportes-y-una-observación)
