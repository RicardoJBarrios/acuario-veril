# Técnica de la urna

## Configuración AIO

El compartimento técnico lateral recibe el agua del display, aloja el equipo y devuelve el agua mediante una bomba de retorno. Está integrado en la urna y no es un sump inferior externo.

La configuración base prescinde de filtración mecánica permanente. La [ficha de procesamiento](../../../sistema/01_dimensiones/07_procesamiento.md#medios-biológicos-documentados) recoge los medios biológicos incorporados y sus fechas.

## Recorrido hidráulico

La zona técnica tiene tres cámaras interiores. La cámara **Entrada** queda documentada con unas dimensiones nominales de **139 × 86 × 390 mm** (ancho × fondo × altura interior). Las otras dos cámaras se expresan aquí en planta como **Skimmer** (**139 × 134 mm**) y **Retorno** (**139 × 77 mm**):

```text
Display
→ Entrada: Entrada circular y paso a la zona técnica
→ Paso inferior de aproximadamente 50 mm a Skimmer
→ Skimmer: espumador y sonda de temperatura del agua
→ Paso superior de aproximadamente 50 mm a Retorno
→ Retorno: bomba de retorno y zona prevista para el sensor de reposición
→ Retorno al display
```

La cámara **Entrada** concentra la entrada y el acceso a la rejilla. Su altura interior nominal es de **390 mm**, calculada como **400 mm de altura exterior menos 10 mm del fondo**; los **340 mm** de los separadores internos no son la altura de esta cámara, sino la altura de una pieza que deja un paso inferior aproximado de 50 mm hacia Skimmer. La entrada a esta cámara se realiza mediante una perforación de **50 mm de diámetro**, situada a **17 mm del borde superior** y a **30 mm de la pared trasera**. La cámara **Skimmer** aloja el espumador y la [sonda de agua del control térmico](../../../sistema/04_control-termico.md). En la observación del 23 de septiembre de 2026, su nivel quedó 50 mm por debajo del borde, frente a 37 mm en display/Entrada; esa cota describe la observación y no se adopta aquí como nivel universal para todos los regímenes. La cámara **Retorno** aloja la bomba que devuelve el agua al display. La [configuración hidráulica](../../../sistema/01_dimensiones/03_hidraulica.md#reposición-automática-y-consecuencias-hidráulicas) sitúa allí la referencia de nivel prevista para la reposición.

## Equipo técnico

- [Sicce Shark SKIMMER 300](../sicce-shark-skimmer-300/sicce-shark-skimmer-300.md): Skimmer de la cámara Skimmer
- [Jebao DC-650](../jebao-dc-650/jebao-dc-650.md). Bomba de retorno instalada el 31/10/2026. La [Sicce Micra](../sicce-micra/sicce-micra.md), identificada el 19/10 tras corregir la referencia Micra Plus, corresponde a la [etapa anterior](../../../planes-y-procedimientos/01_sustitucion-bomba-retorno-jebao-dc-650.md).
- [ICA Temperamatic Pro 100 W](../ica-temperamatic-pro-100w/ica-temperamatic-pro-100w.md#aplicación-comunicada-en-veril). El diseño inicial situaba el calentador junto al espumador. El propietario comunicó que colocó esta unidad junto a las biobolas.
- [Mantis Tourbon 60](../mantis-tourbon-60/mantis-tourbon-60.md): Bomba de movimiento del display
- [D-D H2Ocean Compact ATO Gen 2 (DDATO2)](../dd-h2ocean-compact-ato-gen-2/dd-h2ocean-compact-ato-gen-2.md): equipo instalado el 31/10/2026. El propietario comunicó la comprobación de su funcionamiento
- [Barril GRAF de 15 l](../dd-h2ocean-compact-ato/graf-barril-agroalimentario-15l.md): Depósito de agua RO/DI para el ATO

El diseño debe permitir retirar y mantener el skimmer, el calentador, las bombas, el sensor del ATO, los sensores de temperatura y la rejilla de entrada.

## Niveles de agua

[Ejercicio · Distinguir pérdida de agua y redistribución entre cámaras](../../../aprender/niveles.md)

- Nivel mínimo de Retorno: Límite inferior para evitar que la bomba aspire aire
- Nivel operativo: Altura normal con el ATO y el equipo funcionando
- Nivel máximo seguro: Altura compatible con el agua que retorna durante un corte eléctrico

El ATO repone únicamente agua **RO/DI** en la cámara Retorno. El sistema debe quedar dispuesto para evitar el sifonado y permitir la limpieza del sensor.

## Comprobaciones de montaje

- Paso de agua entre display y zona técnica sin desbordamientos
- Nivel estable en la cámara del skimmer
- Acceso de mantenimiento en las tres cámaras
- Funcionamiento silencioso del rebosadero superior
- Circulación sin microburbujas persistentes hacia el display
- Margen de agua suficiente en la cámara Retorno
- Comportamiento del sistema durante el llenado, la circulación y un corte eléctrico

[Reconstruir el recorrido a partir de las fotografías y las medidas](../../../aprender/urna.md)
