# Retorno entre sump y display

[Circulación de Veril](README.md) · [Cámaras del sump](../urna-vistas/sump.md) · [Niveles y parada](nivel-y-reposicion.md)

La [Jebao DC-650](jebao-dc-650/jebao-dc-650-unidad.md) aspira en **S03**, tras el paso por S01 y S02. El agua vuelve al display por el **pico de pato**, arriba a la derecha y ligeramente orientado hacia el frontal.

El ajuste documentado el **29/12/2026** es **4 de 8**. Para ese ajuste y el montaje actual se adopta **≈220 L/h** como valor de cálculo, con escenarios de **≈110 a 330 L/h**. La referencia de catálogo es **650 L/h**, **1,5 m** de altura a caudal nulo y **8 W** de potencia declarada. [Ficha y curva de la Jebao](jebao-dc-650/jebao-dc-650.md#ficha-oficial-y-documentación-técnica).

## Retorno y caudal medido

![Recorrido del agua por S01, S02 y S03 y retorno al display](../urna-vistas/flujo-del-sump.gif)

### Estimación para el paso 4 de 8

Tomamos **0,13 m** de altura estática aproximada a partir de las cotas disponibles: unos **170 mm** del borde al agua de S03 y **35–37 mm** al agua del display. Son referencias históricas para el cálculo. Con el pico de pato sumergido, la diferencia corresponde a las superficies libres de ambas cámaras. La profundidad del cuerpo de la bomba bajo el agua de S03 no se añade a esa diferencia. Si la boca descarga al aire por encima del display, cuenta la altura hasta la boca. [Niveles observados](../urna-vistas/sump.md#niveles-observados).

Para el tubo, sus cambios de dirección, la rejilla v05 y el pico de pato se suponen **0,02–0,09 m** de pérdidas equivalentes. El diámetro interior, las pérdidas de la boquilla y la curva del paso 4 no están caracterizados. Se ensayan velocidades relativas **0,50 / 0,60 / 0,70** como escenarios. Los ocho pasos del controlador no acreditan una escala lineal de revoluciones.

Leemos aproximadamente **650 L/h a 0 m**, **360 L/h a 0,50 m** y **0 L/h a 1,50 m** en la curva de la caja. Interpolamos entre esos puntos. Para una fracción de velocidad `r`, la altura de la curva de catálogo se consulta en `H_total / r²` y el caudal leído se multiplica por `r`. Son leyes de afinidad aplicadas como aproximación. Los vatios de placa o de la toma no dan directamente el caudal. [Curva de la caja](jebao-dc-650/jebao-dc-650-figuras/curvas-caudal-altura.jpg) · [Hydraulic Institute](https://datatool.pumps.org/pump-fundamentals/pump-curves).

| Escenario | Velocidad supuesta | Altura total | Caudal calculado |
| --- | ---: | ---: | ---: |
| Bajo | 0,50 | 0,13 + 0,09 = 0,22 m | ≈110 L/h |
| Central | 0,60 | 0,13 + 0,05 = 0,18 m | ≈216 L/h |
| Alto | 0,70 | 0,13 + 0,02 = 0,15 m | ≈330 L/h |

En el escenario central, **0,18 / 0,60² = 0,50 m** en la curva de catálogo. El resultado es **360 × 0,60 ≈216 L/h**, redondeado a **≈220 L en una hora**, **≈3,7 L/min** o **≈2,9 volúmenes del sistema por hora** sobre 75 L nominales. Los extremos de la tabla son escenarios de sensibilidad. Las pérdidas reales varían con el flujo y la posición del nivel en S03.

### Caudal medido con la Sicce Micra

El **19/10/2026** se identificó la bomba anterior como [Sicce Micra](../../quimica/condiciones-del-agua/preparacion-y-cambios/sicce-micra/sicce-micra-unidad.md) y se lavó su filtro, que estaba bastante obstruido. Las recogidas manuales se hicieron en el pico de pato. La conversión es litros recogidos divididos por segundos, multiplicados por 3.600.

| Recogida | Caudal | Sobre 60 L de display | Sobre 75 L de sistema |
| --- | ---: | ---: | ---: |
| Antes del lavado, 500 mL en 15 s | 120 L/h | 2 veces/h | 1,6 veces/h |
| Después del lavado, 850 mL en 10 s | 306 L/h | 5,1 veces/h | 4,08 veces/h |

La secuencia de la Micra muestra cómo puede bajar el flujo por una obstrucción. Las comparaciones requieren el mismo punto de recogida, montaje, nivel y ajuste.

### Tubería y accesorios

El tubo instalado y la [rejilla de aspiración impresa](jebao-dc-650/rejilla-dc650/README.md) forman parte del retorno. El [Eheim 4005843 de 3 m y 16/22 mm](../../quimica/condiciones-del-agua/preparacion-y-cambios/eheim-4005843/eheim-4005843-unidad.md) se adquirió para llenado y trasvases. El diseño de boquilla propone una salida ancha y plana orientable. La salida documentada para las recogidas es el pico de pato.

## Interpretar un cambio de caudal

Con la Micra, el volumen recogido pasó de 500 a 850 mL (**+70 %**) y el caudal de 120 a 306 L/h (**+155 %**, 186 L/h más), porque las recogidas duraron 15 y 10 s. La obstrucción observada apoya que el filtro restringía el paso. La reinstalación también formó parte de la intervención. Doce días después se cambió de bomba, de modo que aquel ensayo no informa sobre la duración de la mejoría ni sobre el caudal de la Jebao.

La DC-650 tiene ocho pasos. La altura de descarga, el tubo, la boquilla y la aspiración condicionan el rendimiento de cada ajuste. Si hace falta compararlo, mantén nivel, punto de recogida y descarga, y usa varias recogidas. Mover el recipiente bajo un chorro libre puede dejar la descarga igual. Elevar la descarga para llegar al recipiente cambia el montaje.

Si el retorno se debilita, mira primero dónde aparece el problema:

| Señal | Qué comprobar |
| --- | --- |
| S03 está bajo y la salida toma aire | Revisar cuánto cubre el agua la aspiración y comprobar el depósito y el aporte del ATO. |
| S03 tiene su nivel habitual, pero sale menos agua | Comprobar la rejilla, el tubo y el pico de pato. Comparar caudales con la misma altura de descarga. |
| La toma indica consumo, pero no se aprecia salida | Revisar el estado del controlador y confirmar el movimiento en el pico de pato. |

**Ejemplo simulado.** Tres recogidas de 10 s suman 2,40 L antes de una pérdida, 1,80 L cuando baja la salida y 2,31 L tras limpiar. Dan **288, 216 y 277,2 L/h**, pese a que las tres series indican 7 W. La caída es del **25 %**. Se recupera el **85 % de lo perdido** y queda el **96,25 % del caudal inicial**. Los intervalos entre las tres recogidas fueron 284,4–291,6, 212,4–219,6 y 273,6–280,8 L/h. La dispersión describe las repeticiones; perder parte del chorro de forma sistemática queda fuera de ella.

## Sustitución por la Jebao DC-650

El **19/10/2026** se pidió la Jebao a EliteReef Kanarias para regular el retorno y usar potencia media la mayor parte del tiempo. El **31/10** se instaló y se comprobó su funcionamiento. La Sicce Micra se retiró, limpió y guardó. Los **120 y 306 L/h** medidos antes y después de limpiar el 19/10 corresponden a la Sicce. El **29/12** quedó registrado el **paso 4 de 8** de la Jebao, sin una medición de caudal. [Unidad](jebao-dc-650/jebao-dc-650-unidad.md).

Para recalcular el escenario, revisar la diferencia de nivel y cualquier cambio en la rejilla, el tubo o la boquilla. Los límites eléctricos anteriores procedían de la Micra. La relación entre consumo y funcionamiento se describe en [Supervisión de los equipos](supervision-de-equipos.md). [Ficha de intervención](../mantenimiento.md#ficha-para-copiar).

## Identificación de la bomba anterior

La bomba anterior del retorno se documentó inicialmente como **Sicce Micra Plus 600**. La inspección del 19/10 identificó una **Sicce Micra**. Los **600 L/h** y las cifras de altura de **0,85 m** del manual y **0,8 m** del catálogo corresponden a la Plus. Las recogidas del 19/10 están documentadas arriba. El [historial eléctrico de la toma](supervision-de-equipos.md#historial-eléctrico-de-la-toma-off-act-02) conserva las lecturas de esa etapa.

[Recogidas y pedido del 19/10](../../operaciones/2026/10.md#dia-19) · [Puesta en servicio del 31/10](../../operaciones/2026/10.md#dia-31) · [Ajuste del 29/12](../../operaciones/2026/12.md#dia-29).
