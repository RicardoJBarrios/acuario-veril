# Nivel, reposición y parada del retorno

[Circulación de Veril](README.md) · [Retorno](retorno.md) · [Cámaras y niveles observados](../urna-vistas/sump.md#niveles-observados)

## Nivel, reposición y reinicio

El ATO forma parte del **control de nivel y reposición**. Su bomba transfiere agua del depósito a S03 cuando baja el nivel. La Jebao mantiene el intercambio continuo entre display y sump. La reposición compensa la evaporación y ayuda a mantener la salinidad. [Referencia de salinidad](../../quimica/condiciones-del-agua/salinidad/salinidad.md).

Con el retorno en marcha, **S02 rebosa por el canto del separador hacia S03**, que trabaja a un nivel inferior. La evaporación se refleja principalmente en S03. Al parar la Jebao, el agua puede redistribuirse entre el display y las cámaras sin que cambie el volumen total. [Esquema de las cámaras](../urna-vistas/sump.md). El [D-D Compact ATO Gen 2](dd-h2ocean-compact-ato-gen-2/dd-h2ocean-compact-ato-gen-2-unidad.md) toma S03 como cámara de referencia del nivel. El depósito de **15 L nominales** aporta agua **RO/DI sin sal**. El cambio de agua tiene su [propio procedimiento](../../quimica/condiciones-del-agua/preparacion-y-cambios/README.md).

- **Nivel mínimo de S03.** Debe cubrir la aspiración durante el funcionamiento.
- **Nivel operativo.** Es la referencia del ATO con el retorno en régimen. La ubicación exacta del sensor, el volumen útil y la autonomía del depósito quedan sin registrar.
- **Nivel máximo en parada.** Debe dejar margen para el agua que vuelve al sump por gravedad o retrosifonado. Quedan por cuantificar el volumen de parada y el margen efectivo. La comprobación inicial de la DC-650 y el ATO del 31/10 confirma que ambos funcionaron tras su instalación.

### Distinguir evaporación y redistribución

| Qué ocurre | Cómo interpretar el nivel |
| --- | --- |
| Baja S03 durante el funcionamiento normal | Comparar en el mismo régimen del retorno. La evaporación reduce el agua total y se aprecia primero en la cámara de retorno. |
| Se detiene la Jebao y S03 sube aunque no se haya rellenado | El agua se redistribuye por gravedad. Esa subida no supone que haya entrado agua nueva. |
| Se vuelve a encender el retorno | Comprobar que la aspiración permanece sumergida, que vuelve a salir agua por el pico de pato y que S02 y S03 recuperan sus niveles de trabajo. |

Para caracterizar el margen durante una parada, registrar los niveles con el retorno en marcha, con el agua estabilizada tras apagarlo y tras el reinicio. Anotar si el ATO aportó agua durante la observación. [Validaciones pendientes](../supervision/validaciones.md).

### Balance del depósito del ATO

Se documentó un relleno hasta **15 L el 05/11/2026**, otro relleno el **21/11** y un relleno hasta **13,5 L el 04/12**. Los 1,5 L de diferencia entre las marcas finales no dan el consumo. Para calcular la salida del depósito, suma las recargas al volumen inicial y resta el volumen restante antes del siguiente relleno. Si hubo otras extracciones, sepáralas para atribuir al ATO su parte.

El **30/12/2026 a las 10:00** se añadieron **5 L de agua RO/DI** al bidón, alcanzando **14,5 L**.

En cuatro días simulados, un depósito empieza con 10 L, recibe 3 L y acaba con 9 L. Salieron **4 L**, una media de **1 L/día**. El volumen transferido y el nivel de S03 con el retorno en marcha describen comprobaciones distintas.

## Documentación del ATO de primera generación

El **D-D H2Ocean Compact ATO de primera generación** figura en la planificación anterior. Se conserva su [manual](dd-h2ocean-compact-ato/h2ocean-compact-ato-manual.pdf) como referencia histórica. La unidad instalada figura como [Gen 2](dd-h2ocean-compact-ato-gen-2/dd-h2ocean-compact-ato-gen-2-unidad.md). El enchufe supervisa su alimentación y el controlador del ATO gestiona los sensores, la bomba y las protecciones locales.

[Instalación del ATO y la Jebao](../../operaciones/2026/10.md#dia-31) · [Relleno del 30/12](../../operaciones/2026/12.md#dia-30).
