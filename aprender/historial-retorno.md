# ¿Qué cambió en el retorno entre el 19 y el 31 de octubre?

[Aprender con Veril · Nivel 3](README.md#investigar-una-discrepancia) · [Hidráulica de Veril](../sistema/01_dimensiones/03_hidraulica.md#identificación-y-caudal-del-retorno) · [Sustitución de la bomba](../planes-y-procedimientos/01_sustitucion-bomba-retorno-jebao-dc-650.md)

Imagina que buscas la causa de un caudal bajo y encuentras tres cifras en el historial del retorno, 120 L/h, 306 L/h y 9,74 W. Antes de ordenarlas por fecha, identifica qué aparato produjo cada dato y cómo se obtuvo.

## Dos cambios que conviene separar

| Fecha de 2026 | Qué ocurrió | Qué se pudo comprobar |
| --- | --- | --- |
| 19 de octubre, antes de limpiar | El propietario identificó la bomba como Sicce Micra y encontró el filtro bastante obstruido. | En el pico de pato se recogieron 500 mL en 15 s, equivalentes a 120 L/h. |
| 19 de octubre, después de lavar el filtro y reinstalar la bomba | Seguía instalada la misma Micra. | Se recogieron 850 mL en 10 s, equivalentes a 306 L/h. |
| 31 de octubre | El propietario instaló la Jebao DC-650 y confirmó su funcionamiento. La Sicce se retiró, limpió y guardó. | La [toma del retorno](../sistema/01_dimensiones/03_hidraulica.md#alimentación-y-protección-eléctrica-del-retorno) comunicó encendido y 9,74 W ese día. |

**¿Qué explica la mejoría del día 19?** La obstrucción observada y el aumento tras el lavado apoyan que el filtro restringía el paso. La reinstalación también formó parte de la intervención. Las dos recogidas dejan abierta la contribución de cada cambio y cuánto duró la mejoría. La Jebao llegó al circuito doce días después.

## La misma toma puede medir otra bomba

En el historial de la bomba anterior aparecen una mediana de 6,50 W y un máximo observado de 7,27 W. Un lector ve 9,74 W en la misma toma y propone etiquetar ese dato como avería porque supera todo el historial previo. ¿Qué rompe la comparación?

<details>
<summary>Localizar el cambio de equipo</summary>

El identificador de la toma continúa, pero cambia el aparato conectado. Además, una lectura puntual de la Jebao y la mediana de la Sicce resumen periodos diferentes. El máximo anterior describe las muestras de la Micra. Para caracterizar la Jebao interesa una serie propia con el ajuste identificado.

Si la pregunta es hidráulica, hace falta además [una recogida cronometrada](retorno.md). Una serie de potencia puede ayudar a localizar un momento de cambio para investigarlo. Convertir vatios a litros por hora requeriría conocer la relación entre ambas magnitudes en ese montaje.

</details>

## Práctica hipotética de seguimiento

Supón que una semana después de una limpieza se repiten dos recogidas con la misma bomba y el mismo ajuste. En ambas se recoge 1 L, primero en 12 s y después en 18 s. ¿Qué conclusión escribirías si la segunda toma se hizo con el recipiente más alto?

<details>
<summary>Distinguir una caída medida de su causa</summary>

Las recogidas equivalen a 300 y 200 L/h. La segunda dio un tercio menos. Si se elevó la descarga para alcanzar el recipiente, también cambió la altura contra la que trabajaba la bomba. Si solo se movió el recipiente bajo un chorro libre, la altura de descarga pudo seguir igual. Averigua cuál fue el montaje antes de atribuir el descenso a una nueva obstrucción.

Una comparación útil conserva el punto y la altura de salida, el nivel de las cámaras y varias recogidas por condición. Si el descenso persiste, busca qué parte del recorrido cambió desde la referencia.

</details>

[Comparar niveles entre cámaras](niveles.md) · [Revisar el mantenimiento](mantenimiento.md) · [Qué significa cerrar una incidencia](incidencias.md)
