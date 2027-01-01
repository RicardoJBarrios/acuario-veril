# Supervisión de las bombas y el ATO

[Circulación de Veril](README.md) · [Supervisión general](../supervision/README.md) · [Validaciones](../supervision/validaciones.md)

## Alimentación y supervisión

La asignación del **26/12/2026** vincula cada toma con su equipo. El controlador local gestiona la velocidad o la reposición, según el caso.

| Equipo | Identificador y toma | Comprobación física |
| --- | --- | --- |
| [Jebao DC-650](jebao-dc-650/jebao-dc-650-unidad.md) | `ver-pmp-01` · `off-act-04` | Salida en el pico de pato y niveles de S02 y S03. |
| [Mantis Tourbon 60](mantis-tourbon-60/mantis-tourbon-60-unidad.md) | `ver-pmp-02` · `off-act-03` | Movimiento de la superficie y la corriente esperada para su modo. |
| [Bomba del ATO](dd-h2ocean-compact-ato-gen-2/dd-h2ocean-compact-ato-gen-2-unidad.md) | `ver-pmp-03` · `off-act-02` | Aporte al caer el nivel y cese al recuperar la referencia de S03. |

Una lectura de potencia indica consumo de la toma. Para confirmar caudal, reposición o reinicio se observa el efecto físico. [Inventario de tomas](../supervision/README.md#tomas-asignadas).

### Historial eléctrico de la toma off-act-02

El **29/09/2026** Zigbee2MQTT devolvió para `off-act-02` protección activada, máximos de **20 W** y **0,3 A**, temporización desactivada y límites mínimos y de tensión desactivados. En esa lectura estaba apagado y marcaba 0 W y 0 A. Los máximos partían del histórico de la bomba anterior, con mediana de 6,50 W, máximo de 7,27 W y 0,05–0,06 A en muestras positivas. El **31/10** se registraron **9,74 W** con la Jebao cuando figuraba en esa toma. Desde el 26/12 esa toma está asignada al ATO. Queda sin registrar la configuración de protección de `off-act-04` y no se hizo una prueba deliberada de disparo.

[Lecturas del 29/09](../../operaciones/2026/09.md#dia-29) · [Instalación del 31/10](../../operaciones/2026/10.md#dia-31) · [Tomas del 26/12](../../operaciones/2026/12.md#dia-26).
