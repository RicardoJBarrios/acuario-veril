# ¿Dos cambios del 10 % equivalen a uno del 20 %?

[Aprender con Veril · Nivel 2](README.md#movimiento-y-renovación-del-agua) · [Procedimiento de cambio](../cambios-de-agua.md) · [Fundamento del balance](../conocimiento/06_procesos/06_cambios-agua.md) · [Contrastar la predicción con el test de Veril del 6 de noviembre](nitrato-y-cambio.md)

Imagina que marcas una gota del agua que acabas de añadir. Si vuelves a retirar agua después de mezclar, ¿podrías llevarte esa misma gota? Esa posibilidad explica la diferencia entre un cambio único y dos tandas.

## Un ejercicio con los volúmenes de Veril

Usamos los **75 L nominales** del sistema. En este ejemplo hipotético hay 20 mg/L de una sustancia y el agua nueva contiene 0 mg/L. Se repone todo el volumen retirado, se mezcla por completo entre tandas y durante el ejercicio nada más añade ni consume esa sustancia.

**Predice el resultado.** Si dispones de 15 L de agua preparada, ¿qué concentración quedaría al usarlos todos de una vez? ¿Y al hacer dos cambios de 7,5 L?

<details>
<summary>Ver el balance paso a paso</summary>

En cada cambio permanece una fracción del agua anterior. La nueva aporta el resto. Si llamamos *f* al volumen retirado dividido por el volumen del sistema, el balance es

**Concentración final = (1 − f) × concentración inicial + f × concentración del agua nueva.**

| Escenario | Fracción retirada | Cálculo | Resultado |
| --- | ---: | --- | ---: |
| 15 L de una vez | 15 ÷ 75 = 0,20 | 20 × 0,80 + 0 × 0,20 | 16 mg/L |
| Primera tanda de 7,5 L | 0,10 | 20 × 0,90 + 0 × 0,10 | 18 mg/L |
| Segunda tanda de 7,5 L | 0,10 | 18 × 0,90 + 0 × 0,10 | 16,2 mg/L |

Al empezar la segunda tanda, una décima parte del agua acaba de entrar. De los 7,5 L que se retiran, **0,75 L** proceden de la primera reposición. Al final se han sustituido 14,25 L del agua original, el 19 % del sistema.

</details>

## Del cálculo a la medición

La diferencia prevista entre ambos resultados es de 0,2 mg/L. Antes de intentar distinguirla con un test, consulta su escala y su resolución. Una lectura posterior también puede reflejar otros aportes o consumos. Compara las [muestras del cambio](../cambios-de-agua.md#comparar-las-muestras) y revisa [cómo distinguir dilución y evolución posterior](../quimica/nutrientes-y-ciclo-del-nitrogeno.md#dilución-rebote-y-efecto-sostenido).

**Cambia una condición.** Si el agua nueva contiene 5 mg/L y solo se han podido retirar y reponer 12 L de los 15 previstos, ¿qué valor esperarías después de un único cambio?

<details>
<summary>Resolver con el volumen realmente intercambiado</summary>

La fracción es 12 ÷ 75 = 0,16. El resultado previsto es **20 × 0,84 + 5 × 0,16 = 17,6 mg/L**. Usar 15 L daría 17 mg/L. Por eso interesa distinguir lo que cabe en la [estación de mezcla](../quimica/salinidad/estacion-de-mezcla-de-agua-salada.md), lo que se preparó y lo que se intercambió.

</details>

[Calcular el volumen útil del barril](mezcla.md) · [Contrastar la predicción con el cambio del 6 de noviembre](nitrato-y-cambio.md)
