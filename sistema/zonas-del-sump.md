# Urna y sump de Veril

Veril utiliza una urna artesanal AIO tipo península fabricada por **Elite Reef Kanarias S.L.** La urna mide **750 × 320 × 400 mm** por fuera. El display ocupa **594 × 308 mm** interiores en planta y el sump, integrado a la derecha, **139 × 296 mm**. Se usan **60 L nominales de display** y **75 L nominales de sistema**. Los **96 L** resultan de multiplicar las dimensiones exteriores y son una referencia geométrica. El volumen operativo del display se explica en [Hardscape](hardscape/README.md).

![Cámaras del sump vistas desde arriba](urna-vistas/sump-superior.jpg)

**Recorrido del agua** · Display → S01 → paso inferior → S02 → paso superior → S03 → Display.

## S01 · Entrada

Mide **139 × 86 mm** en planta y llega a los **390 mm de altura interior**. Recibe agua del display por la perforación de **50 mm de diámetro**, documentada a **17 mm del borde superior** y **30 mm de la pared trasera**. Da acceso a la rejilla de entrada. El agua pasa a S02 bajo el separador, por un hueco de unos **50 mm**. Aquí se documentaron las [40 esferas Mantis](../biologia/microfauna/bacteriana/mantis-bio-filter-spheres-unidad.md), con la denominación anterior **C1**. También está instalado provisionalmente aquí, hasta que llegue el calentador definitivo, el [calentador ICA](../quimica/condiciones-del-agua/preparacion-y-cambios/ica-temperamatic-pro-100w/ica-temperamatic-pro-100w-unidad.md), con la parte alta visible y cubierto por el agua durante los cambios. Se apaga antes de cada cambio.

## S02 · Skimmer

Mide **139 × 134 mm** en planta. Aloja el [Sicce Shark Skimmer 300](procesamiento/sicce-shark-skimmer-300-unidad.md) y la [sonda de temperatura del agua](../quimica/condiciones-del-agua/temperatura/sonoff-snzb-02ld/sonoff-snzb-02ld-HA.md). El agua pasa a S03 por encima del separador, que deja unos **50 mm** hasta el borde.

## S03 · Retorno

Mide **139 × 77 mm** en planta. Aloja la [Jebao DC-650](circulacion/jebao-dc-650-unidad.md), que devuelve el agua al display, y el [Life Bio Fil](../biologia/microfauna/bacteriana/aquaforest-life-bio-fil-unidad.md) en un calcetín colgado. Es la cámara de referencia del nivel para el [ATO](circulacion/dd-h2ocean-compact-ato-gen-2-unidad.md). El nivel cambia con la evaporación y con la redistribución del agua durante una parada.

![Separadores del sump vistos de lado](urna-vistas/sump-lateral.jpg)

## Construcción y acceso

La urna es un AIO con compartimento técnico lateral integrado. El separador organiza el espacio y los pasos de agua entre el display y las cámaras. La dimensión exterior, el volumen de agua y el espacio disponible para los organismos describen magnitudes distintas. Las superficies ocupadas por roca, arena y equipos reducen el volumen libre.

El espacio técnico debe permitir extraer cada equipo con sus conexiones, acceder a sensores y limpiar las entradas, los pasos y el fondo de las cámaras. El tamaño de una cámara y la profundidad de trabajo condicionan qué equipo puede instalarse y mantenerse. También conviene mantener accesibles los cables y los puntos de desconexión.

El margen sobre el agua atiende al movimiento superficial y al agua que se redistribuye durante una parada. El volumen de retorno por gravedad, el nivel máximo en parada y el reinicio del retorno siguen entre las [validaciones del sistema](supervision/validaciones.md). Las cotas del montaje no acreditan por sí solas esos márgenes.

| Pieza | Material y dimensiones |
| --- | --- |
| Base encajada | Vidrio de 10 mm, **736 × 306 mm** |
| Frontal y trasera | Vidrio ultraclaro de 6 mm, cada pieza **750 × 400 mm** |
| Laterales cortos | Vidrio ultraclaro de 6 mm, cada pieza **306 × 400 mm** |
| Separador del display | Lacobel negro de **5 mm**, con dos perforaciones circulares para entrada y retorno |
| Separadores internos | Dos vidrios de **≈137 × 340 × 6 mm**. El ancho calculado deja ≈1 mm de silicona a cada lado. |
| Acabado | Silicona negra y vinilado negro texturado en AIO, base y trasera |
| Apoyo | Pieza continua de [EVA BIBODU](bibodu-espuma-eva-unidad.md) de **750 × 320 × 5 mm**, recortada de un rollo de **150 × 32 cm**. Densidad y dureza comerciales de **80 kg/m³** y **25 kPa**. |

La parte superior puede ser **1–2 mm** más estrecha en el sentido de los 320 mm por el espesor de la silicona. Las dos referencias de la perforación se conservan según el croquis original. El espacio sobre la urna condiciona la extracción de la copa, los sensores, las bombas y las herramientas. El mueble superior BESTÅ tiene unos **20 cm de fondo** y el punto de suspensión planteado a **70 cm sobre la mesa** corresponde al anclaje, no a la altura de los emisores sobre el agua. La altura de la pantalla se consulta en [Iluminación](iluminacion/README.md).

## Niveles observados

- **06/09/2026.** Display a unos **35 mm del borde**, S02 al nivel de su rebosadero y S03 a unos **170 mm del borde**, tras añadir ≈7 L y reactivar el retorno. La bomba permaneció sumergida durante la observación.
- **23/09/2026.** Al retirar las rocas, el nivel bajó **12 mm** tanto en display como en S01. S02 permaneció a unos **50 mm del borde**. Esta diferencia entre cámaras interviene en la estimación del desplazamiento de la roca.

Para el funcionamiento actual y los niveles que intervienen en una parada, consulta [Circulación](circulacion/README.md#nivel-reposición-y-reinicio).

## Entorno

La urna está a la izquierda del escritorio, en un despacho de unos 9 m² en Santa Cruz de Tenerife. La ventana con cristal esmerilado da a un patio interior. La luz ambiental cambia con la incidencia exterior y el esmerilado la difunde. El rack, la impresora 3D y otros equipos informáticos aportan calor durante el uso habitual del despacho. Hay aire acondicionado portátil, con salida a la ventana, y ventilador de techo. Estas condiciones ayudan a interpretar temperatura, evaporación y luz ambiental.

El aire acondicionado se sitúa a la derecha de la urna, entre esta y la ventana. Su tubo evacua aire caliente por la ventana. La posición del mueble superior, la luminaria y su cableado condiciona el recorrido de extracción de equipos y herramientas.

El despacho está en la cuarta planta de un edificio de cinco y se usa habitualmente durante jornadas de más de diez horas. La ventana tiene dos hojas y no dispone de persianas ni cortinas. La carga térmica de los equipos informáticos depende de su uso y ventilación. El cristal esmerilado difunde la luz procedente del patio.

La disposición lateral concentra el equipo y reduce el espacio del display. Una cámara accesible permite atender sus componentes y sacar los equipos con las mangueras conectadas. En otros AIO la zona técnica puede estar detrás o en una esquina, con diferentes compromisos de acceso y profundidad del display.

Como referencias sobre cámaras integradas, retorno y niveles se consultaron los manuales de [Red Sea MAX S](https://g1.redseafish.com/wp-content/uploads/2015/11/2761-MAX-S-written-Manual_EN_DE_FR_v2019a-for-web.pdf) y [Fluval Sea Evo](https://fluvalaquatics.com/manuals/fluval-10531-evo-aquarium13.5g-manual-eng-na.pdf). Sus disposiciones corresponden a esos modelos.

![Urna vacía antes de instalar el hardscape](urna-vistas/urna-vacia.jpg)

## Llenado inicial

El 05/09/2026 se usó agua de mar filtrada con UV de Elite Reef Kanarias, con recipientes nominales de **30, 30 y 20 L**. La cantidad trasvasada fue probablemente menor que la suma de las capacidades. El 06/09 se añadieron **≈7 L**. Dos bidones de **15 L**, uno lleno y otro con poca agua, quedaron fuera del sistema. El volumen real del primer llenado queda indeterminado.

## Esquema de fabricación

[Esquema original de la urna](urna-vistas/urna.png).
