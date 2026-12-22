# ¿Cuándo podemos dar por resuelta una incidencia?

[Aprender con Veril · Nivel 3](README.md#supervisión-diagnóstico-y-decisiones) · [Supervisión y automatización](../conocimiento/08_practicas/03_supervision-y-automatizacion.md)

En una incidencia hay al menos tres momentos que merece la pena separar. Primero llega una señal. Después se averigua qué está pasando. Por último se comprueba qué función se ha recuperado. La [revisión de episodios de Veril](../planes-y-procedimientos/operacion-recurrente/04_supervision-e-incidencias.md#qué-enseñan-los-episodios-de-veril) permite comprobar qué se averiguó en cada caso. Las dos escenas siguientes son simulaciones de lectura de registros.

## Un aviso de agua seguido de silencio

El [SONOFF SNZB-05P](../conocimiento/04_hardware/sonoff-snzb-05p/home-assistant-zigbee2mqtt.md#límites) ofrece una señal binaria llamada `water_leak`. Puede indicar detección de agua en el punto sensible o en el cable compatible. Los ejemplos de automatización de su ficha describen posibilidades del dispositivo.

| Hora simulada | Registro |
| --- | --- |
| 09:00 | Se recibe una detección de agua |
| 09:02 | La entidad pasa a `unavailable` |
| 09:12 | No aparece otro aviso |
| 09:20 | Vuelve la comunicación y llega una lectura nueva sin detección |

**Decide qué escribirías a las 09:12.** ¿Había dejado de detectarse agua? ¿Había desaparecido la causa?

<details>
<summary>Interpretar el silencio y la recuperación</summary>

A las 09:12 conocemos una detección previa y una interrupción de la observación. En ese intervalo falta información. A las 09:20 se recupera la comunicación y existe una nueva lectura sin detección en la zona sensible.

La señal no cuantifica un volumen ni identifica su origen. Para cerrar la incidencia física hace falta documentar qué se encontró y qué comprobación respalda su resolución. Una notificación recibida también es un hecho distinto de un mensaje generado.

</details>

## Vuelve la conexión de una bomba

En otra simulación, tras una interrupción de suministro, Home Assistant vuelve a mostrar la toma del retorno disponible. Ordena estas evidencias según la pregunta que permiten contestar.

| Evidencia | Pregunta |
| --- | --- |
| Nuevo mensaje del dispositivo | ¿Se ha recuperado la comunicación? |
| Estado de la salida y potencia reciente | ¿Qué estado eléctrico comunica la toma? |
| Observación de agua en la salida | ¿Se ha reanudado el flujo visible? |
| Niveles observados en las cámaras y evolución posterior | ¿Se ha recuperado el régimen hidráulico que se estaba evaluando? |

**¿Dónde situarías la configuración de recuperación eléctrica del enchufe?**

<details>
<summary>Separar configuración y respuesta</summary>

El [selector de recuperación de la toma](../conocimiento/04_hardware/sonoff-s60zbtpf/home-assistant-zigbee2mqtt.md#entidades-y-controles-disponibles) describe el comportamiento solicitado tras recuperar la alimentación. La confirmación de cada resultado requiere evidencia posterior al episodio. Si se desconoce el comportamiento de la bomba durante el intervalo, conserva ese intervalo abierto.

</details>

## ¿Cuánto duró el respaldo eléctrico?

La [revisión trimestral](../planes-y-procedimientos/operacion-recurrente/05_mantenimiento-preventivo.md#al-revisar-instrumentos-y-equipos) contempla los sistemas de alimentación ininterrumpida (SAI). Para comparar dos informes identifica qué equipos dependían del respaldo y qué evento puso fin a cada observación.

**Ejercicio simulado.** Son registros ficticios para practicar la lectura de informes. Los equipos y duraciones de la tabla no describen la instalación de Veril.

| Episodio | Equipos respaldados | Carga indicada | Tiempo observado | Motivo del final |
| --- | --- | ---: | ---: | --- |
| A | Bomba y comunicaciones | 30 W | 40 min | Volvió la red y el respaldo seguía disponible |
| B | Bomba, comunicaciones y otro equipo | 60 W | 25 min | El informe registró el fin del respaldo |
| C | Bomba y comunicaciones | 30 W | 20 min | Se interrumpió el registro remoto |

¿Demuestran los tres informes que la autonomía pasó de 40 a 25 y después a 20 minutos?

<details>
<summary>Identificar el límite de cada observación</summary>

En A se sostuvieron **al menos 40 minutos**. En B se observó el final a los 25 minutos con el doble de carga indicada. En C terminó la observación remota a los 20 minutos. Para saber qué ocurrió con la bomba después, busca una evidencia independiente de ese canal.

Comparar la evolución de la batería exigiría condiciones iniciales, cargas y criterios de final equivalentes. Para estudiar la continuidad del retorno interesa además saber si hubo flujo durante el intervalo y cómo se recuperaron los niveles. Un informe eléctrico y una observación hidráulica responden a preguntas distintas.

</details>

## ¿Dónde se detectó el agua y dónde empezó?

**Caso simulado de lectura de un informe.** Un detector registró agua bajo una manguera. En una imagen tomada desde fuera se aprecia humedad en el exterior de una conexión eléctrica cercana. La toma seguía comunicando potencia. Otra imagen muestra una marca húmeda más arriba, junto a una unión del tubo.

**¿Qué hechos puedes situar en un croquis y qué conclusión quedaría abierta?**

<details>
<summary>Separar punto de detección, conexión y recorrido</summary>

Marca por separado el detector, la conexión eléctrica y la unión de la manguera. Distingue en el informe la señal digital, el estado exterior visible y las horas de las fotografías. La potencia comunicada solo describe una lectura eléctrica. No acredita el estado de la conexión ni su seguridad.

Para reconstruir el recorrido, revisa qué tramo se veía seco o húmedo en cada imagen y en qué orden aparecieron las marcas. Una trayectoria continua desde la unión hasta el detector apoyaría un origen en ese tramo. Una foto aislada también admite agua procedente de otro punto o de un derrame anterior. Identifica los tramos ocultos como tales. Esta práctica se limita a interpretar evidencias ya recogidas.

</details>

## Contrasta las simulaciones con el historial

En los [tres episodios del retorno](incidencias-del-retorno.md) cambia la prueba que permite evaluar la recuperación. Elige uno y completa la ficha antes de abrir la solución. Después prueba con la [regla térmica del 23 de septiembre](automatizacion.md#por-qué-se-envió-la-orden). ¿Qué conclusión cambiaría si solo conocieras la temperatura posterior y hubieras perdido la traza del disparador?

## Cómo dejar una incidencia comprensible

| Momento y fuente | Señal observada | Función afectada o en duda | Actuación realizada | Comprobación posterior | Pregunta que sigue abierta |
| --- | --- | --- | --- | --- | --- |
| | | | | | |

**Ejemplo de lectura del historial.** En el [episodio de la Sicce](historial-retorno.md), la comprobación inmediata fue una recogida de 850 mL en 10 segundos después de lavar el filtro y reinstalar la bomba. Para estudiar una posible recaída habría que comparar otra recogida de esa misma bomba bajo condiciones equivalentes. La sustitución posterior cambia la referencia para el seguimiento.

Una anotación puede cerrar una parte del episodio y mantener otra abierta. «Volvió la comunicación a las 09:20» delimita con precisión qué se recuperó.

[Comprobar los niveles de la urna](../conocimiento/04_hardware/urna/tecnica.md#niveles-de-agua) · [Seguir el agua entre cámaras](urna.md)
