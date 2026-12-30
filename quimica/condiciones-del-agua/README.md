# Condiciones del agua

[Química de Veril](../README.md) · [Preparación y cambios de agua](preparacion-y-cambios/README.md)

## Parámetros de esta área

| Parámetro | Método o instrumento | Qué comprobar | Mediciones de Veril | Qué registrar |
| --- | --- | --- | --- | --- |
| [Salinidad](salinidad/salinidad.md) | [Refractómetro D-D](salinidad/dd-atc-natural-sea-water-refractometer/dd-atc-natural-sea-water-refractometer.md) | ¿Qué escala y temperatura de referencia usa? | [Ver serie](salinidad/salinidad.md#evolución-en-veril) | Escala, instrumento, temperatura y muestra. |
| [Temperatura](temperatura/temperatura.md) | [SONOFF](temperatura/sonoff-snzb-02ld/sonoff-snzb-02ld.md) · [ICA KA21](temperatura/termometro-cristal-ica-ka21/termometro-cristal-ica-ka21.md) | ¿Se midió en el mismo sitio y a la misma hora? | [Ver serie](temperatura/temperatura.md#evolución-en-veril) | Hora, ubicación de la sonda o termómetro y si la lectura es manual o de telemetría. |
| [Oxígeno disuelto](oxigeno/oxigeno.md) | [Cómo se mide](oxigeno/oxigeno.md#cómo-se-mide) | ¿Concentración o porcentaje de saturación? | [Sin lecturas registradas](oxigeno/oxigeno.md#seguimiento-en-veril) | Método, hora, ubicación, temperatura, salinidad y si el resultado se expresa en mg/L o porcentaje de saturación. |
| [TDS](tds/tds.md) | [ARKA TDSIL](tds/arka-myaqua-in-line-tds/arka-myaqua-in-line-tds.md) | ¿La muestra es de garrafa o de un punto del RO/DI? | [Lectura registrada](tds/tds.md#evolución-en-veril) | Punto, instrumento, condiciones y ppm indicadas. |

[Practicar con Veril · Comparar concentración y saturación de oxígeno](oxigeno/oxigeno.md#caso-oxigeno)

La salinidad, la temperatura y el oxígeno disuelto describen las
condiciones en las que viven los organismos y se interpretan los tests.
Conviene seguirlas juntas cuando cambia el agua, se interrumpe la
circulación o aparece una desviación en varios parámetros a la vez.

[Comparar dos zonas tras reponer agua](salinidad/salinidad.md#interpretar-una-lectura) · [Interpretar un máximo de temperatura](temperatura/temperatura.md#interpretar-una-lectura)

Para preparar agua y entender las medidas del circuito, abre [Agua de partida y ósmosis](tds/tds.md#agua-de-partida-y-ósmosis).

## Una lectura de oxígeno tiene dos referencias

La concentración en **mg/L** representa el oxígeno presente. El
**porcentaje de saturación** compara esa concentración con la que
tendría el agua en equilibrio con el aire a esa temperatura, salinidad
y presión. Para comparar dos mediciones, conviene conservar ambas
magnitudes y las condiciones usadas para calcular la segunda. El
[cálculo de saturación](oxigeno/oxigeno.md#limitaciones-de-la-medición)
depende de esas condiciones. [USGS, oxígeno disuelto](https://pubs.usgs.gov/wri/1987/4107/report.pdf#page=17)

Por ejemplo, si dos muestras tienen **6,0 mg/L** y sus concentraciones
de saturación calculadas son **6,8** y **6,4 mg/L**, las lecturas
equivalen aproximadamente al **88 %** y al **94 %**, respectivamente.
La segunda está más cerca del equilibrio con el aire y ambas tienen
la misma concentración. Este ejemplo es ilustrativo.

Una subida de temperatura puede reducir la concentración de saturación
al mismo tiempo que cambia la demanda biológica. Para distinguir ambos
efectos, compara **mg/L, saturación y temperatura** en un mismo punto.
Si baja el oxígeno en mg/L y también cae el porcentaje, la variación
de la referencia de saturación solo explica parte del cambio. La
renovación del agua y el balance entre producción y consumo pasan a
ser hipótesis que se pueden contrastar con el horario, la circulación
y medidas en otros puntos. [USGS, factores que afectan al oxígeno](https://pubs.usgs.gov/sir/2014/5210/pdf/sir20145210.pdf#page=21)

## Separar el efecto del lugar y el de la hora

En una urna con roca y cámaras técnicas, comparar dos puntos a horas
distintas mezcla el efecto de la ubicación con el del fotoperiodo.
Si interesa un gradiente, mide ambos puntos lo más cerca posible en
el tiempo. Si interesa la oscilación diaria, repite en el mismo punto
cerca del final de la fase oscura y de la fase iluminada. Si crees que
un episodio depende de una bomba, anota su estado y cuánto tiempo ha
pasado desde la parada o el reinicio.

| Patrón observado | Contraste que ayuda a interpretarlo |
| --- | --- |
| El oxígeno cae al final de la oscuridad en varios puntos. | Repite el contraste día–noche en condiciones comparables para ver si el patrón se repite con el fotoperiodo. |
| Un rincón muestra menos oxígeno que el agua abierta a la misma hora. | Alterna ambos puntos con la misma sonda, dejando estabilizar cada lectura. Si se reproduce, revisa la renovación local. |
| La telemetría térmica cambia tras una intervención en la zona técnica. | Contrasta al mismo tiempo con un termómetro en el display. Así puedes comprobar si el cambio alcanza ambas zonas. |
| La salinidad difiere entre la zona técnica y el display justo después de reponer agua. | Repite cuando el agua se haya homogeneizado y usa la misma escala. La primera comparación puede captar una diferencia local transitoria. |

El pH y el oxígeno pueden subir a la vez durante la iluminación, pero
cada gas responde a su propio gradiente con el aire. Si el pH cambia
y el oxígeno se mantiene, compara el pH con la alcalinidad y examina
el intercambio de CO₂. Si cae el oxígeno, contrasta su concentración
con la temperatura, la circulación y el momento del día.
[Sistema carbonato y calcificación](../sistema-carbonato/README.md)

## Leer un cambio de agua como una secuencia

1. **Antes del cambio**, mide el agua del acuario y la nueva con el
   mismo criterio. La diferencia inicial permite anticipar la dirección
   del cambio en la salinidad y la temperatura.
2. **Después de recuperar la circulación**, comprueba el nivel y toma
   la lectura cuando el agua se haya homogeneizado. Registra el tiempo
   transcurrido para poder comparar esta intervención con otra.
3. **Durante las horas siguientes**, si interesa el efecto sobre el
   oxígeno, sigue su evolución junto con temperatura y circulación.
   El intercambio con el aire y los procesos biológicos siguen
   actuando después de mezclar las dos aguas.

Si calcio, magnesio y alcalinidad se desplazan a la vez, revisa si
también cambió la salinidad. Una variación común puede apuntar a
dilución o concentración. Si la salinidad se mantiene y solo cambia
un parámetro, compara la composición del agua nueva y el método de
ensayo. Los volúmenes, el procedimiento y el cálculo de dilución
están en la [guía de preparación](preparacion-y-cambios/preparacion-y-control-del-agua-salada.md).

## Lecturas relacionadas

- [Sistema carbonato y calcificación](../sistema-carbonato/README.md) para interpretar pH, alcalinidad e intercambio de CO₂.
- [Nutrientes y ciclo del nitrógeno](../nutrientes-y-ciclo-del-nitrogeno/README.md) para relacionar la nitrificación y la carga orgánica con la demanda de oxígeno.

[Química del agua](../README.md)
