# Tres incidencias del retorno, tres formas de comprobar la recuperación

[Aprender con Veril · Nivel 3](README.md#supervisión-diagnóstico-y-decisiones) · [Guía de incidencias](../planes-y-procedimientos/operacion-recurrente/04_supervision-e-incidencias.md) · [Circuito de agua](urna.md)

Si en el diario solo lees «el retorno volvió a funcionar», ¿qué tendrías que buscar para saber qué se recuperó? En cada episodio de 2026, elige primero la comprobación que responde al síntoma. Después abre el resultado y contrástalo con la fuente.

## 1. La bomba queda parcialmente descubierta

El [5 de septiembre](../operaciones/2026/09.md#dia-05), durante el primer llenado, bajó el nivel de la cámara al activar el retorno. Parte de la bomba quedó al descubierto, aparecieron muchas microburbujas y se apagó el retorno.

**¿Qué dato pedirías tras el arranque del día siguiente?** Elige entre la capacidad de los recipientes, la presencia de agua en la salida o la inmersión de la bomba y la evolución de las burbujas.

<details>
<summary>Contrastar con la observación del 6 de septiembre</summary>

El [día 6](../operaciones/2026/09.md#dia-06) se añadieron aproximadamente 7 L de agua de mar y se reactivó el retorno. El display quedó a unos 35 mm del borde y la cámara de retorno a unos 170 mm del suyo. Desde mediodía, durante la observación, la bomba permaneció sumergida y funcionó sin vórtice, aspiración de aire ni microburbujas anómalas.

**Conclusión defendible.** Durante la observación posterior al llenado y arranque se recuperó la inmersión y dejaron de apreciarse los síntomas. Ver agua en la salida habría respondido solo a la pregunta de si circulaba agua.

Los 7 L describen aquel montaje inicial. Si volviera a bajar el nivel, comparar el [reparto entre cámaras](niveles.md) y las entradas y salidas de agua permitiría distinguir una pérdida de volumen de una restricción de paso. La [reposición de evaporación](reposicion.md) tiene una finalidad distinta del llenado inicial.

</details>

## 2. La salida vuelve a encenderse y la pantalla indica apagado

En una prueba anterior al [registro del 29 de septiembre](../operaciones/2026/09.md#dia-29), el propietario observó que la salida de la toma volvía a encenderse de inmediato aunque Home Assistant la mostraba apagada. Identificó la función temporizada de la toma y la desactivó.

**¿Qué demuestra la lectura posterior de 0 W?** ¿Permite afirmar que el reencendido dejó de producirse en todas las maniobras posteriores?

<details>
<summary>Separar la actuación anterior de la revisión del día 29</summary>

El día 29 la función temporizada ya estaba desactivada. Ese día se modificaron los límites de protección de la toma. A las 18:14:36 UTC, Zigbee2MQTT informó de salida apagada, 0 W, 0 A y función temporizada desactivada.

**Conclusión defendible.** La comprobación acredita el estado comunicado en ese instante y la configuración leída. Para investigar una repetición del síntoma interesaría una secuencia fechada de la orden, el estado comunicado y la respuesta física a lo largo del intervalo en que antes se producía el reencendido.

El error al reconstruir la historia sería atribuir la desaparición del síntoma al ajuste de los límites eléctricos. La actuación sobre la función temporizada era anterior.

</details>

## 3. Sale agua, pero parece poca

El [19 de octubre](../operaciones/2026/10.md#dia-19) se recogieron 500 mL en 15 segundos en el pico de pato. El filtro estaba bastante obstruido. Tras lavarlo y reinstalar la bomba se recogieron 850 mL en 10 segundos.

**¿Qué aumentó y cuánto?** Una persona compara los mililitros recogidos y calcula un aumento del 70 %. Otra obtiene un 155 %. ¿Qué midió cada una?

<details>
<summary>Comparar los dos cálculos con sus denominadores</summary>

| Magnitud | Antes | Después | Variación relativa |
| --- | ---: | ---: | ---: |
| Volumen recogido | 500 mL | 850 mL | (850 − 500) ÷ 500 = 70 % |
| Caudal calculado | 0,500 ÷ 15 × 3.600 = 120 L/h | 0,850 ÷ 10 × 3.600 = 306 L/h | (306 − 120) ÷ 120 = 155 % |

El segundo recipiente recibió más agua en menos tiempo. Para comparar la entrega de la bomba interesa el caudal.

**Conclusión defendible.** La Sicce Micra entregó 186 L/h más en la segunda recogida. La obstrucción observada apoya que el filtro restringía el paso. La reinstalación también pudo influir. Para saber si recuperó todo su rendimiento haría falta una referencia previa de la misma bomba en buen estado y en condiciones comparables.

El [31 de octubre](../operaciones/2026/10.md#dia-31) se instaló la Jebao DC-650. Una medida posterior de la Jebao iniciaría otra serie. [Cómo estudiar la duración de una recuperación](intervalos-mantenimiento.md#qué-permite-afirmar-el-historial-de-veril).

</details>

## Prueba de transferencia

Un parte hipotético dice «tras el aviso, el enchufe comunicó 9 W y el retorno quedó resuelto». Escribe una frase que se pueda sostener y otra que indique qué falta averiguar.

<details>
<summary>Reescribir la conclusión según el síntoma</summary>

«Tras el aviso, la toma comunicó 9 W». La siguiente pregunta depende del aviso original.

- Si se observó aire, ¿quedó la bomba sumergida y cesaron las microburbujas durante la observación?
- Si se contradijeron pantalla y salida, ¿coincidieron después el estado comunicado y el comportamiento físico durante el intervalo relevante?
- Si bajó el caudal, ¿qué volumen se recogió en cuánto tiempo y con qué ajuste?

Una misma lectura eléctrica deja abiertas las tres preguntas. Utiliza la [ficha de incidencias](incidencias.md#cómo-dejar-una-incidencia-comprensible) para separar el resultado observado de la próxima comprobación.

</details>
