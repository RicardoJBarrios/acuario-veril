# Fosfato

[Área y métodos](../README.md) · [Resolver el ejemplo del HI736 y compararlo con el HI774](#caso-fosforo-y-fosfato)

[Cómo se mide](#cómo-se-mide) · [Ejercicio resuelto](#interpretar-una-lectura) · [Referencias](#referencias-para-interpretar-la-lectura)

## Qué es y qué mide

El fósforo se encuentra en el agua marina en distintas formas inorgánicas y orgánicas, disueltas y particuladas. En acuariofilia, el parámetro denominado habitualmente «fosfato» se refiere principalmente al ortofosfato inorgánico disuelto que responde al método analítico utilizado. Los tests domésticos colorimétricos no miden necesariamente el fósforo total ni toda la fracción potencialmente disponible para los organismos.

Términos como «fosfato reactivo» o *soluble reactive phosphorus* (SRP) son definiciones operacionales del método. No deben interpretarse como una identificación perfecta y exclusiva de todas las especies de PO₄³⁻ presentes.

El resultado debe conservar la especie y la unidad informadas por el método. Una concentración expresada como fósforo (P) no es numéricamente equivalente a una concentración expresada como fosfato (PO₄); como aproximación estequiométrica, **PO₄ = P × 3,066** y **P = PO₄ × 0,326**.

### Qué aporta y por qué importa

El fosfato es un nutriente esencial y participa en:

- El crecimiento de algas, bacterias y otros organismos
- La síntesis de ácidos nucleicos, fosfolípidos y moléculas implicadas en la transferencia de energía celular
- El crecimiento y metabolismo de productores primarios y microorganismos
- Las relaciones de disponibilidad y posible limitación conjunta con otros nutrientes
- La adsorción y liberación desde roca y sedimento
- La calcificación, que puede verse afectada en determinadas condiciones

### Terminología y escalas

| Expresión | Qué representa |
| --- | --- |
| Fósforo total | Conjunto del fósforo presente en las fracciones disueltas y particuladas consideradas por el método analítico |
| Ortofosfato reactivo | Fracción que responde directamente al procedimiento analítico empleado sin digestión previa destinada a convertir otras formas de fósforo |
| Fósforo como P | Concentración expresada como masa de fósforo elemental |
| Fosfato como PO₄ | Concentración expresada como la especie o equivalente estequiométrico de fosfato |
| Adsorción | Retención de especies químicas sobre una superficie; no equivale necesariamente a exportación |
| Limitación | Situación en la que la disponibilidad de un recurso restringe un proceso biológico; una concentración baja no lo demuestra por sí sola |

El ortofosfato reactivo es una magnitud operacional y no representa necesariamente toda la fracción biológicamente disponible.

## Evolución en Veril

![Fosfato en Veril durante 2026. Datos en la tabla desplegable.](evolucion-fosfato.svg)

La banda aplica la [exactitud del HI736 a 25 °C](hanna-hi736/hanna-hi736.md#especificaciones) de ±(5 ppb + 5 % de la lectura de P). [Hanna](https://hannainst.de/phosphor-checker-hc-salzwasser-meerwasser-ultra-niedrig) expresa los ppb de P en µg/L. Tanto la lectura como el margen se multiplican por 3,066 y se dividen entre 1.000 para obtener mg/L de PO₄. Los intervalos de las dos lecturas del 16 y la del 23 de diciembre se solapan.

<details>
<summary>Consultar las lecturas del acuario y sus registros de origen</summary>

| Fecha de 2026 | Serie | Resultado (mg/L de PO₄) | Detalle |
| --- | --- | ---: | --- |
| [12 dic](../../../operaciones/2026/12.md#dia-12) | Hanna HI736 | 0,291 | 95 ppb de P · Veril |
| [16 dic](../../../operaciones/2026/12.md#dia-16) | Hanna HI736 | 0,092 | 30 ppb de P · 10:00 |
| [16 dic](../../../operaciones/2026/12.md#dia-16) | Hanna HI736 | 0,083 | 27 ppb de P · 21:45 |
| [23 dic](../../../operaciones/2026/12.md#dia-23) | Hanna HI736 | 0,080 | 26 ppb de P · Antes del cambio |
| [31 dic](../../../operaciones/2026/12.md#dia-31) | Hanna HI736 | 0,0368 | 12 ppb de P · antes del cambio |
| [1 ene](../../../operaciones/2027/01.md#dia-01) | Hanna HI736 | 0 calculado | 0 ppb de P · lectura inicial y dos repeticiones |

</details>

En la **mezcla de agua salada** del 16/12 a las 10:00, el HI736 indicó **16 ppb de P**, equivalentes a **0,049 ppm de PO₄** por conversión. Esta muestra es distinta de las lecturas del acuario de la tabla.

## Referencias para interpretar la lectura

Compara los valores generales de esta ficha con los [referencias químicas de Veril](../../referencias-quimicas.md#referencias-químicas).

### Niveles orientativos

Como referencia práctica, en acuariofilia de arrecife se utilizan habitualmente concentraciones del orden de **0,02–0,10 mg/L de PO₄**, aunque existen sistemas funcionales por debajo y por encima. Este intervalo no constituye una frontera toxicológica ni un objetivo universal. El rango adecuado depende de la fauna, la luz, la alimentación y la exportación.

No existe un objetivo universal de cero. Un resultado no detectable puede corresponder a una concentración inferior al límite de detección o cuantificación del método y no demuestra ausencia de fósforo ni, por sí solo, limitación biológica. También puede coexistir con consumo rápido, incorporación a biomasa, adsorción o una entrada continua que no se manifieste como acumulación en la columna de agua.

## Fuentes y comportamiento

El fosfato puede:

- Entrar con alimento, agua, roca, sedimento o materia orgánica
- Ser consumido por algas y bacterias e incorporarse a biomasa
- Adsorberse sobre superficies minerales
- Desorberse posteriormente desde roca, sustrato u otras superficies cuando cambian las condiciones
- Incorporarse a fases minerales o precipitados
- Disminuir rápidamente al usar medios adsorbentes
- Variar de forma diferente al nitrato

El fosfato adsorbido puede permanecer en el sistema y volver a la fase acuosa. Por ello, roca y sustrato pueden actuar como reservorios dinámicos y amortiguar tanto aumentos como reducciones de la concentración medida en la columna de agua.

### Mecanismos de regulación

El fosfato puede regularse reduciendo entradas, retirando materia acumulada, mediante cambios de agua, adsorción en medios específicos o asimilación biológica seguida de exportación de la biomasa correspondiente. La elección depende de la fuente y de la tendencia, no solo del valor medido.

Cuando sea necesaria una reducción significativa, conviene evitar cambios bruscos no justificados y comprobar la respuesta del sistema durante el proceso. La liberación desde roca o sedimento puede mantener el valor elevado aunque se reduzcan las entradas.

### Medidas comunicadas por el caso y límites

El autor comunica que la alimentación por sí sola no le permitió mantener
fosfato detectable. También comunica que un producto combinado de nitrógeno y
fósforo con fuente de carbono, y una presentación de fosfato particulado, no
resolvieron su problema: observó algas asociadas a partículas sobre roca y
suelo, sin una elevación estable del fosfato medido.

Como medida que sí le funcionó en su sistema, describe pequeñas aportaciones
repetidas de una fuente líquida de fosfato hasta recuperar lecturas detectables
y después una pauta de mantenimiento. El resultado se conserva como
experiencia atribuida, no como protocolo para Veril. Antes de dosificar habría
que confirmar la medición, la unidad, la causa, el volumen operativo, la carga,
el producto y la respuesta del sistema.

## Cómo se mide

- [Hanna HI736](hanna-hi736/hanna-hi736.md). Medición de fósforo, conversión a PO₄ y manual del colorímetro.
- [Reactivo HI736-25](hanna-hi736-25/hanna-hi736-25.md). Consumible del medidor recibido en préstamo.

- Test colorimétrico líquido basado en la reacción del fosfato con molibdato
- Fotómetro o colorímetro, útil para distinguir concentraciones bajas cuando el reactivo tiene resolución suficiente
- Tiras reactivas, rápidas pero poco adecuadas para rangos bajos de arrecife
- Método de laboratorio por espectrofotometría, para contrastes de mayor precisión

Registrar si el instrumento informa fósforo como P o fosfato como PO₄, además de la unidad, el rango, el límite de detección y el tiempo de reacción.

El **HI736** muestra **ppb de P** y el **HI774** muestra **ppm de PO₄**.
Para comparar los resultados en la misma unidad, consulta la
[conversión de fósforo a fosfato](hanna-hi736/hanna-hi736.md#cómo-convertir-a-fosfato).
[Comparación de métodos para fosfato](../../medicion/procedimiento.md#opciones-por-magnitud-medida)

### Unidad y conversión

| Método | Uso en Veril | Unidad de lectura | Unidad de destino | Regla | Condición | Escala y resolución | Exactitud o limitación |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Hanna HI736 Checker HC — fósforo marino de rango ultrabajo](hanna-hi736/hanna-hi736.md) | Principal | ppb de P | ppm de PO₄ | × 3,066 ÷ 1000 | Equivalencia de Hanna. Conserva los ppb de fósforo que muestra el instrumento. | 0–200 ppb de P, resolución 1 ppb de P | Exactitud declarada ±(5 ppb de P + 5 % de la lectura) a 25 °C. |

## Limitaciones de la medición

Los métodos colorimétricos dependen del reactivo, el tiempo de reacción, la limpieza del material y la resolución del instrumento. Un resultado de ortofosfato reactivo no representa necesariamente el fósforo total ni toda la fracción disponible para los organismos.

### Qué no demuestra una lectura aislada

Un fosfato bajo no significa automáticamente que el agua esté “limpia”, y uno alto no permite identificar la fuente sin observar entradas y tendencia. La relación con nitrato debe ser interpretativa, no una regla de dosificación.

## Interpretación y respuesta

Usar un test de baja escala compatible con el rango esperado, limpiar bien el material de muestreo y evitar contaminación. Registrar el resultado junto con nitrato, alimentación y cambios de agua.

La respuesta debe valorar nitrato, organismos, entradas, reservorios minerales y tendencia antes de modificar el sistema.

### Interpretación de desviaciones

#### Qué pasa si está bajo

Puede indicar poco aporte, consumo rápido, adsorción o sensibilidad insuficiente del test. Si coincide con nitrato bajo, puede señalar limitación general de nutrientes. Una reducción rápida puede modificar bruscamente la disponibilidad de nutrientes y afectar a organismos y comunidades microbianas o fotosintéticas adaptadas al estado anterior. La aparición de organismos oportunistas no puede atribuirse al fosfato bajo de forma aislada.

### Caso documentado como advertencia

En el vídeo [Acuario marino va Fatal, ¿qué importancia tiene el PO₄? Nitrato a
0!](https://www.youtube.com/watch?v=TeoZRt9Elws&t=775s), publicado por Michael
Reef Tenerife, el autor describe su experiencia en un acuario de unos 100–120
litros con peces y alimentación frecuente. Comunica un fosfato
repetidamente indetectable, deterioro por la base y detención del crecimiento
de algunos corales, además de la aparición de dinoflagelados. Esta es una
experiencia concreta del autor: no demuestra que el fosfato bajo sea la causa
única de cada síntoma ni permite trasladar sus cifras o dosis a Veril.

El valor preventivo del caso es recordar que una carga de alimento apreciable
no garantiza un fosfato medible en la columna de agua. El consumo biológico,
la adsorción, la exportación y la incorporación a partículas pueden ocultar
una entrada continua.

#### Qué pasa si está alto

Puede indicar exceso de alimentación, detritos, roca o exportación insuficiente. Una mayor disponibilidad de fosfato puede contribuir al crecimiento de organismos fotosintéticos cuando otros recursos no sean limitantes, pero una concentración elevada no permite predecir por sí sola la aparición o magnitud de un crecimiento algal.

Concentraciones elevadas de fosfato pueden modificar procesos de calcificación en determinados organismos y condiciones experimentales, pero el efecto depende de la especie, la concentración, la duración de la exposición y otras condiciones ambientales. La respuesta también debe interpretarse junto con nitrato, alcalinidad, luz y población.

### Interpretar una lectura

**¿Se puede reconstruir la pantalla a partir del resumen?**

La [síntesis anterior](../../../estado-del-sistema.md#mediciones-fechadas) expresaba el fosfato en mg/L. ¿Qué dato permite saber qué mostró el HI736 y distinguir la medición del cálculo?

<details>
<summary>Contrastar la respuesta</summary>

En el [diario del 16 de diciembre](../../../operaciones/2026/12.md#dia-16), busca la columna de Veril de las 21:45. La fila de fósforo contiene la lectura del HI736. La [conversión a ppm](#caso-fosforo-y-fosfato) da el resultado redondeado de fosfato. Que coincidan los decimales con el resumen anterior no demuestra una conversión a mg/L. El [23 de diciembre](../../../operaciones/2026/12.md#dia-23) se leyeron 26 ppb de P, equivalentes a ≈0,080 ppm de PO₄. La [comparación semanal](../../medicion/interpretar-una-serie.md#entre-los-cambios-del-16-y-el-23) conserva ambas escalas.

</details>

[Seguir la conversión del HI736](#caso-fosforo-y-fosfato) · [Comparar varias magnitudes](../../medicion/interpretar-una-serie.md)

### Otros parámetros relacionados

[Nitrato](../nitrato/nitrato.md) · [Alcalinidad](../../sistema-carbonato/alcalinidad/alcalinidad.md) · [Calcio](../../sistema-carbonato/calcio/calcio.md)

- **Nitrato:** son nutrientes relacionados; no existe una proporción rígida válida para todos los acuarios
- **Relación N:P:** las relaciones estequiométricas observadas en organismos o ambientes naturales, incluida la relación de Redfield, no constituyen por sí mismas una proporción objetivo de NO₃:PO₄ para un acuario
- **Alcalinidad y calcio:** permiten interpretar conjuntamente el contexto de calcificación, sin establecer por sí solos un efecto universal sobre el fosfato
- **Roca y sedimento:** pueden adsorber o liberar fosfato
- **Luz:** fosfato, nitrato y luz condicionan el crecimiento de algas
- **Biomasa:** algas y bacterias pueden consumirlo y ocultar una entrada continua

## Fuentes

- [Adverse effects of total phosphate load from the environment on the skeletal formation of coral juveniles](https://pubmed.ncbi.nlm.nih.gov/39693834/), estudio experimental sobre carga de fosfato y formación esquelética en juveniles de coral
- [Effects of phosphate on growth and skeletal density in Acropora muricata](https://doi.org/10.1016/j.jembe.2011.10.013), estudio experimental sobre fosfato, crecimiento y densidad esquelética
- [Randy Holmes-Farley: Phosphorus and reefs](https://www.advancedaquarist.com/2002/9/chemistry), puente entre química del fósforo y mantenimiento de arrecifes
- [ReefCalcs: parámetros ideales de arrecife](https://reefcalcs.com/guides/ideal-reef-parameters/), referencia práctica de rango y unidades en acuariofilia
- [Michael Reef Tenerife: Acuario marino va Fatal, ¿qué importancia tiene el PO₄? Nitrato a 0!](https://www.youtube.com/watch?v=TeoZRt9Elws&t=775s), experiencia atribuida sobre fosfato indetectable, síntomas, productos probados y respuesta observada; no constituye una recomendación general


## Casos prácticos

<a id="caso-fosforo-y-fosfato"></a>

### ¿Qué significa un 27 en la pantalla del Hanna?

En la [ronda del 16 de diciembre a las 21:45](../../../operaciones/2026/12.md#dia-16) se registró **27** con el **HI736**. El primer paso es escribir la unidad y qué sustancia expresa. Si solo guardas los dígitos, después será difícil distinguir el resultado original de una conversión.

| Instrumento | Magnitud en pantalla | Para expresar fosfato en ppm |
| --- | --- | --- |
| [HI736](hanna-hi736/hanna-hi736.md#cómo-convertir-a-fosfato) | Fósforo (P) en ppb | Convertir la masa de P en su equivalente de PO₄ y pasar de ppb a ppm |
| [HI774](../../medicion/procedimiento.md#alternativas-de-fosfato) | Fosfato (PO₄) en ppm | Conservar el valor mostrado |

<a id="caso-fosforo-y-fosfato-dos-operaciones-con-motivos-distintos"></a>

### Dos operaciones con motivos distintos

El factor **3,066** expresa la relación entre la masa del fosfato y la del fósforo que contiene. La división entre **1.000** cambia la escala de partes por mil millones a partes por millón.

**Calcula antes de abrir la respuesta.** ¿Qué expresa 27 ÷ 1.000? ¿Por qué aún queda otra operación?

<details>
<summary>Reconstruir el resultado</summary>

1. La lectura original es **27 ppb de P**.
2. Cambiar solo la escala da **0,027 ppm de P**. Seguimos expresando fósforo.
3. Al multiplicar por 3,066 obtenemos **0,082782 ppm de PO₄**, aproximadamente **0,083 ppm de PO₄**.

En la anotación conserva la lectura original y el equivalente redondeado. Los decimales intermedios permiten revisar el cálculo. La pantalla sigue teniendo una resolución de 1 ppb de P.

</details>

<a id="caso-fosforo-y-fosfato-una-unidad-más-significa-que-el-acuario-ha-cambiado"></a>

### ¿Una unidad más significa que el acuario ha cambiado?

Imagina una segunda lectura de 28 ppb de P. Calcula la diferencia y compárala con las [especificaciones del HI736](hanna-hi736/hanna-hi736.md#especificaciones).

<details>
<summary>Distinguir resolución y exactitud</summary>

Un paso equivale a unos **0,0031 ppm de PO₄**. La exactitud declarada a 25 °C es de ±5 ppb de P más el 5 % de la lectura. Con 27 ppb, esos términos suman 6,35 ppb. Es una especificación del fabricante y no describe por sí sola la dispersión de mediciones repetidas.

Para estudiar una tendencia, compara el procedimiento, la preparación de la cubeta, el momento del muestreo y la repetibilidad. Estas dos lecturas aisladas dejan abierta la causa de la diferencia.

</details>

**Prueba de transferencia.** Si un HI774 muestra 0,08 ppm de PO₄, el resultado que se conserva es 0,08 ppm de PO₄. Volver a multiplicar por 3,066 contaría dos veces el cambio de magnitud.

[Volver a las cartas de color](../../medicion/procedimiento.md#caso-leer-colores) · [Comparar muestras después de un cambio de agua](../../condiciones-del-agua/preparacion-y-cambios/cambios-de-agua.md#comparar-las-muestras)

### Fosfato indetectable durante la maduración

El plan de maduración indica repetir una lectura indetectable con el mismo método y registrar unidad y límite. Si se usó HI736, conserva los ppb de P y la conversión a PO₄ por separado. Revisa nitrato, alimentación, cambios de agua, adsorbentes, roca, sustrato, biomasa y tendencia. El plan evita aumentar por rutina la reducción de nutrientes o añadir carbono o fosfato preventivamente. El caso documentado en esta ficha sirve como advertencia y no establece una dosis para Veril.
