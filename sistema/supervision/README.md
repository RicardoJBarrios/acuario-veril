# Supervisión e incidencias de Veril

Home Assistant recibe las lecturas de los equipos Zigbee mediante Zigbee2MQTT y controla por infrarrojos el Rowenta. Para reconstruir una incidencia se conservan la hora de la consulta, la del último mensaje y la última lectura numérica. Una toma puede estar disponible y alimentada mientras la bomba tiene poco caudal. Una orden IR refleja el estado solicitado.

## Cadena de observación y actuación

```text
fenómeno físico → sensor → red o pasarela → integración → entidad → registro → aviso o acción
```

Distingue la pérdida de comunicación de una lectura fuera de rango y de un fallo físico. Una entidad disponible puede dar un valor incorrecto por su ubicación, método o calibración. Registra la unidad, ubicación, intervalo de actualización y cambios de ajuste, y contrasta con una observación física o referencia independiente cuando la decisión dependa de la lectura. Cada aviso debe identificar el destinatario, la señal que lo activa y la comprobación correspondiente.

En modos como alimentación, mantenimiento, ausencia o emergencia, define equipos afectados, duración, caducidad o confirmación de salida y cómo se recupera el estado normal. Antes de habilitar una acción automática, comprueba los efectos sobre circulación, oxigenación, temperatura, reposición y filtración. Evita conmutaciones repetidas por lecturas aisladas. En [validaciones](validaciones.md) se documentan las pruebas de reinicio y recuperación y qué control local queda disponible si falla la plataforma.

## Tomas asignadas

Correspondencia comunicada el **26/12/2026**. Las seis tomas son [SONOFF S60ZBTPF](sonoff-s60zbtpf.md).

| Toma | Equipo | Identificador físico |
| --- | --- | --- |
| [off-act-01](sonoff-s60zbtpf-off-act-01-unidad.md) | [AI Prime 16HD Reef](../iluminacion/ai-prime-16hd-reef-unidad.md) | `ver-lgt-01` |
| [off-act-02](sonoff-s60zbtpf-off-act-02-unidad.md) | [Bomba del ATO D-D](../circulacion/dd-h2ocean-compact-ato-gen-2/dd-h2ocean-compact-ato-gen-2-unidad.md) | `ver-pmp-03` |
| [off-act-03](sonoff-s60zbtpf-off-act-03-unidad.md) | [Mantis Tourbon 60](../circulacion/mantis-tourbon-60/mantis-tourbon-60-unidad.md) | `ver-pmp-02` |
| [off-act-04](sonoff-s60zbtpf-off-act-04-unidad.md) | [Jebao DC-650](../circulacion/jebao-dc-650/jebao-dc-650-unidad.md) | `ver-pmp-01` |
| [off-act-05](sonoff-s60zbtpf-off-act-05-unidad.md) | [Sicce Shark Skimmer 300](../procesamiento/sicce-shark-skimmer-300-unidad.md) | `ver-skm-01` |
| [off-act-06](sonoff-s60zbtpf-off-act-06-unidad.md) | [ICA Temperamatic Pro 100 W](../../quimica/condiciones-del-agua/preparacion-y-cambios/ica-temperamatic-pro-100w/ica-temperamatic-pro-100w-unidad.md) | `ver-htg-01` |

## Qué mirar ante una incidencia

### Alimentación de la Mantis Tourbon 60

La asignación comunicada identifica la bomba `ver-pmp-02` con la toma `off-act-03`. El recorrido es red eléctrica → SONOFF → adaptador → controlador → bomba. El controlador de la Tourbon gestiona el modo, la intensidad y la pausa de alimentación. La toma permite supervisar y cortar la alimentación del conjunto.

El diseño de supervisión contempla registrar estado, potencia, corriente, tensión, energía cuando esté disponible y disponibilidad Zigbee. Los modos variables modifican el consumo, por lo que un posible umbral requiere una referencia por modo y ajuste. La potencia de la toma informa sobre el consumo eléctrico y no mide el caudal de agua.

Como criterios de revisión se propusieron avisos por apagado inesperado, consumo anómalo sostenido, pérdida de disponibilidad o recuperación fallida. Antes de utilizar un umbral hace falta caracterizarlo. Una lectura de potencia baja no identifica por sí sola la causa de la anomalía. El diseño también contemplaba comprobar el comportamiento de la toma y del controlador al recuperar la alimentación, junto con el movimiento físico de la bomba. Estas pruebas y avisos son propuestas de la documentación de integración y su ejecución se registra en [validaciones](validaciones.md).

Al interpretar una incidencia, conserva por separado el ajuste del controlador, la señal de la toma, la última actualización y cualquier observación física o limpieza. La [ficha de la unidad](../circulacion/mantis-tourbon-60/mantis-tourbon-60-unidad.md) recoge su configuración y seguimiento. [Referencia Zigbee2MQTT del S60ZBTPF](https://www.zigbee2mqtt.io/devices/S60ZBTPF.html).

| Señal | Comprobación que permite interpretarla |
| --- | --- |
| Aviso de agua | El [SNZB-05P](sonoff-snzb-05p-unidad.md) entrega una señal binaria. Localiza físicamente el agua y distingue un mensaje nuevo de una interrupción de comunicación. Las reglas de aviso del documento original son propuestas. |
| Caudal bajo o retorno parado | Comprueba agua visible en la salida, nivel simultáneo de las cámaras y posibles restricciones en aspiración, tubo y boquilla. La potencia de la toma documenta consumo. [Retorno y nivel](../circulacion/retorno.md#retorno-y-caudal-medido). |
| Microburbujas persistentes | Observa si la aspiración permanece sumergida y compara S03 con el display y S02. El 06/09, tras añadir agua y reactivar, la bomba quedó sumergida sin microburbujas anómalas durante la observación. |
| Temperatura inesperada | Contrasta la última muestra de `off-sns-05` con una lectura manual comparable y revisa la respuesta física del ICA o el Rowenta. [Control térmico](../../quimica/condiciones-del-agua/temperatura/control-termico.md). |
| Corte de suministro o restablecimiento | Identifica qué equipos recuperan su función y en qué orden. Observa el margen de parada, el nivel de aspiración y la salida del retorno. Si se evalúa un SAI, registra la carga conectada, la duración y la función que se mantuvo. |

Cuando coinciden un aviso, una lectura remota y una intervención, anota sus horas por separado. Describe qué función se recuperó y cómo se observó. Las comprobaciones que sigan pendientes se registran en [Puesta en servicio y validaciones](validaciones.md).

## Tres episodios del retorno

- El **05/09/2026** la bomba quedó parcialmente descubierta tras arrancar y aparecieron muchas microburbujas. Se detuvo el retorno. El **06/09** se añadieron ≈7 L de agua de mar y se reactivó. Durante la observación quedó sumergida sin vórtice, aspiración de aire ni microburbujas anómalas. Los 7 L corresponden a aquel llenado.
- Antes del **29/09**, la salida llegó a reencenderse aunque Home Assistant mostraba apagado. Se identificó y desactivó la temporización. El día 29 a las **18:14:36 UTC** se leyó salida apagada, **0 W**, **0 A** y temporización desactivada. La lectura describe ese momento.
- El **19/10** se documentó una caída de caudal con filtro obstruido y una recuperación tras lavado y reinstalación. [Mediciones de la Micra y sustitución](../circulacion/retorno.md#interpretar-un-cambio-de-caudal).

## Avisos interrumpidos y respaldo eléctrico

Si un detector pasa a no disponible tras un aviso de agua, se conserva la detección anterior y se marca el intervalo sin observación. Cuando vuelve a comunicar, el primer mensaje seco describe el lugar sensible en ese momento. Para localizar el origen, separa punto de detección, marcas intermedias y posible punto de salida en el orden de las fotos. Si coincide con una lectura de potencia, consérvala como dato de la toma.

En tres ejemplos simulados de SAI, una carga de 30 W se mantiene 40 min hasta que vuelve la red, una de 60 W llega al fin del respaldo a los 25 min y una de 30 W pierde el registro remoto tras 20 min. Son, respectivamente, un mínimo registrado, un final medido con distinta carga y un intervalo visible. Para comparar ciclos se necesitan condiciones iniciales, carga y criterio de final equivalentes. La continuidad del retorno se acredita con evidencia hidráulica.

## Alimentación del espumador

La asignación del 26/12 identifica el Sicce Shark Skimmer 300 con la toma off-act-05. Las propuestas de integración contemplaban registrar estado, consumo, disponibilidad y recuperación tras un corte. Para valorar el espumado se comprueban nivel, aire y recogida de la copa. [Unidad](../procesamiento/sicce-shark-skimmer-300-unidad.md).

## Reconstruir un episodio

Ordena hora del aviso, último mensaje válido, consulta, observación física y actuación. Si falta continuidad, marca el intervalo. Clasifica cada indicio como señal eléctrica, lectura de sensor, condición física o acción. En una fuga, localiza primero el agua y después las marcas entre el sensor y el punto de salida. Si un equipo se detiene, describe qué función se observó tras reponer el suministro. Conserva la lectura original y el criterio de recuperación en la [ficha de intervención](../mantenimiento.md#ficha-para-copiar).

Para una película, un organismo inesperado o alteración de los habitantes, consulta [diagnóstico y bioseguridad](../../biologia/diagnostico-y-bioseguridad.md). Vincula cada cambio de configuración a la validación correspondiente, incluida la respuesta local y la comunicación posterior.
