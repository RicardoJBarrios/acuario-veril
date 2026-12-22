# ¿Qué hace que Veril sea un acuario de base Berlín?

[Aprender con Veril · Nivel 3](README.md#supervisión-diagnóstico-y-decisiones) · [Historia del método](../conocimiento/07_historia/01_metodo-berlin.md) · [Configuración de Veril](../sistema/01_dimensiones/07_procesamiento.md)

La [roca con esponjas](../sistema/03_biologia/04_unidades-incorporadas/liv-0008-esponjas.md) llegó el 19 de noviembre de 2026. El ciclado se había cerrado el día anterior. Si la roca viva era tan importante en el Berlín histórico, ¿cómo se explica esta secuencia?

## Qué había el 18 de noviembre

Reconstruye el montaje que existía al cierre. Para cada fila, decide si ese elemento pudo contribuir a los resultados registrados hasta el día 18.

| Fecha de 2026 | Cambio documentado | Qué función interesa estudiar |
| --- | --- | --- |
| 11 de octubre | [40 esferas Mantis en bolsas en C1](../sistema/01_dimensiones/07_procesamiento.md#medios-biológicos-documentados) | Superficie adicional en el recorrido del agua. |
| 12 de octubre | [Incorporación de la arena e inicio del ensayo](../planes-y-procedimientos/ciclado/decisiones/02_referencia-elite-reef-e-inoculacion-previa.md#evolución-posterior) | Superficies disponibles junto a la estructura rocosa inicial. |
| 19 de octubre | [Encendido del espumador](../sistema/01_dimensiones/07_procesamiento.md#estado-de-la-decisión) | Intercambio gaseoso que se quería favorecer. |
| 31 de octubre | [La Jebao sustituye a la Sicce Micra](historial-retorno.md) | Transporte de agua entre el compartimento técnico y el display. |
| 18 de noviembre | [Cierre del ciclado](ciclado.md#reconstruye-la-segunda-carga) | Resultado del conjunto en las condiciones del ensayo. |
| 19 de noviembre | [Incorporación de roca viva](maduracion.md#cuatro-maneras-de-entrar-en-el-registro) | Nueva superficie y entrada de organismos asociados. |
| 30 de noviembre | [190 mL de Life Bio Fil en la tercera cámara](medios-biologicos.md#reconstruye-las-cantidades) | Refuerzo biológico durante la maduración. |

<details>
<summary>¿Qué permite descartar el orden de las fechas?</summary>

La roca del 19 y el medio del 30 llegaron después del cierre. Ninguno puede explicar las lecturas del 18. Ya había roca, arena y esferas en el sistema. Las mediciones del agua describen la respuesta conjunta y dejan abierta la contribución de cada superficie.

La bomba también cambió durante el ensayo. Una comparación entre el inicio y el final abarca dos configuraciones de retorno. Para investigar el transporte durante la segunda carga interesa la Jebao. Las recogidas cronometradas de la Micra pertenecen a la etapa anterior.

El vínculo con el [Berlín histórico](../conocimiento/07_historia/01_metodo-berlin.md#del-montaje-histórico-a-veril) está en cómo se reparten las funciones entre superficies colonizadas, circulación, espumador y retirada de materia. La fecha de llegada de una roca concreta ayuda a explicar cómo evolucionó esa combinación.

</details>

## La misma decisión vista desde dos cámaras

En la tercera cámara se documentó un calcetín con Life Bio Fil. La configuración de Veril prescinde de filtración mecánica permanente. ¿Hay una contradicción?

<details>
<summary>Seguir el contenido del calcetín</summary>

El calcetín sostiene el medio biológico. Otra cosa sería interponer lana en el recorrido del agua para capturar partículas y retirarla periódicamente. Ambos materiales podrían retener sólidos. Para comparar su función interesa saber qué contienen, qué parte del agua los atraviesa y qué se retira al mantenerlos.

En C1 también hubo bolsas con esferas. La [disposición provisional de octubre](../sistema/01_dimensiones/07_procesamiento.md#medios-biológicos-documentados) y los [soportes instalados](piezas-3d.md) corresponden a formas distintas de alojar el medio. Una fotografía de las bolsas solo permite estudiar aquella disposición.

</details>

## ¿Una urna más clara ha exportado más materia?

**Simulación de dos diseños.** Para comparar el destino de los sólidos, imagina 100 partículas idénticas que permanecen reconocibles durante una hora. En A se retira material de una cámara accesible. En B se añade una etapa mecánica. Las cifras son ficticias y ambos diseños se comparan al final del mismo intervalo.

| Destino al cabo de una hora | A · Retirada desde la cámara | B · Etapa mecánica |
| --- | ---: | ---: |
| En suspensión | 30 | 10 |
| Depositadas en el fondo | 45 | 20 |
| Retenidas en el filtro dentro del circuito | 0 | 55 |
| Retiradas del sistema | 25 | 15 |

**¿Qué opción deja menos partículas en suspensión? ¿Cuál ha retirado más? ¿Qué cambiaría si se extrajera el filtro de B con todo su contenido?**

<details>
<summary>Hacer el balance de las cien partículas</summary>

En B quedan 10 partículas en suspensión frente a 30 en A. Sin embargo, al terminar la hora, A ha retirado 25 y B ha retirado 15. Dentro de los sistemas quedan 75 y 85, respectivamente.

Si se extrajeran las 55 partículas del filtro de B sin devolver ninguna al agua, el total retirado ascendería a 15 + 55 = **70**. Quedarían 30 dentro. Ha cambiado el resultado porque ahora se incluye una tarea de mantenimiento. Para comparar los dos diseños durante una semana habría que conocer las retiradas efectivas y el tiempo dedicado a cada uno.

En un acuario real las partículas pueden fragmentarse o transformarse. Este ejemplo permite contar destinos porque fija tamaño y duración. Un recuento en un vídeo de Veril no se convierte directamente en gramos de materia exportada.

</details>

## Qué evidencia justificaría revisar el diseño

La [configuración adoptada](../sistema/01_dimensiones/07_procesamiento.md#arquitectura-adoptada) permite estudiar primero dónde termina el material. Las opciones de esta tabla son hipótesis para el ejercicio.

| Si observas… | Pregunta que separa explicaciones | Qué comparar |
| --- | --- | --- |
| Depósito persistente detrás de una roca | ¿Llega más material o permanece allí más tiempo? | [Entradas y permanencia en dos zonas](comparar-zonas.md) con los mismos ajustes. |
| Menos partículas visibles tras colocar lana | ¿Cuánto se retira y qué ocurre con el paso del agua? | Material extraído, intervalo de uso y [caudal del retorno](rendimiento-del-retorno.md). |
| Más líquido en la copa | ¿Cambió el tiempo de recogida o la cantidad de agua que acompaña a la espuma? | [Nivel, ajuste y recogida](filtracion.md#tres-datos-del-espumador) durante periodos equivalentes. |
| Nitrato estable antes de cada cambio | ¿Qué variación queda oculta entre esas muestras? | [Retirada neta y evolución entre cambios](entre-cambios.md). |

[Comparar otras formas de procesamiento](../conocimiento/01_dimensiones/07_procesamiento.md#ventajas-y-compromisos-frente-a-otras-arquitecturas) · [Revisar una decisión de Veril](decisiones.md)
