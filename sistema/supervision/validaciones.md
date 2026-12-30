# Puesta en servicio y validaciones de Veril

Aquí se registra lo que sigue abierto tras la puesta en servicio. Las comprobaciones pendientes requieren observación local de la instalación.

| Comprobación | Evidencia disponible | Qué falta registrar |
| --- | --- | --- |
| Caudal efectivo de la Jebao DC-650 | Instalación y funcionamiento comprobados el 31/10/2026. La recogida anterior de 120 y 306 L/h corresponde a la Sicce Micra. | El ajuste del 29/12 es 4 de 8. Queda por medir el volumen y tiempo en el pico de pato junto con las condiciones de nivel. |
| Margen de parada y retrosifonado | Están documentadas las tres cámaras y varias cotas en marcha. | Niveles antes y durante una parada, margen libre mínimo, volumen desplazado y recuperación del retorno. |
| ATO y nivel útil | Instalado y comprobado el 31/10/2026. Se anotan rellenos del depósito. | Posición exacta del sensor, niveles de actuación, volumen útil y autonomía en uso. |
| Corte y rearme del ICA | Home Assistant documenta el piloto y las consignas. El termostato local estaba ajustado a 25 °C. | Evidencia del corte a 26,6 °C, conservación del estado en la banda y rearme a 25,6 °C, junto con la respuesta de la toma y del calentador. |
| Aviso por agua | Sensor SNZB-05P con cable documentado. | Ubicación y alcance del cable, alta si procede, comprobación de señal húmeda y seca e identificación del canal de aviso activo, si existe. |
| Recuperación eléctrica | Asignación de seis tomas comunicada el 26/12/2026. | Estado al recuperar alimentación en la configuración de cada toma y funcionamiento físico de sus equipos tras el reinicio. |

El [recorrido general de la circulación](../circulacion/README.md#circulación-comprobada) ya se comprobó. Para la observación local se consultan las [fichas de zonas](../hardscape/zonas/README.md).
