# Control térmico de Veril

La [temperatura del agua](temperatura.md) se mide mediante la sonda [SONOFF `off-sns-05`](sonoff-snzb-02ld/sonoff-snzb-02ld-unidad.md), sumergida en [S02 · Skimmer](../../../sistema/urna-vistas/sump.md#s02--skimmer). El [ICA Temperamatic Pro de 100 W](../preparacion-y-cambios/ica-temperamatic-pro-100w/ica-temperamatic-pro-100w-unidad.md) regula el calentamiento local mediante su termostato. El Rowenta enfría el aire del despacho. Las consignas **24 o 25 °C** del aparato corresponden al aire acondicionado.

## Alcance y estado

La ficha reúne el criterio térmico de Veril, la lógica del piloto y la evidencia disponible de su puesta en servicio.

## Valores y condiciones

### Régimen del agua

El intervalo operativo normal es **24,5–26,5 °C** y la zona preferida **25–26 °C**. Son criterios de Veril para interpretar lecturas, preparar agua y valorar la compatibilidad de sus habitantes.

| Agua | Interpretación operativa |
| --- | --- |
| <22,0 °C | Verificación prioritaria de la lectura, la duración de la bajada y la fauna. |
| 22,0–23,0 °C | Fuera de objetivo. Contrastar la telemetría y la temperatura con termómetro independiente. |
| 23,0–24,0 °C | Excursión fría. Investigar duración y tendencia si persiste. |
| 24,0–24,5 °C | Banda fresca. Observar estabilidad y tendencia. |
| 24,5–25,0 °C | Dentro del objetivo, tramo bajo. |
| 25,0–26,0 °C | Zona preferida. |
| 26,0–26,5 °C | Dentro del objetivo, tramo alto. |
| 26,5–27,0 °C | Cálida. Importan la duración y la tendencia. |
| 27,0–27,5 °C | Cálida estival, aceptable temporalmente. |
| 27,5–28,0 °C | Transición al régimen de protección. |
| 28,0–28,5 °C | Protección. Confirmar que la temperatura deja de subir. |
| 28,5–29,0 °C | Alerta. Comprobar lectura y refrigeración. |
| 29,0–30,0 °C | Crítica. Priorizar la recuperación. |
| ≥30,0 °C | Emergencia. |

La temperatura del agua, la duración de la exposición y la tendencia se evalúan conjuntamente. En particular, el umbral frío de gestión sirve para investigar excursiones, mientras que los mínimos de mantenimiento de cada especie se consultan en su ficha.

### Refrigeración del despacho

La lógica del piloto de Home Assistant toma como referencia el agua. Usa las sondas ambientales `off-sns-01`, `off-sns-06` y `off-sns-08` y la previsión exterior para anticipar la carga de calor.

| Condición documentada | Orden al Rowenta |
| --- | --- |
| Agua ≥26,5 °C durante 10 min y dos de tres sensores ambientales frescos ≥29,0 °C, o previsión exterior ≥30,0 °C en las próximas 6 h junto con dicha condición de agua | Preventivo, frío a 25 °C, ventilador alto. |
| Agua ≥26,5 °C con tendencia anticipativa válida durante 5 min, o agua ≥26,8 °C durante 5 min | Refrigeración, frío a 25 °C, ventilador alto. |
| Agua ≥28,0 °C | Protección, frío a 24 °C, ventilador alto. |
| En Protección, agua <27,5 °C durante 15 min | Vuelta a refrigeración a 25 °C. |
| Agua ≤26,2 °C durante 15 min en una sesión del piloto | Apagado y vuelta a Normal. El modo confort deja el mando al usuario. |

La anticipación requiere derivadas de **30 y 60 min**, actualizadas en los últimos **20 min** y ambas de al menos **+0,05 °C/h**. Se proyectan dos horas con la menor pendiente y se exige alcanzar **27,0 °C** en esa proyección. Es una rama experimental. El respaldo por temperatura actúa con una lectura válida del agua aunque falten las pendientes. Una lectura de agua ausente o antigua inhibe nuevas órdenes de refrigeración y genera aviso. El piloto guarda el último apagado y exige un mínimo de **3 min** antes de volver a encender.

Las órdenes al Rowenta viajan por infrarrojos. El estado mostrado en Home Assistant representa la orden o su estimación. Una observación del aparato acredita su modo, consigna y ventilador efectivos. El 27/12/2026 Home Assistant mostraba el estado IR como no sincronizado.

#### Cómo conserva el estado el piloto

En la lógica documentada, una comunicación de `off-sns-05` es utilizable si tiene como máximo **20 min**. La rama de refrigeración tiene prioridad sobre la preventiva. Un auxiliar registra la persistencia de las condiciones candidatas. Una pérdida de señal inhibe nuevas órdenes de refrigeración y emite aviso. El comportamiento de una sesión que ya estaba en marcha se evalúa por separado. El piloto está configurado para iniciar habilitado. El mínimo de **3 min** entre apagado y arranque se basa en `input_datetime.veril_thermal_last_ac_power_off`; su recuperación tras reinicio queda pendiente de prueba física.

Los niveles **28,5 °C**, **29 °C** y **30 °C** corresponden a aviso, crítico y emergencia. El piloto descrito cubre esas alertas de calor. Para investigar temperaturas bajas se usan las bandas del agua y un contraste independiente. El ventilador alto es el interno del Rowenta.

La vista **Temperatura** muestra el motivo del corte, la potencia del ICA y el modo confort del Rowenta. El apagado automático por temperatura se aplica a una sesión iniciada por el piloto. Durante el confort manual, se suspende hasta devolverle el control. Si la toma del ICA no confirma un corte, Home Assistant avisa y sigue evaluando la refrigeración. La regulación del ICA y la del Rowenta son independientes.

### Calentador ICA

El calentador `ver-htg-01` está provisionalmente, hasta que llegue el calentador definitivo, en [S01 · Entrada](../../../sistema/urna-vistas/sump.md#s01--entrada), con la parte alta visible. Se apaga antes de los cambios de agua y permanece cubierto durante la retirada. La toma `off-act-06` alimenta su termostato. El dial quedó en **25 °C** el 30/11/2026. La protección piloto de Home Assistant actúa por la temperatura del agua de forma independiente de las órdenes al Rowenta.

| Estado | Acción de la protección |
| --- | --- |
| Agua válida ≥26,6 °C | Corta la toma del ICA. |
| Corte térmico previo y agua entre 25,6 y 26,6 °C | Conserva el corte hasta alcanzar el umbral de rearme. |
| Corte térmico previo y agua ≤25,6 °C | Rearma la toma. El termostato local decide si calienta. |
| Sonda inválida o reporte o comunicación Zigbee2MQTT con más de 20 min | Devuelve el control al termostato local si solo estaba cortado por temperatura. |
| Bloqueo independiente de seguridad o mantenimiento | Mantiene el corte hasta que se retire el bloqueo. En cambios de agua, se usa **Bloqueo del ICA → Mantenimiento** en la vista **Temperatura**. |

La automatización conserva el motivo del corte, lo reevalúa al iniciar Home Assistant, al recuperar sonda o toma, y cada minuto. El 27/12 la toma figuraba encendida con **0 W** en la lectura consultada. El corte y el rearme quedan pendientes de validación física. Una toma alimentada indica disponibilidad de corriente y el consumo registra lo ocurrido en el instante de la lectura.

La banda **25,6–26,6 °C** conserva el estado anterior del corte tras el reinicio, según la lógica documentada. Para la validez del ICA se comprueban por separado la edad de la actualización de temperatura en Home Assistant y la última comunicación Zigbee2MQTT. El retorno alimentado sirve de permiso operativo. El caudal se comprueba físicamente. Para elegir el calentador definitivo, el escenario considera el diferencial térmico del despacho, el volumen, la circulación, el contraste del termostato y la protección independiente ante sobrecalentamiento.

## Justificación

### Puesta en servicio y evidencia

El 27/09/2026 se instaló el piloto y se verificó la configuración de Home Assistant. A las **17:11 WEST** informó **28,8 °C** y estado de protección. A las **17:28 WEST** el valor mostrado aún era el de las 17:11 y la alarma figuraba en aviso. Se observó el Rowenta en frío, a **24 °C**, con ventilador alto.

En dos sesiones del 26 y 27/10 el agua pasó de **27,5 °C** a **27,4 °C** a los 30 min, **27,3 °C** a los 60 min y **27,0 °C** a las dos horas. El 28/10 cambió la lógica del piloto y se añadió la proyección por pendientes. Las dos sesiones describen la respuesta observada con la configuración anterior. Para valorar otro episodio se anotan momento, frescura de la sonda, estado físico del Rowenta, consignas, ambiente y cambios concurrentes.

### Leer el historial del controlador

- **22/09/2026.** La muestra de agua marcaba **27,8 °C**, por encima del umbral de **26,5 °C** de aquella regla. Tenía más de los **90 min** admitidos entonces. Al guardar el cambio no salió una orden.
- **23/09.** A las **14:44:32 WEST** una regla intermedia disparó la sesión por `off-sns-06`, sensor ambiental. Ordenó frío a **24 °C** con ventilador alto. El agua marcó **26,4 °C a las 14:48:47**, **4 min 15 s después**. Más tarde se validó la regla basada en el agua. Las cinco trazas revisadas esa tarde y noche no enviaron nuevas órdenes.
- **24/09.** Tras reiniciar Home Assistant, el estado guardado figuraba encendido y el Rowenta estaba apagado. Se corrigió el estado sin emitir una orden IR. Ese día hubo mensajes Zigbee a las **07:24:42 y 07:34:45 UTC**, ambos de **26,7 °C**. El segundo actualizaba la comunicación y el valor numérico visible seguía teniendo **10 min 03 s** de antigüedad.
- **26 y 27/10.** El descenso en ambos episodios fue **0,5 °C en dos horas**. La lógica anticipativa se añadió el día **28**. La variación media de **−0,25 °C/h** resume los extremos de aquellas sesiones y responde a una pregunta distinta de las ventanas del piloto.

**Ejemplos de lectura de la regla actual.** Agua a **26,4 °C** durante 15 min y previsión de **31 °C** en tres horas queda por debajo de la condición preventiva. Agua a **26,5 °C** durante 10 min con dos sondas recientes a **29,2 y 29,4 °C** activa la rama preventiva. Agua a **26,8 °C** durante 5 min activa la refrigeración por respaldo. Si el agua está a **26,6 °C** y las pendientes recientes son **+0,30 y +0,20 °C/h**, la proyección toma la menor: **26,6 + 2 × 0,20 = 27,0 °C**. Una pendiente con 25 min deja inactiva esa rama. A **27,6 °C** importa el estado previo: en Protección aún no cumple la salida y en refrigeración aún no cumple la entrada en Protección.

## Cuándo revisar

Al revisar un episodio, comprueba la antigüedad de la lectura del agua, el estado observado del Rowenta o el ICA y la versión de la regla que estaba activa. El corte y el rearme del ICA siguen pendientes de validación física.

## Fuentes

Configuración y trazas de Home Assistant reproducidas en los apartados de puesta en servicio e historial. Para los criterios del agua, consulta [Temperatura](temperatura.md) y [Referencias químicas](../../referencias-quimicas.md).
