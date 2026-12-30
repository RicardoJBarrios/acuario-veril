# ARKA myAQUA In-Line TDS Meter (TDSIL)

[Hardware](../../../../sistema/README.md) · [¿A qué tramo del circuito corresponde la lectura?](../tds.md#agua-de-partida-y-ósmosis)

## Identificación

| Campo | Dato |
| --- | --- |
| Fabricante | ARKA Biotechnologie GmbH |
| Marca/línea | ARKA myAQUA |
| Producto | In-Line TDS Meter (medidor TDS en línea) |
| Referencia | TDSIL |
| Función | Lectura en línea del TDS indicado en agua |
| Alimentación | Una pila de botón de litio **CR2450 de 3 V**, según el [manual](#extracción-segura-de-la-pila) |

El fabricante describe el equipo como un medidor para determinar TDS de forma continua en circuitos de ósmosis inversa. No es una sonda de conductividad ni un medidor portátil de inmersión.

## Manual

Traducción al español de las dos páginas del [manual oficial alemán e inglés](arka-tdsil-manual-de-en.pdf). Se traduce una sola vez el texto que ARKA presenta en ambos idiomas. Las figuras conservan los rótulos originales y llevan debajo su correspondencia en español.

### Advertencias

1. Un uso inadecuado puede dañar el aparato.
2. Evita el calor y la luz solar directa.
3. El aparato no es impermeable. Si penetra líquido en su interior, puede producirse un cortocircuito.

### Extracción segura de la pila

Este aparato contiene una **pila de litio CR2450 de 3 V**.

**Advertencia del manual.** Asegúrate de que la pila esté completamente descargada. Abre el compartimento situado en la parte trasera del aparato y extrae la pila con cuidado. Ya puedes desechar la pila y el aparato por separado.

### Partes del medidor

![Ilustración del ARKA myAQUA In-Line TDS con sus partes señaladas](./arka-tdsil-partes.png)

*Figura de ARKA, página 1.* A la izquierda, **pantalla LCD** e **indicadores de estado**. A la derecha, **compartimento de la pila**, **botón de encendido y apagado** y **conexión de agua**. El **2 ppm** de la pantalla es el valor que aparece en la ilustración del manual.

### Intervalo de medida y especificaciones

| Parámetro | Valor declarado |
| --- | --- |
| Intervalo de TDS | 0–999 ppm |
| Exactitud | ±2 % |
| Consumo | 2,5 mA |
| Temperatura de funcionamiento | 0–50 °C |
| Consumo en espera | 100 μA |

### Montaje

![Figura de montaje con el adaptador y el clip de seguridad señalados](./arka-tdsil-montaje.png)

*Figura de ARKA, página 2.* **Adapter** significa **adaptador** y **Sicherungsring / Circlips** señala el **clip azul de seguridad**.

1. Quita los clips azules de seguridad de los adaptadores.
2. Conecta los adaptadores al aparato y a los tubos.
3. Vuelve a colocar los clips de seguridad.

### Puesta en marcha

Enciende el aparato con el botón **ON/OFF** y abre después el suministro de agua. El aparato comenzará a medir.

### Indicadores de estado

Además del valor de TDS en pantalla, una luz indica el intervalo de sólidos disueltos.

| Luz | TDS indicado |
| --- | ---: |
| Verde | 0–50 ppm |
| Azul | 51–300 ppm |
| Roja | >300 ppm |

ARKA indica en el manual que considera agua de ósmosis la que tiene un TDS **inferior a 50 ppm**. La tabla de luces incluye **50 ppm** dentro del verde.

## Caja y etiquetas

![Caja desplegada del ARKA myAQUA In-Line TDS de Veril](./arka-tdsil-caja.jpg)

El frontal identifica el producto como **ARKA myAQUA In-Line TDS** y lo describe como medidor en línea. El **2 ppm** que aparece en el dibujo de la pantalla corresponde a la ilustración del embalaje.

**Traducción del texto comercial.** El medidor en línea ARKA myAQUA permite determinar de forma rápida, precisa y continua los sólidos disueltos totales (TDS) del agua. Gracias a las conexiones de **¼″** o a los adaptadores de **⅜″**, es adecuado para sistemas de ósmosis inversa estándar. El envase presenta el mismo texto en alemán, inglés y francés.

| Dato impreso | Valor |
| --- | --- |
| Referencia | `ITEM #TDSIL` |
| Código EAN | `4260735741333` |
| Intervalo de medida | **0–999 ppm de TDS** |
| Exactitud declarada | **±2 %** |
| Fabricante | ARKA Biotechnologie GmbH, Mühlbach 53–55, D‑90552 Röthenbach |
| Registro de residuos de aparatos eléctricos (WEEE) | DE 40563632 |
| Registro de pilas (BattG) | DE 48830591 |

**QR de la caja.** El código contiene `http://www.arka-biotech.de/produkte/in-line-tds-messgeraet` y redirige a la [ficha oficial de ARKA por HTTPS](https://www.arka-biotech.de/produkte/in-line-tds-messgeraet). Allí se publican las especificaciones del medidor, la compatibilidad con conexiones de ¼″ y adaptadores de ⅜″ y dos documentos para este modelo: el [manual general](arka-tdsil-manual-de-en.pdf) y la [información específica sobre la pila](arka-tdsil-informacion-pila-v1-0.pdf#page=7). La página también ofrece guías generales de acuario y muestra productos compatibles.

La [etiqueta adherida al reverso del medidor se documenta en la ficha de unidad](arka-myaqua-in-line-tds-unidad.md#etiqueta-trasera).

## Ficha oficial y documentación técnica

ARKA presenta el aparato para medición en línea en equipos de ósmosis. La ficha de producto anuncia conexiones para tubo de **¼″** y adaptadores de **⅜″**. El manual ilustrado muestra el montaje mediante adaptadores y clips.

### Información específica de la pila

ARKA publica un [documento específico para la pila del TDSIL, versión 1.0 de 21/12/2026](arka-tdsil-informacion-pila-v1-0.pdf#page=7). La página 7 está en español y describe las características, la sustitución, las advertencias y la recogida de la pila. El anexo contiene la declaración del fabricante de la celda.

| Dato | Declarado por ARKA |
| --- | --- |
| Tipo y cantidad | Una CR2450 no recargable |
| Tensión nominal | 3 V |
| Química | Litio–dióxido de manganeso (Li-MnO₂) |
| Peso | ≈6,1 g |
| Contenido de litio | ≈0,174 g |
| Fabricante de la celda documentada | Yufeng Battery Technology (Guangzhou) Co., Ltd. |
| Sustitución | Por el usuario, sin herramientas, con tapa de clip |

#### Sustitución de la pila

1. Localiza el compartimento en la parte trasera.
2. Abre la tapa de clip en dos movimientos y retírala.
3. Saca la pila usada.
4. Coloca una CR2450 nueva siguiendo las marcas de polaridad **+** y **−** del compartimento.
5. Vuelve a colocar la tapa y comprueba que encaje firmemente.

Según la hoja, las pilas de botón se mantienen fuera del alcance de los niños. Si se sospecha ingestión, la hoja indica buscar atención médica inmediata. Evita recargar, abrir, calentar o cortocircuitar la pila, y mantenla alejada del fuego. Al retirarla evita que un objeto metálico toque ambos polos. Si la tapa no cierra bien, retira la pila y deja de usar el equipo. Retírala también en periodos prolongados sin uso. Deposita las pilas usadas en un punto de recogida selectiva.

ARKA adjunta la declaración de conformidad de Yufeng para la CR2450 del lote **202607981-03**, fechada el **21/12/2026**. Ese número identifica el lote de la declaración. El lote de la pila instalada en Veril queda sin identificar.

## Información complementaria

### Alcance de la indicación

El manual declara una exactitud de ±2 % y deja sin especificar la base de ese porcentaje, la resolución, el factor de conversión a TDS, la compensación de temperatura y un procedimiento de calibración. En Veril se registra el número de la pantalla como TDS indicado por este instrumento.

### Uso y límites

El equipo se conecta a una línea de agua mediante sus adaptadores. Es el único medidor instalado en el [RO/DI de Veril](../sistema-ro-di/sistema-ro-di.md#circuito-instalado), después de la válvula de salida DI.

La ficha del fabricante describe el equipo como apto para monitorización permanente. Para seguir el agua producida por el DI de Veril, registra el número de la pantalla con el agua circulando. El intervalo verde admite cualquier indicación de 0 a 50 ppm.

## Unidades adquiridas

[Unidad de Veril](arka-myaqua-in-line-tds-unidad.md).

## Fuentes y cobertura

### Fuentes

- [ARKA: In-Line TDS Meter](https://www.arka-biotech.de/produkte/in-line-tds-messgeraet) — identidad, rango, exactitud, consumo, temperatura y conexiones anunciadas.
- [Instrucciones oficiales ARKA myAQUA In-Line TDS Meter (PDF)](https://www.arka-biotech.de/fileadmin/Anleitungen/ARKA_myAQUA_Anleitung_In-Line_TDS_Messger%C3%A4t_DE-EN.pdf) — edición alemán e inglés, dos páginas. [Copia local](arka-tdsil-manual-de-en.pdf).
- [ARKA: Información sobre la pila, versión 1.0](https://www.arka-biotech.de/fileadmin/Dokumente/Sicherheitsdatenbl%C3%A4tter/Batterieinformation/BATTERIEINFORMATION_MA400_TDSIL_ALLE_SPRACHEN.pdf#page=7) — texto oficial en español, procedimiento y declaración adjunta. [Copia local](arka-tdsil-informacion-pila-v1-0.pdf#page=7).
- [Catálogo ARKA Aquatics](https://www.arka-biotech.de/fileadmin/Katalog/ARKA_AQUATICS_Catalogue_EN.pdf) — confirma la referencia de producto TDSIL.

Cobertura del manual: advertencias, extracción de la pila, partes del aparato, especificaciones, montaje, puesta en marcha e indicadores. Las dos figuras proceden de sus páginas 1 y 2. La caja del ejemplar queda documentada mediante la fotografía del propietario del 29/12/2026.
