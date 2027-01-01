# Sump integrado y recorrido del agua

[Urna de Veril](README.md) · [Fabricación](fabricacion.md) · [Display y ubicación](display.md)

El compartimento técnico ocupa el extremo derecho de la urna y mide **139 × 296 mm** interiores en planta.

![Cámaras del sump vistas desde arriba](sump-superior.jpg)

**Recorrido del agua** · Display → S01 → paso inferior → S02 → paso superior → S03 → bomba y pico de pato → Display.

![Esquema animado del sump. El agua entra desde el display a S01, pasa por debajo del primer separador a S02, por encima del segundo a S03 y vuelve al display mediante la bomba. Con el retorno en marcha, la superficie de S02 queda a la altura del rebosadero y la de S03 más baja.](flujo-del-sump.gif)

El sump ocupa el extremo derecho de la urna, separado del display por el Lacobel. Las cámaras se numeran en el orden del agua. Las medidas de cada una se expresan como ancho × fondo en planta. Las cotas del compartimento y de las cámaras proceden de medidas nominales y observadas de la urna terminada, con redondeos y juntas entre piezas. La configuración de partida prescinde de filtración mecánica permanente. Los medios instalados se describen en [Procesamiento](../procesamiento/README.md).

## S01 · Entrada

Mide **139 × 86 mm** en planta y llega a los **390 mm de altura interior**. Recibe agua del display por la perforación de **50 mm de diámetro**, documentada a **17 mm del borde superior** y **30 mm de la pared trasera**. El croquis no indica si esas distancias se miden desde el centro o desde el borde de la perforación. Da acceso a la rejilla de entrada. El agua pasa a S02 bajo el separador, por un hueco de unos **50 mm**. Las [40 esferas Mantis](../../biologia/microfauna/bacteriana/mantis-bio-filter-spheres-unidad.md) están en su [soporte impreso en 3D](../procesamiento/soporte-biobolas-cradle/README.md), repartidas en dos módulos de 20. También está instalado provisionalmente aquí, hasta que llegue el calentador definitivo, el [calentador ICA](../../quimica/condiciones-del-agua/preparacion-y-cambios/ica-temperamatic-pro-100w/ica-temperamatic-pro-100w-unidad.md), con la parte alta visible y cubierto por el agua durante los cambios.

## S02 · Skimmer

Mide **139 × 134 mm** en planta. Aloja el [Sicce Shark Skimmer 300](../procesamiento/sicce-shark-skimmer-300-unidad.md) y la [sonda de temperatura del agua](../../quimica/condiciones-del-agua/temperatura/sonoff-snzb-02ld/sonoff-snzb-02ld-HA.md). El agua rebosa hacia S03 por encima del separador, cuyo canto superior queda a unos **50 mm del borde de la urna**. Con el retorno en marcha, el nivel de S02 queda a la altura de ese canto.

## S03 · Retorno

Mide **139 × 77 mm** en planta. Aloja la [Jebao DC-650](../circulacion/jebao-dc-650/jebao-dc-650-unidad.md), que devuelve el agua al display a través del paso del Lacobel y del pico de pato, y el [Life Bio Fil](../../biologia/microfauna/bacteriana/aquaforest-life-bio-fil-unidad.md) en un calcetín colgado. Es la cámara de referencia del nivel para el [ATO](../circulacion/dd-h2ocean-compact-ato-gen-2/dd-h2ocean-compact-ato-gen-2-unidad.md). Con el retorno en marcha, el nivel de S03 queda **por debajo del nivel de S02**. Cambia con la evaporación y con la redistribución del agua durante una parada.

![Separadores del sump vistos de lado](sump-lateral.jpg)

## Acceso y comprobaciones

El espacio técnico debe permitir extraer cada equipo con sus conexiones, acceder a sensores y limpiar las entradas, los pasos y el fondo de las cámaras. El tamaño de una cámara y la profundidad de trabajo condicionan qué equipo puede instalarse y mantenerse. También conviene mantener accesibles los cables y los puntos de desconexión.

El margen sobre el agua atiende al movimiento superficial y al agua que se redistribuye durante una parada. El volumen de retorno por gravedad, el nivel máximo en parada y el reinicio del retorno siguen entre las [validaciones del sistema](../supervision/validaciones.md). Las cotas del montaje no acreditan por sí solas esos márgenes.

La disposición lateral concentra el equipo y reduce el espacio del display. Una cámara accesible permite atender sus componentes y sacar los equipos con las mangueras conectadas. En otros AIO la zona técnica puede estar detrás o en una esquina, con diferentes compromisos de acceso y profundidad del display.

Como referencias sobre cámaras integradas, retorno y niveles se consultaron los manuales de [Red Sea MAX S](https://g1.redseafish.com/wp-content/uploads/2015/11/2761-MAX-S-written-Manual_EN_DE_FR_v2019a-for-web.pdf) y [Fluval Sea Evo](https://fluvalaquatics.com/manuals/fluval-10531-evo-aquarium13.5g-manual-eng-na.pdf). Sus disposiciones corresponden a esos modelos.

## Niveles observados

- **06/09/2026.** Display a unos **35 mm del borde**, S02 al nivel de su rebosadero y S03 a unos **170 mm del borde**, tras añadir ≈7 L y reactivar el retorno. La bomba permaneció sumergida durante la observación.
- **23/09/2026.** Al retirar las rocas, el nivel bajó **12 mm** tanto en display como en S01. S02 permaneció a unos **50 mm del borde**. Tras devolver la roca y reponer la evaporación, el nivel del display quedó a **37 mm del borde**. La bajada de 12 mm en display y S01 se usa para estimar el desplazamiento de la roca. [Registro del 23 de septiembre](../../operaciones/2026/09.md#dia-23).

Para el funcionamiento actual y los niveles que intervienen en una parada, consulta [Circulación](../circulacion/nivel-y-reposicion.md#nivel-reposición-y-reinicio).
