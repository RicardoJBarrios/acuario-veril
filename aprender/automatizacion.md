# ¿Qué pasó entre la lectura de la sonda y el aire acondicionado?

[Aprender con Veril · Nivel 3](README.md#supervisión-diagnóstico-y-decisiones) · [Control térmico](../sistema/04_control-termico.md) · [Cómo comparar dos termómetros](temperatura.md)

El 27 de septiembre de 2026 Home Assistant mostró el controlador en estado `protection`. Para saber qué ocurrió en el despacho hay que seguir la información en dos direcciones. La sonda envía una lectura hacia el controlador y el controlador puede enviar una orden al climatizador.

## ¿Por qué se envió la orden?

Antes de estudiar el piloto del día 27, compara tres episodios de septiembre. Las reglas cambiaron entre fechas. ¿En cuál se usó una señal equivocada, en cuál se descartó una lectura antigua y en cuál se corrigió solo la representación del equipo en pantalla?

| Fecha | Registro |
| --- | --- |
| [22 de septiembre](../operaciones/2026/09.md#dia-22) | La muestra de agua marcaba 27,8 °C y el umbral era 26,5 °C. La lectura superaba los 90 minutos de antigüedad admitidos. Al guardar el cambio no salió una orden. |
| [23 de septiembre](../operaciones/2026/09.md#dia-23) | A las 14:44:32 WEST una regla intermedia inició una sesión tras un cambio en el sensor del despacho off-sns-06. Se enviaron órdenes de frío a 24 °C y ventilador alto. La sonda de agua marcó 26,4 °C a las 14:48:47. |
| [24 de septiembre](../operaciones/2026/09.md#dia-24) | Tras reiniciar Home Assistant, el estado declarado figuraba como encendido. El propietario había confirmado el Rowenta apagado. Se corrigió el estado declarado sin enviar una orden infrarroja. |

<details>
<summary>Identificar el error y comprobar qué se corrigió</summary>

El **22** el requisito de antigüedad impedía usar la muestra. Estar por encima de un umbral solo cubría una de las condiciones de arranque.

El **23** la regla intermedia utilizó por error una señal del ambiente. La lectura del agua se registró **4 min 15 s después** del inicio de la sesión. Aunque su valor encaje con el umbral de la regla corregida, la traza identifica el sensor que disparó aquella ejecución. Más tarde se validó la regla basada en el agua. Las cinco trazas revisadas de esa tarde y noche no enviaron nuevas órdenes infrarrojas, así que por sí solas dejan abierta la respuesta ante otro arranque.

El **24** se ajustó el estado guardado a la observación física. Para reconstruir el siguiente episodio, busca qué versión de la regla estaba activa, la hora y el origen de la señal, la orden emitida y la confirmación física. La [prueba del día 27](#reconstruye-el-episodio) permite practicar esa secuencia con el piloto posterior.

</details>

## ¿Qué reloj estás mirando?

El [24 de septiembre](../operaciones/2026/09.md#dia-24), Zigbee2MQTT recibió dos mensajes de la sonda, a las 07:24:42 y 07:34:45 UTC. Ambos indicaban 26,7 °C. Al llegar el segundo, ¿cuánto tiempo había pasado desde la última comunicación y desde la actualización numérica que mostraba Home Assistant?

<details>
<summary>Comparar los dos tiempos</summary>

El segundo mensaje acababa de llegar. La actualización numérica visible tenía **10 min 03 s** de antigüedad. Para investigar una posible desconexión consulta la hora del último mensaje. Para estudiar una tendencia compara las temperaturas y las horas de las muestras disponibles.

Ponlo a prueba en el [episodio del día 27](../operaciones/2026/09.md#dia-27). La observación física del Rowenta responde a una tercera pregunta, si el aparato llegó a cambiar de estado.

</details>

## Reconstruye el episodio

La [ficha de validación del piloto](../sistema/04_control-termico.md#estado-de-validación) conserva esta secuencia. Las horas son locales de Canarias, WEST en esa fecha.

| Momento | Evidencia | Pregunta que responde |
| --- | --- | --- |
| 17:11 | Home Assistant mostró 28,8 °C, comunicación de 0 min de antigüedad y estado `protection` | ¿Qué información tenía el controlador? |
| 17:28 | Seguían visibles 28,8 °C, estado `protection` y alarma `warning`. La última actualización numérica del agua era de las 17:11 | ¿Qué mostraba la interfaz 17 minutos después? |
| Después | El propietario confirmó el Rowenta en frío, a 24 °C y con ventilador alto | ¿Qué modo y qué consigna observó en el aparato? |

**Pregunta.** ¿Se puede afirmar que el agua se mantuvo exactamente a 28,8 °C durante esos 17 minutos? ¿Qué significa el 24 de la última fila?

<details>
<summary>Distinguir muestra, estado y consigna</summary>

Hay dos consultas de la pantalla y una sola actualización numérica identificada para ese intervalo. La lectura retenida no permite reconstruir la evolución intermedia. Los 24 °C son la consigna del aire acondicionado del despacho. La temperatura del agua se obtiene de otra fuente, la sonda de la cámara del espumador.

El Rowenta recibe órdenes por infrarrojos en un solo sentido. La observación del propietario aporta la comprobación física que el envío de la orden no ofrece por sí mismo.

</details>

## Localiza dónde termina la evidencia

```mermaid
flowchart LR
  A[Agua] --> B[Sonda]
  B --> C[Zigbee y Zigbee2MQTT]
  C --> D[Home Assistant]
  D --> E[Orden por infrarrojos]
  E -.-> F[Estado del Rowenta]
  F -.-> G[Respuesta térmica del agua]
```

Las flechas discontinuas señalan dos preguntas distintas. ¿Respondió el aparato? ¿Qué ocurrió después en el agua? Para la primera sirve una comprobación del modo físico. Para la segunda interesa una serie de muestras nuevas, el tiempo transcurrido y qué más cambió en el entorno.

**Prueba de transferencia.** El 31 de octubre, la toma del retorno figuró en `ON` y comunicó 9,74 W. ¿En qué punto de una cadena equivalente situarías esa evidencia?

<details>
<summary>Pasar del climatizador a una bomba</summary>

Es una [lectura eléctrica de la toma](../sistema/01_dimensiones/03_hidraulica.md#alimentación-y-protección-eléctrica-del-retorno). Para conocer el caudal en litros por hora falta medir agua y tiempo en la salida. Los [306 L/h de la prueba anterior](retorno.md) se obtuvieron con otra bomba.

</details>

[Interpretar las reglas del piloto](control-termico.md) · [Revisar una incidencia](incidencias.md)
