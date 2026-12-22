# ¿Por qué sale menos agua si el enchufe marca lo mismo?

[Aprender con Veril · Nivel 2](README.md#movimiento-y-renovación-del-agua) · [Hardware](../conocimiento/04_hardware/README.md) · [Historial de las bombas](historial-retorno.md)

La [Jebao DC-650](../conocimiento/04_hardware/jebao-dc-650/jebao-dc-650.md) permite regular la velocidad en ocho pasos. El propietario buscaba [regular el flujo y trabajar habitualmente a potencia media](../planes-y-procedimientos/01_sustitucion-bomba-retorno-jebao-dc-650.md#decisión-y-estado). ¿Bastaría con elegir el cuarto paso para conseguir la mitad de los 650 L/h del manual?

El manual da un máximo y describe los botones. Para saber cuánto llega al display hay que medir a la salida con el recorrido instalado. La [toma eléctrica](../conocimiento/04_hardware/sonoff-s60zbtpf/sonoff-s60zbtpf.md) aporta otra pista, la potencia que demanda el conjunto conectado en ese momento.

## Tres series de recogidas

**Ejercicio simulado.** Todos los datos de la tabla son ficticios. Imagina la misma bomba, ajuste, nivel y salida. Cada recogida dura diez segundos. Entre B y C se limpia la entrada y se vuelve a montar el conjunto.

| Serie | Potencia indicada | Primera recogida | Segunda | Tercera |
| --- | ---: | ---: | ---: | ---: |
| A · Referencia inicial | 7,0 W | 790 mL | 800 mL | 810 mL |
| B · Se aprecia menos salida | 7,0 W | 610 mL | 590 mL | 600 mL |
| C · Tras el mantenimiento | 7,0 W | 760 mL | 770 mL | 780 mL |

**¿Cuánto caudal se perdió entre A y B? ¿Qué proporción de esa pérdida se recuperó?**

<details>
<summary>Calcular los caudales y elegir el denominador</summary>

En A se recogieron 790 + 800 + 810 = 2.400 mL en 30 segundos de recogida. El caudal medio es 2,4 L ÷ 30 s × 3.600 s/h = **288 L/h**.

| Serie | Volumen total en 30 s | Caudal medio | Intervalo de las tres recogidas individuales |
| --- | ---: | ---: | ---: |
| A | 2,40 L | 288 L/h | 284,4–291,6 L/h |
| B | 1,80 L | 216 L/h | 212,4–219,6 L/h |
| C | 2,31 L | 277,2 L/h | 273,6–280,8 L/h |

- La pérdida fue de 288 − 216 = 72 L/h. Respecto al caudal inicial supone 72 ÷ 288 = **25 %**.
- La recuperación fue de 277,2 − 216 = 61,2 L/h. Respecto a lo perdido supone 61,2 ÷ 72 = **85 %**.
- El caudal final representa 277,2 ÷ 288 = **96,25 % del inicial**.

Los intervalos describen la dispersión observada en cada serie. Quedan fuera errores que se repitan en todas las recogidas, como perder parte del chorro de forma sistemática. La diferencia restante de 10,8 L/h entre A y C merece otra comparación antes de darla por persistente.

</details>

## Qué investigaría después

| Explicación posible | Qué buscaría en la comparación |
| --- | --- |
| La entrada restringía el paso | Estado de la entrada antes de limpiar y evolución del caudal si vuelve a acumularse material. |
| El montaje cambió la salida | Comparación de la altura, orientación y recorrido antes y después de reinstalar la bomba. |
| La recogida perdió parte del chorro | Vista de la salida y del recipiente durante cada toma. Una serie repetible puede conservar el mismo error. |
| La potencia parece constante porque se está leyendo un dato antiguo | Hora de actualización de cada lectura y correspondencia con los intervalos de recogida. |

En el ejercicio, la caída de caudal es visible en las tres recogidas de B aunque la potencia indicada se mantenga. La recuperación coincide con dos acciones, limpiar y volver a montar. Para distinguir sus efectos haría falta una comparación que las separase.

## Volver a Veril

En el [episodio de la Micra](historial-retorno.md) se encontró el filtro obstruido y se midió antes y después. En la Jebao se documentó la instalación y se comunicó la comprobación de funcionamiento. Para iniciar una serie propia de la Jebao conserva la identificación de la bomba, el paso del controlador, la [rejilla de aspiración](piezas-3d.md), el recorrido, el nivel y cada par de volumen y tiempo.

[Preparar una comparación antes y después](../conocimiento/08_practicas/05_aprender-de-una-intervencion.md#ficha-para-copiar) · [Estudiar qué zonas reciben el movimiento](circulacion.md)
