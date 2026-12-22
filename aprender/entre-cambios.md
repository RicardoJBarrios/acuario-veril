# ¿Por qué vuelve a subir el nitrato entre cambios de agua?

[Aprender con Veril · Nivel 2](README.md#relacionar-biología-y-química) · [Balance de mezcla](../conocimiento/06_procesos/06_cambios-agua.md#balance-simple-de-mezcla) · [Comparar las muestras](../cambios-de-agua.md#comparar-las-muestras)

Imagina que cada semana mides el nitrato justo antes de cambiar agua y siempre obtienes 20 mg/L. ¿Está retirando nitrato el cambio? ¿Se está acumulando entre una semana y otra? Para responder a las dos preguntas necesitas mirar en momentos distintos.

## Tres semanas simuladas

Usaremos los [75 L nominales del sistema y 7,5 L por cambio](../sistema/01_dimensiones/05_quimica.md#aplicación-adoptada). En el ejercicio suponemos que el volumen efectivo coincide con el nominal, que el agua está bien mezclada y que se mantiene el mismo volumen entre muestras. Los valores son ficticios y se tratan como exactos para practicar el cálculo. Todas las concentraciones se expresan en mg/L de NO₃⁻.

| Semana | Antes del cambio | Agua nueva | Tras mezclar | Antes del cambio siguiente |
| --- | ---: | ---: | ---: | ---: |
| 1 | 20 | 0 | 18 | 20 |
| 2 | 20 | 0 | 18 | 20 |
| 3 | 20 | 5 | 18,5 | 20 |

La última columna de una semana y la primera de la siguiente corresponden a la misma toma. Dibuja la serie en orden temporal. ¿En qué momento se separa la tercera semana de las anteriores?

<details>
<summary>Leer la serie y calcular la variación neta</summary>

La secuencia es **20 → 18 → 20 → 18 → 20 → 18,5 → 20**. Una gráfica con solo las cuatro muestras previas a los cambios sería una línea horizontal.

Cada cambio sustituye 7,5 ÷ 75 = 0,10 del agua. En las semanas 1 y 2, el 90 % que permanece aporta 0,90 × 20 = 18 mg/L al resultado. En la tercera, el agua entrante aporta además 0,10 × 5 = 0,5 mg/L.

| Intervalo | Semanas 1 y 2, cada una | Semana 3 |
| --- | ---: | ---: |
| Durante el cambio | 18 − 20 = −2 mg/L | 18,5 − 20 = −1,5 mg/L |
| Desde la mezcla hasta la siguiente toma semanal | 20 − 18 = +2 mg/L | 20 − 18,5 = +1,5 mg/L |
| Entre dos muestras previas consecutivas | 20 − 20 = 0 mg/L | 20 − 20 = 0 mg/L |

En las tres semanas el cambio reduce la concentración y después se recupera el valor inicial. El aumento entre cambios resume el efecto conjunto de entradas, transformaciones, consumo y retiradas. Para atribuirlo a la alimentación habría que conocer las demás contribuciones.

</details>

## ¿Cuánto salió realmente del sistema?

En la tercera semana se retiran 7,5 L con 20 mg/L. Alguien anota «150 mg de nitrato eliminados». ¿Qué representa esa cifra si la mezcla de reposición contiene nitrato?

<details>
<summary>Comprobar el resultado por dos caminos</summary>

- **Agua que sale.** 7,5 L × 20 mg/L = 150 mg de NO₃⁻.
- **Agua que entra.** 7,5 L × 5 mg/L = 37,5 mg de NO₃⁻.
- **Retirada neta durante el cambio.** 150 − 37,5 = **112,5 mg de NO₃⁻**.

La caída de concentración en los 75 L da el mismo resultado. (20 − 18,5) mg/L × 75 L = **112,5 mg**. Esta cuenta solo sigue el nitrato disuelto. El material que pudiera salir al sifonar el fondo necesitaría otra medición.

</details>

## ¿Lo distinguiría el test?

Las muestras posteriores difieren en 0,5 mg/L. Imagina que la carta solo permite situar ambas entre 10 y 25 mg/L. ¿Qué conservarías como lectura y qué muestra ayudaría a comprobar el origen de la diferencia?

<details>
<summary>Separar la predicción de la lectura</summary>

Conserva **10–25 mg/L** en las dos lecturas del ejemplo. Los valores 18 y 18,5 pertenecen al modelo. El intervalo contiene ambos y también el valor inicial de 20 mg/L.

En el agua nueva, las dos hipótesis difieren en 5 mg/L. Tras mezclar solo difieren en 0,5 mg/L. Una muestra de la preparación antes del cambio ofrece una diferencia diez veces mayor. Comprueba qué intervalo distingue el [método de nitrato](../quimica/nitrato/README.md) en esa zona de la escala.

</details>

## Aplicarlo a Veril

En el [cambio del 6 de noviembre](nitrato-y-cambio.md) el resultado posterior quedó entre 25 y 50 mg/L. Vuelve a ese caso y localiza la diferencia entre el volumen realmente sustituido y los 7,5 L de esta simulación. Para comparar futuras semanas usa la [ficha de intervención](../conocimiento/08_practicas/05_aprender-de-una-intervencion.md#ficha-para-copiar) y anota también qué otras tareas coincidieron con el cambio.

[Seguir tres parámetros a la vez](../quimica/interpretar-una-serie.md) · [Evaluar los aportes](evaluar-aportes.md)
