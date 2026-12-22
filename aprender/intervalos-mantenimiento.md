# ¿Cuándo empieza a perder caudal una bomba?

[Aprender con Veril · Nivel 3](README.md#supervisión-diagnóstico-y-decisiones) · [Mantenimiento preventivo](../planes-y-procedimientos/operacion-recurrente/05_mantenimiento-preventivo.md) · [Medir el caudal](retorno.md)

El [calendario de Veril](../planes-y-procedimientos/operacion-recurrente/README.md#calendario-de-consulta) distingue la inspección mensual de las bombas y su limpieza profunda trimestral. ¿Qué aprenderías si solo midieras el caudal el día de la limpieza?

## Tres ciclos simulados

Imagina tres periodos de uso de la misma bomba. Cada uno empieza tras una limpieza. El ajuste, la altura, el nivel de agua y el punto de recogida se mantienen. Las cifras son ficticias, en L/h. La raya indica que ese día no se midió.

| Ciclo | Día 0 | Día 30 | Día 45 | Día 60 | Día 90 antes de limpiar | Después de limpiar |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| A | 300 | 294 | — | 255 | 240 | 300 |
| B | 300 | 291 | — | 258 | 243 | 300 |
| C | 300 | 294 | 264 | 252 | 237 | 297 |

Para el ejercicio marca las lecturas que hayan caído **al menos un 10 %** respecto al día 0. Es una regla para practicar el cálculo. Veril no ha adoptado ese porcentaje como umbral de intervención.

**¿Qué día se detectó la caída en cada ciclo? ¿Podemos saber cuándo empezó?**

<details>
<summary>Acotar el intervalo</summary>

El 10 % de 300 L/h son 30 L/h. Quedan marcadas las lecturas de **270 L/h o menos**.

| Ciclo | Última lectura por encima de 270 | Primera lectura de 270 o menos | Caída observada en esa primera lectura |
| --- | --- | --- | ---: |
| A | Día 30 | Día 60 | (300 − 255) ÷ 300 = 15 % |
| B | Día 30 | Día 60 | (300 − 258) ÷ 300 = 14 % |
| C | Día 30 | Día 45 | (300 − 264) ÷ 300 = 12 % |

En los tres ciclos ya se aprecia una diferencia pequeña el día 30. La primera detección de una caída de al menos el 10 % llega después. Entre las dos lecturas de cada fila se cruzó la referencia del ejercicio. Si hubo fluctuaciones, pudo haber cruces anteriores que las visitas no captaron.

En C se detectó antes porque había una visita adicional. A y B también podrían haber estado por debajo de 270 L/h el día 45. Promediar 60, 60 y 45 daría 55 días, una media de las fechas de detección que depende del calendario de observación.

</details>

## ¿Qué cambiarías en la siguiente revisión?

Una persona propone observar el día 45 y otra propone limpiar siempre ese día. ¿Qué pregunta responde cada propuesta?

<details>
<summary>Comparar el coste y la información de cada alternativa</summary>

Observar el día 45 permitiría saber si el patrón de C se repite y cuánto varían las [recogidas cronometradas](rendimiento-del-retorno.md). Limpiar ese día cambiaría el curso del periodo. Para valorar esa segunda propuesta interesa saber si la pérdida afecta a la función, si el mantenimiento la recupera y cuánto dura la recuperación.

En C se recuperaron 297 − 237 = **60 L/h** de los 300 − 237 = **63 L/h** perdidos, aproximadamente el **95 % de la pérdida**. Los 297 L/h finales representan el **99 % del caudal inicial**. Para interpretar los 3 L/h restantes habría que comparar la dispersión de varias recogidas.

Si cambia la bomba o el montaje, identifica la nueva referencia antes de unir los datos. Si la función se interrumpe, pasa a [supervisión e incidencias](../planes-y-procedimientos/operacion-recurrente/04_supervision-e-incidencias.md) sin esperar a una revisión del calendario.

</details>

## Qué permite afirmar el historial de Veril

El [19 de octubre de 2026](historial-retorno.md) se midieron 120 y 306 L/h con la Sicce Micra antes y después de lavar el filtro y reinstalar la bomba. El 31 de octubre se instaló la Jebao DC-650. Los doce días entre ambas fechas sitúan la sustitución. Para conocer la duración de aquella mejoría harían falta observaciones de la Micra durante ese intervalo.

[Preparar una comparación](mantenimiento.md#plantilla-para-una-comparación) · [Revisar una decisión](decisiones.md)
