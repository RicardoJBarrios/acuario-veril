# SONOFF SNZB-02LD · unidad de Veril

## Identificación y ficha de producto

[SONOFF SNZB-02LD](sonoff-snzb-02ld.md)

## Adquisición y recepción

Sonda en uso para telemetría de temperatura. Fecha de compra pendiente de localizar.

## Ubicación, uso y configuración

### Función en Veril

El **SONOFF SNZB-02LD** se utiliza en Veril para el seguimiento telemétrico de la temperatura del agua mediante Zigbee. El [control térmico de Veril](../control-termico.md) utiliza las comunicaciones de Zigbee2MQTT para evaluar la vigencia de la lectura de `off-sns-05`. La sonda debe quedar en el agua y el cuerpo electrónico fuera de la zona húmeda. La ubicación concreta de la unidad y su estado operativo se documentan en las operaciones y en la configuración de Veril.

La telemetría permite observar la evolución de la temperatura. Las tendencias y los avisos automáticos solo se utilizarán cuando la cadencia y la señal se hayan validado en el sistema; la automatización térmica de Veril continúa en revisión. La lectura tampoco sustituye la comprobación independiente del sensor.

## Observaciones y comprobaciones

No consta comprobación adicional para esta unidad.

## Historial y estado actual

La [integración de la sonda](sonoff-snzb-02ld-HA.md) documenta la telemetría. Para interpretar una lectura, comprueba cuándo llegó la última muestra.

## Evidencias y pendientes

Ficha de temperatura de Veril e integración Home Assistant.
