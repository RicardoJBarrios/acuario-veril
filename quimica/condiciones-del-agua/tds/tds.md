# Sólidos disueltos totales (TDS)

[Condiciones del agua](../README.md) · [Punto de medida del RO/DI](#agua-de-partida-y-ósmosis) · [Agua de garrafa](unex-neutrex-agua-desionizada/unex-neutrex-agua-desionizada.md)

## Qué es y qué mide

Los **sólidos disueltos totales** (*total dissolved solids*, TDS) expresan cuánta materia disuelta hay en un volumen de agua. Incluyen sales, minerales y la fracción de materia orgánica disuelta que queda como residuo bajo las condiciones del ensayo. Por ejemplo, pueden contribuir el sodio, el calcio, el magnesio, el cloruro, el bicarbonato y el sulfato. La arena y otras partículas retenidas al filtrar pertenecen a los sólidos en suspensión. El TDS de laboratorio suele expresarse en **mg/L**. [Bureau of Reclamation, TDS medido](https://www.usbr.gov/mp/TFFIP/useful-unit-conversions.html)

### Por qué importa

Los TDS permiten seguir cambios en el agua de partida y evaluar cuánto material disuelto retira un tratamiento. En un acuario marino, su aplicación principal es comprobar el **agua de reposición** y el **agua con la que se prepara la mezcla salada**. Al evaporarse agua del acuario, las sales quedan en él. Si el agua de reposición aporta más solutos, estos pueden acumularse con las reposiciones sucesivas. En el acuario y en la mezcla ya preparada, la magnitud de control es la [salinidad](../salinidad/salinidad.md).

### TDS, conductividad y salinidad

| Magnitud | Qué representa | Unidad habitual |
| --- | --- | --- |
| TDS por gravimetría | Masa de residuo por volumen de muestra filtrada | mg/L |
| Conductividad eléctrica (EC) | Facilidad con la que el agua conduce corriente por sus iones disueltos. Depende de su cantidad, composición y temperatura. | µS/cm o mS/cm |
| TDS indicado por un medidor portátil | Estimación calculada a partir de la conductividad con un factor del instrumento | ppm indicados |
| Salinidad | Contenido en sales, expresado según el método y la escala. La salinidad práctica se obtiene con una relación de conductividad específica para agua marina. | g/kg o salinidad práctica, según el método |

En agua dulce diluida, **1 mg/L ≈ 1 ppm en masa** porque un litro pesa aproximadamente un kilogramo. Los ppm de un medidor TDS son una estimación en su propia escala. La relación entre TDS y conductividad depende de los iones presentes. Dos aguas con la misma conductividad pueden tener distinta masa disuelta. [USGS, conductividad específica](https://pubs.usgs.gov/tm/09/a6.3/tm9-a6_3.pdf) · [USGS, conductividad y salinidad práctica](https://nc.water.usgs.gov/reports/tm1D3/pdf/TM1D3.pdf#page=46)

## Evolución en Veril

| Fecha y hora | Muestra y condiciones | Método o instrumento | Lectura original y unidad | Cálculo o equivalencia | Fuente |
| --- | --- | --- | --- | --- | --- |
| 15/12/2026, hora no indicada | Agua desionizada UNEX-NEUTREX de garrafa antes de añadir sal | [ARKA TDSIL](arka-myaqua-in-line-tds/arka-myaqua-in-line-tds-unidad.md), con entrada y salida sumergidas en la muestra | **11 ppm de TDS** | — | Operaciones de diciembre, día 15 |
| 29/12/2026, hora no indicada | Primeras pruebas del RO/DI recién instalado | ARKA TDSIL, después de la válvula de salida del depósito DI | **0 TDS** | — | Operaciones de diciembre, día 29 |
| 30/12/2026, hora de medición no indicada | Tanda de 7,5 L de RO/DI para preparar agua salada | ARKA TDSIL, punto de medida instalado en la salida DI | **0 TDS** | — | Operaciones de diciembre, día 30 |

Los dos registros corresponden a muestras distintas. El primero es de agua de garrafa y el segundo del RO/DI recién instalado.

## Referencias para interpretar la lectura

La referencia depende del **origen y del punto de medida**:

| Muestra | Cómo se interpreta |
| --- | --- |
| Agua de red, pozo o garrafa | Compara con su propio historial y con el método y las condiciones declarados para ese suministro. Una cifra global no permite identificar qué ha cambiado en su composición. |
| Permeado de ósmosis, antes del DI | Se compara con la alimentación tomada en condiciones equivalentes para estimar el rechazo aparente de sales. Su lectura es también la carga iónica aproximada que llega a la resina. |
| Salida del DI | Se espera una lectura próxima al extremo bajo del instrumento. Una subida reproducible frente a su referencia orienta la revisión de la resina, del permeado de entrada y de la toma. |
| Agua ya mezclada con sal marina | Se controla con un método de salinidad adecuado para agua de mar. |

La primera indicación del circuito RO/DI de Veril fue **0 TDS** en la salida del depósito DI. Es la referencia inicial de ese instrumento y ese punto. Los **11 ppm** de la garrafa pertenecen a otra muestra.

## Fuentes y comportamiento

La carga disuelta del agua de partida procede de los minerales que disuelve en su recorrido, de las sales presentes en el suministro y de los tratamientos aplicados. En un acuario también cambian las concentraciones al añadir sal, reponer agua, dosificar o hacer cambios de agua. La evaporación concentra los solutos que permanecen en el sistema.

La **ósmosis inversa (RO)** separa la alimentación en **permeado**, con menor concentración de sales, y **rechazo**, que arrastra la fracción retenida. La **desionización (DI)** reduce después la carga iónica que pasó la membrana. Cuantos más iones entren en el DI, antes se consumirá su capacidad de intercambio, si el resto de condiciones es comparable. Tras un periodo de reposo puede aparecer una subida transitoria de los TDS del permeado al arrancar. Para seguir tendencias de la membrana o del DI, compara lecturas con el flujo estabilizado. [DuPont, ósmosis inversa y pretratamiento de intercambio iónico](https://www.dupont.com/water/technologies/reverse-osmosis-ro.html) · [Buckeye Hydro, TDS de arranque](https://www.buckeyehydro.com/faq/)

## Cómo se mide

### Laboratorio y medidores portátiles

- **Gravimetría.** Se filtra un volumen conocido de agua, se evapora el filtrado, se seca el residuo a **180 °C** según el método EPA 160.1 y se pesa. La masa de residuo dividida por el volumen de la muestra da el TDS en mg/L. [Bureau of Reclamation, método EPA 160.1](https://www.usbr.gov/mp/TFFIP/useful-unit-conversions.html)
- **Medidor de conductividad o TDS.** Los electrodos miden la respuesta eléctrica del agua. El valor en µS/cm es la conductividad. En modo TDS, el equipo aplica su factor de conversión a la conductividad, normalmente referida a **25 °C**. Esta estimación resulta práctica para comparar lecturas del mismo equipo y de aguas de composición similar. [USGS, conductividad específica](https://pubs.usgs.gov/tm/09/a6.3/tm9-a6_3.pdf) · [Relación entre TDS y conductividad](https://www.nss.nhs.scot/media/2050/shtm-01-02-part-d-v10-jun-2020.pdf#page=63)

### Cómo tomar una lectura comparable

1. Identifica el agua y el punto de toma. En un RO/DI, distingue **alimentación**, **permeado antes del DI** y **salida del DI**.
2. En un recipiente, usa un vaso limpio y enjuágalo con la propia muestra. Sumerge los electrodos según el manual y evita burbujas o restos de una muestra anterior. Con un medidor en línea, espera a que se estabilicen el flujo y la lectura.
3. Comprueba el modo, la escala y el factor TDS si el instrumento los muestra. Para comprobar un equipo calibrable, usa el patrón y el procedimiento que indique su fabricante. Si tienes conductividad, anótala con su unidad, temperatura o referencia de compensación.
4. Registra fecha, hora si consta, muestra, punto, instrumento, condiciones y **lectura original**. Separa cualquier cálculo del dato mostrado.

En Veril, el **ARKA myAQUA In-Line TDS Meter (TDSIL)** es el instrumento por defecto. Está instalado después de la válvula de salida del DI desde el 29/12/2026. La tabla reúne las escalas y limitaciones de los instrumentos disponibles.

Con la conductividad referida a 25 °C en µS/cm, la estimación se expresa como **TDS estimado = factor × conductividad**. Por ejemplo, **200 µS/cm** se mostrarían como **100 ppm** con factor 0,50 y **140 ppm** con factor 0,70. Son ejemplos de conversión, sin atribuir ninguno de esos factores al ARKA.

### Unidad y conversión

| Método | Uso en Veril | Unidad de lectura | Unidad de destino | Regla | Condición | Escala y resolución | Exactitud o limitación |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [ARKA myAQUA In-Line TDS Meter (TDSIL)](arka-myaqua-in-line-tds/arka-myaqua-in-line-tds.md) | Principal | ppm indicados de TDS | ppm indicados de TDS | Lectura directa | Referencia para el circuito RO/DI. Único punto, después de la válvula de salida del depósito DI. Factor de conductividad sin confirmar. | 0–999 ppm indicados de TDS | Exactitud declarada ±2 %. Base del porcentaje sin especificar en la ficha. |

## Limitaciones de la medición

- **La cifra agrupa el efecto de muchos solutos.** Una subida de TDS no permite atribuirla a nitrato, fosfato, sílice o metales. Cada sustancia requiere el método específico adecuado. Los compuestos poco ionizados y otros solutos sin carga pueden contribuir con poca o ninguna señal al medidor.
- **Un cero es una indicación del instrumento.** Significa que la lectura queda en su escalón de cero. Por sí solo no demuestra ausencia de solutos ni descarta contaminación microbiológica.
- **La escala y la temperatura importan.** Dos equipos pueden discrepar por el factor, la compensación térmica, la calibración o la resolución. Para comparar, conserva la unidad, la escala y el punto de toma. La documentación local del ARKA no confirma su factor. Sus ppm se registran tal como aparecen.
- **La escala TDS del medidor se reserva al agua de partida.** Para comprobar una mezcla salada de **35 ppt**, usa un [refractómetro o medidor de salinidad adecuado](../salinidad/salinidad.md#cómo-se-mide).

## Interpretación y respuesta

### Estimar el rechazo de la membrana

Mide la alimentación del RO y el permeado **antes de la resina**, con flujo estabilizado y el mismo medidor, escala y referencia de temperatura. Con lecturas comparables, calcula **rechazo aparente (%) = 100 × (1 − lectura del permeado ÷ lectura de la alimentación)**. Por ejemplo, **250 µS/cm** en alimentación y **5 µS/cm** en el permeado dan **98 % de reducción de conductividad**. Con ppm indicados, el resultado es una estimación porque la composición del permeado puede diferir de la alimentación. El rechazo expresa reducción de concentración. La **recuperación** expresa la fracción del caudal de entrada que sale como permeado. [DuPont, paso de sales](https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-NF-FilmTec-Manual-45-D01504-en.pdf#page=84) · [DuPont, recuperación](https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-FilmTec-Additional-Information-TechFact-45-D04931-en.pdf#page=6)

### Interpretar una desviación

- **Subida en el permeado:** revisa primero si también cambió el agua de alimentación y si las lecturas se tomaron con el mismo estado de producción. Compara el rechazo aparente antes de atribuir la variación a la membrana.
- **Subida a la salida del DI con permeado estable:** repite con flujo estabilizado. Si persiste, revisa el estado y el asentamiento del lecho.
- **Subida a la salida del DI sin datos del permeado:** una medición independiente antes de la resina permite distinguir una mayor carga de entrada de una pérdida de rendimiento del DI.
- **Cambio en agua de garrafa:** compara muestras del mismo producto y con el mismo método. Si contrastas con la conductividad declarada, conserva su unidad y temperatura de referencia.

## Fuentes

- [Bureau of Reclamation, TDS por gravimetría](https://www.usbr.gov/mp/TFFIP/useful-unit-conversions.html).
- [USGS, medición de conductividad específica](https://pubs.usgs.gov/tm/09/a6.3/tm9-a6_3.pdf).
- [DuPont, principio de la ósmosis inversa](https://www.dupont.com/water/technologies/reverse-osmosis-ro.html).
- [Operaciones de diciembre: medición del agua de garrafa y confirmación de procedencia](../../../operaciones/2026/12.md#dia-15).
- [Operaciones de octubre: compra del medidor ARKA](../../../operaciones/2026/10.md#dia-19).
- [Ficha del medidor ARKA](arka-myaqua-in-line-tds/arka-myaqua-in-line-tds.md).

## Agua de partida y ósmosis

El [circuito RO/DI de Veril](sistema-ro-di/sistema-ro-di.md) reúne el diseño, la carga de resina y la aceptación del agua.

[Aprender con Veril · Nivel 1](../../../README.md#casos-por-tema) · [Diseño de la rama DI](sistema-ro-di/sistema-ro-di.md#circuito-previsto) · [Procedimiento previsto para la resina](sistema-ro-di/sistema-ro-di.md#rellenado-y-renovación-de-la-resina)

El agua de reposición y el agua que se usa para preparar una mezcla salada comparten un punto de partida. En el diseño de Veril, la ósmosis inversa (RO) produce un agua filtrada llamada *permeado*. Una derivación anterior a la remineralización conduce parte de ese permeado a un depósito de desionización (DI). Las resinas retienen iones del agua.

El [23 de diciembre de 2026](../../../operaciones/2026/12.md#dia-23) el sistema aún estaba en montaje. Los [11 ppm de TDS del día 15](../../../operaciones/2026/12.md#dia-15) se midieron en agua desionizada UNEX-NEUTREX de garrafa. La garrafa se mantiene como muestra independiente de la serie del RO/DI.

### De la entrada a la salida

```mermaid
flowchart LR
  R[Permeado del RO] --> B[Depósito DI]
  B --> V[Válvula de salida]
  V --> D[ARKA TDSIL]
  D --> E[Tubo libre]
```

El único [medidor ARKA](arka-myaqua-in-line-tds/arka-myaqua-in-line-tds-unidad.md) está instalado después de la válvula de salida DI. Registra el agua que llega al tubo de llenado.

### ¿Qué cambio quedaría oculto mirando solo la salida?

Ejercicio del diseño anterior de tres puntos. Las tres columnas son datos ficticios en ppm, con flujo y condiciones de lectura comparables. Sirven para entender qué no puede localizarse con un único punto.

| Visita | TDS 1 · Antes de DI1 | TDS 2 · Entre etapas | TDS 3 · Salida |
| --- | ---: | ---: | ---: |
| A | 8 | 0 | 0 |
| B | 8 | 3 | 0 |
| C | 15 | 3 | 0 |

**Predice.** ¿Qué tramo investigarías al pasar de A a B? ¿Qué novedad aporta C?

<details>
<summary>Leer la serie desde la entrada</summary>

Entre A y B, el valor de entrada permanece en 8 y el intermedio aumenta. La primera etapa merece atención. Es compatible con una pérdida de capacidad de DI1, aunque conviene distinguirla de una lectura inestable o de un problema en el recorrido del agua.

En C también cambia el agua que llega desde el RO. Antes de atribuir la diferencia a la resina, interesa comparar el permeado y las condiciones de producción. Las tres visitas comparten una lectura final de cero. Ese dato aislado oculta las diferencias anteriores.

</details>

### Qué permite decidir una lectura

La [pauta de renovación por etapas](sistema-ro-di/sistema-ro-di.md#rellenado-y-renovación-de-la-resina) explica cómo se comprueba la salida y cuándo haría falta diagnosticar las etapas por separado. El [apartado de aceptación](sistema-ro-di/sistema-ro-di.md#rellenado-y-renovación-de-la-resina) distingue estabilidad de las lecturas, estanqueidad y criterio operativo. Las cifras del ejercicio no fijan umbrales de uso para Veril.

[Destino 1 · Reponer evaporación](../salinidad/salinidad.md#caso-reposicion) · [Destino 2 · Preparar agua salada](../preparacion-y-cambios/preparacion-y-control-del-agua-salada.md)
