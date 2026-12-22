# Plan transversal de medición y selección de tests

Para interpretar las lecturas, consulta las [referencias químicas para la maduración de Veril](../../sistema/01_dimensiones/05_quimica.md#referencias-químicas-para-la-maduración), con los valores y el motivo de cada uno.

[Ir directamente a los métodos y tablas](../../quimica/README.md#consultar-un-parámetro) · [Practicar la lectura de tests](../../aprender/leer-colores.md)

[Rutinas](README.md) · [Métodos por magnitud](#opciones-por-magnitud-medida) · [Análisis ICP](#análisis-icp-de-laboratorio) · [Calidad de medida](#criterios-de-calidad-de-medida)

## Mediciones de la semana

La tabla resume el [calendario de mantenimiento](calendario.md#mantenimiento-semanal). Cada columna corresponde a una muestra o momento diferente. Una raya indica que esa ronda del calendario no enumera el parámetro.

| Magnitud | Acuario antes de limpiar o añadir productos | Agua del barril antes de usarla | Acuario 30–60 min después del cambio | Mitad de semana |
| --- | --- | --- | --- | --- |
| Temperatura | Sí | Comparar con el acuario | Sí | Seguimiento diario |
| Salinidad | Sí | Sí | Sí | — |
| pH | Sí | — | — | — |
| Alcalinidad | Sí | Sí | Sí | Sí |
| Nitrato y fosfato | Sí | — | Sí | — |
| Calcio y magnesio | Sí | Primeras semanas de uso de la sal y al estrenar lote | Sí | — |

El intervalo de 30–60 minutos es la previsión del calendario. Conserva la hora real de cada toma. Si quieres calcular cuánto nitrato o fosfato entró con el agua nueva, necesitas además el resultado de esa mezcla o declarar el valor supuesto. Una raya no equivale a cero. [Resolver un ejemplo de tres semanas](../../aprender/entre-cambios.md).

Para contrastar el KH de mitad de semana usa como referencia la lectura posterior al cambio. Comparar solo con la previa incluiría el efecto de la mezcla. [Separar mezcla y consumo](../../aprender/consumo-kh.md).

## Resumen de disponibilidad y compras pendientes

Esta tabla resume los métodos contemplados en el plan. «Disponible» refleja el
estado documentado en Veril; no confirma por sí solo que el método esté
contrastado. Las compras pendientes son propuestas, no pedidos realizados. El
Salifert KH/Alk recibido el 9 de octubre de 2026 está registrado en el
[registro de compra](../../operaciones/2026/10.md#dia-09);
su caducidad comunicada es **02/2031**. El [Tetra Test 7 en 1](../../conocimiento/05_productos/14_tetra-test-7-en-1/tetra-test-7-en-1.md) figura como método auxiliar. La ronda del 6 de noviembre permite [contrastar sus lecturas con Salifert](../../aprender/tests-discrepantes.md).

| Magnitud / uso | Material documentado en Veril | Opciones del plan | Cuándo hace falta |
| --- | --- | --- | --- |
| Nitrógeno amoniacal (NH₃/NH₄) | Salifert Ammonia NH₃ Profi Test; caducidad registrada **10/2027**. | Nada para la línea base actual. | Durante el ciclado y ante incidencias de biofiltración. |
| Nitrito (NO₂) | Salifert NO₂ Profi Test; caducidad registrada **06/2029**. | Nada para la línea base actual. | Durante el ciclado; después, para diagnóstico puntual. |
| Nitrato (NO₃) | Salifert Nitrate Profi Test; caducidad indicada **09/2028**. | — | Al cierre del ciclado y durante la maduración, cuando aporte contexto útil. |
| Fosfato (PO₄) | — | [Hanna HI736](../../conocimiento/05_productos/32_hanna-hi736/hanna-hi736.md) como referencia prioritaria | Durante la maduración y antes de decidir cambios de alimentación o adsorbentes. |
| Alcalinidad (KH) | Salifert KH/Alk Profi Test; caducidad **02/2031**. | Hanna HI772, aprox. **71 €** | **Antes de iniciar el ciclado**; después, según fase y consumo. |
| pH | Salifert pH Profi Test; caducidad indicada **12/2028**. | — | **Antes de iniciar el ciclado** y para investigar oscilaciones. |
| Calcio (Ca) | [Salifert Calcium Profi Test](../../quimica/calcio/salifert-calcium-profi-test.md), versión de dos reactivos. | — | Antes de introducir carga calcificadora o iniciar dosificación. |
| Magnesio (Mg) | [Salifert Magnesium Profi Test](../../quimica/magnesio/salifert-magnesium-profi-test.md), versión de dos reactivos. | — | Antes de introducir carga calcificadora o iniciar dosificación. |
| Salinidad | Refractómetro óptico D-D AQPR001. | Hanna HI98319, aprox. **100 €** | Antes, durante y después del ciclado; también al preparar o corregir agua. |
| Temperatura | Sonda `off-sns-05` (telemetría); termómetro de cristal ICA KA21 para comprobación manual ([compra comunicada el 10/10/2026](../../operaciones/2026/10.md#dia-10)). | — | Seguimiento continuo; contrastar la lectura antes de una corrección relevante. |
| PAR / PPFD | Medidor cuántico DanoPlus DP-414, según confirmación registrada. | Nada para la línea base actual. | Al [comprobar una base o revisar el mapa](06_medicion-de-luz.md). El contraste externo es opcional. |
| TDS del agua RO/DI | ARKA myAQUA In-Line TDS Meter (TDSIL), compra comunicada el 19/10/2026. | HM Digital TDS-3, aprox. **20 €**, como medidor portátil opcional | Cuando instales el RO/DI; especialmente para vigilar salida de membrana y agotamiento de la resina DI. La ficha ARKA documenta el rango y sus límites. |

### Alternativas MarineLab revisadas

Los kits MarineLab de NTLABS no están seleccionados como compra para Veril;
son alternativas que se han comparado con los métodos anteriores. El **Marine
Multi-Test** (amonio, nitrito, nitrato y pH) aparece a **54,50 €** en Acuática;
duplicaría los tests de amonio y nitrito ya disponibles. El **Reef Multi-Test**
(KH, Mg, Ca y PO₄) aparece entre **57,40 y 67,70 €** en tiendas españolas y
podría sustituir como conjunto a las compras previstas para esos cuatro
parámetros. Antes de elegir Reef hay que confirmar la unidad y la escala de su
fosfato y valorar si su lectura visual sirve para la necesidad de PO₄ bajo de
Veril. Precios consultados el **7 de octubre de 2026**, sin portes; pueden
variar y no equivalen a una compra ni a disponibilidad confirmada con ICA.
[Precio MarineLab normal en Acuática](https://acuariosyestanquesacuatica.com/densimetros-termometros-test-medicion-agua-acuario-marino/1558-ntlabs-marinelab-multitest-acuario-marino.html),
[MarineLab Reef en Lospeces](https://lospeces.es/collections/analisis-del-acuario) y
[MarineLab Reef en Acuática](https://acuariosyestanquesacuatica.com/50-densimetros-termometros-test-medicion-agua-acuario-marino).

La comparación de costes anterior a las compras del 19/10/2026 estimaba unos
**128 €** para KH, pH, NO₃, HI774, Ca y Mg. KH, pH y NO₃ ya figuran como
comprados; las tres opciones restantes (HI774, Ca y Mg) sumaban unos **101 €**
con los precios históricos orientativos. El presupuesto histórico usaba el HI774 como referencia y no incluye un precio del HI736. La comparación anterior con Reef
(57,40–67,70 € frente a cuatro análisis) ya no representa las compras restantes,
porque el KH está adquirido. Estas cifras no equiparan número de pruebas,
resolución, consumibles posteriores ni desempeño analítico.

Las cifras de compra son orientativas y se refieren al precio inicial indicado
en las tablas siguientes; reactivos, cubetas, patrones y mantenimiento de
instrumentos se consideran aparte cuando corresponda. El plan completo por
parámetro, sus criterios y límites figuran a continuación.

## Decisión de método

Veril utilizará métodos diferenciados según la fase y el parámetro. Los tests
de gotas Salifert son la base propuesta para los parámetros cuyo seguimiento
inicial requiere una titulación o una escala visual; un fotómetro no se adopta
por defecto para todos los parámetros.

Esta decisión no declara que los candidatos pendientes estén adquiridos ni que
un resultado aislado sea suficiente para corregir el agua.

## Opciones por magnitud medida

Los precios son orientativos para España, consultados el **20 de septiembre de
2026**, sin portes. Los precios Hanna son del instrumento inicial: reactivos,
cubetas, patrones, sondas o soluciones de mantenimiento se compran aparte.
Los equipos multiparámetro aparecen solo en las magnitudes que cubren.

La ronda previa al cambio del 6 de noviembre de 2026 recoge **1 mg/L de nitrato con Tetra y 50 mg/L con Salifert**. Cada lectura conserva su método. El plan mantiene la tira como orientación para pH, KH, nitrógeno y nutrientes.

Las imágenes
comunicadas el 20 de septiembre identificaron como candidatos concretos el
Salifert KH/Alk Profi Test y el Salifert pH Profi Test. El KH/Alk ya se recibió:
su caducidad comunicada es **02/2031** y la compra consta en el registro enlazado
arriba. La compra del pH se comunicó el 19/10/2026 y su caducidad indicada es
**12/2028**. Para revisar las escalas e instrucciones, consulta [KH](../../quimica/alcalinidad/salifert-carbonate-hardness-alcalinity-profi-test.md) y [pH](../../quimica/ph/salifert-ph-profi-test.md). Conserva la identificación del lote junto a la lectura cuando esté disponible.

### [Nitrógeno amoniacal (TAN)](../../quimica/amonio/amonio.md)

| Alternativa | Tipo | Cuándo | Estado / caducidad | Precio aprox. | Mejora real frente a la opción anterior |
| --- | --- | --- | --- | --- | --- |
| [Salifert Ammonia NH3 Profi Test](../../quimica/amonio/salifert-ammonia-profi-test.md) | Gotas colorimétricas | Ciclado e incidencias de biofiltración | **Disponible**; **10/2027** | ~10 € | Método de referencia inicial; mide nitrógeno amoniacal total, no NH3 libre aislado. |
| Hanna HI784 | Fotómetro marino | Solo si se necesitan tendencias muy bajas o mayor repetibilidad | Pendiente | ~80 € | Quita subjetividad visual y entrega un valor numérico. No cambia el criterio de aceptación del ciclado, por lo que no compensa ahora. |
| Hanna HI97115 Marine Master | Fotómetro multiparámetro con reactivos | Solo si se consolida un programa amplio de análisis | Pendiente | ~485 € sin IVA | Añade siete parámetros más, no mejora por sí mismo la interpretación de TAN. |

### [Nitrito (NO2)](../../quimica/nitrito/nitrito.md)

| Alternativa | Tipo | Cuándo | Estado / caducidad | Precio aprox. | Mejora real frente a la opción anterior |
| --- | --- | --- | --- | --- | --- |
| [Salifert NO2 Profi Test](../../quimica/nitrito/salifert-nitrite-profi-test.md) | Comparación de color | Ciclado; después diagnóstico puntual | **Disponible**; **06/2029** | ~8 € | Suficiente para seguir la desaparición de nitrito y comprobar cero operativo. |
| Hanna HI764 | Fotómetro marino ULR | Diagnóstico de trazas cuando exista una razón concreta | Pendiente | ~71 € | Aporta sensibilidad y lectura digital, pero no una decisión distinta al cierre del ciclado de Veril. |
| Hanna HI97115 Marine Master | Fotómetro multiparámetro con reactivos | Programa amplio de análisis | Pendiente | ~485 € sin IVA | Centraliza esta lectura con otros tests; no elimina reactivos ni la necesidad de interpretar el contexto. |

### [Nitrato (NO3)](../../quimica/nitrato/nitrato.md)

| Alternativa | Tipo | Cuándo | Estado / caducidad | Precio aprox. | Mejora real frente a la opción anterior |
| --- | --- | --- | --- | --- | --- |
| [Salifert Nitrate Profi Test](../../quimica/nitrato/salifert-nitrate-profi-test.md) | Comparación de color | Final del ciclado, maduración y control rutinario | Adquirido; caducidad indicada 09/2028 | — | Opción inicial razonable para una cadencia baja. |
| Hanna HI782 | Fotómetro marino, rango alto 0,0–75,0 ppm | Si se ajustan nutrientes o se quieren comparar series semanales | Pendiente | ~71 € | Convierte tonos en tendencias numéricas repetibles; es la mejora útil si NO3 se convierte en parámetro de ajuste frecuente. |
| Hanna HI97115 Marine Master | Fotómetro multiparámetro con reactivos | Programa amplio de análisis | Pendiente | ~485 € sin IVA | Integra los rangos bajo y alto de nitrato con otros análisis; sigue requiriendo reactivo. |

### [Fosfato (PO4)](../../quimica/fosfato/fosfato.md)

| Alternativa | Tipo | Cuándo | Estado / caducidad | Precio aprox. | Mejora real frente a la opción anterior |
| --- | --- | --- | --- | --- | --- |
| [Salifert Phosphate Profi Test](../../conocimiento/05_productos/16_salifert-phosphate/salifert-phosphate.md) | Gotas colorimétricas | Orientación inicial y comprobaciones poco frecuentes | Pendiente | ~13 € | Referencia económica, pero la lectura visual es limitada en concentraciones bajas. |
| [Hanna HI736](../../conocimiento/05_productos/32_hanna-hi736/hanna-hi736.md) | Fotómetro marino ULR, 0–200 ppb P (≈0–0,613 ppm PO₄) | Seguimiento de fosfato bajo durante la maduración | Prioritario | — | Lectura en ppb de P. Convertir a ppm de PO₄ multiplicando por 3,066 y dividiendo por 1000. |
| [Hanna HI774](../../conocimiento/05_productos/21_hanna-hi774/hanna-hi774.md) | Fotómetro marino ULR, 0,00–0,90 ppm | Maduración y control de nutrientes antes de modificar alimentación o adsorbentes | Pendiente | ~71 € | Alternativa con lectura directa en ppm de PO₄ y rango más amplio. |
| Hanna HI97115 Marine Master | Fotómetro multiparámetro con reactivos | Programa amplio de análisis | Pendiente | ~485 € sin IVA | Añade los demás análisis; para PO4 no ofrece una razón clara para sustituir a un Checker dedicado. |

### [Alcalinidad / KH](../../quimica/alcalinidad/alcalinidad.md)

| Alternativa | Tipo | Cuándo | Estado / caducidad | Precio aprox. | Mejora real frente a la opción anterior |
| --- | --- | --- | --- | --- | --- |
| [Salifert KH/Alk Profi Test](../../quimica/alcalinidad/salifert-carbonate-hardness-alcalinity-profi-test.md) | Titulación | **Antes de ciclar**, durante el ciclado y con corales | Disponible; recibido el 09/10/2026; caducidad 02/2031 | Compra comunicada en el [registro de EliteReef](../../operaciones/2026/10.md#dia-09) | Método de partida con resolución útil y coste bajo. |
| Hanna HI772 | Fotómetro marino, 0,0–20,0 dKH | Si se mide con mucha frecuencia, hay consumo o dosificación | Pendiente | ~71 € | Acelera series y mejora comparabilidad; no es necesario mientras Salifert cubra una rutina poco frecuente. |
| Hanna HI97115 Marine Master | Fotómetro multiparámetro con reactivos | Programa amplio de análisis | Pendiente | ~485 € sin IVA | Añade química de nutrientes y elementos; no sustituye la disciplina de medir antes de dosificar. |

### [pH](../../quimica/ph/ph.md)

| Alternativa | Tipo | Cuándo | Estado / caducidad | Precio aprox. | Mejora real frente a la opción anterior |
| --- | --- | --- | --- | --- | --- |
| [Salifert pH Profi Test](../../quimica/ph/salifert-ph-profi-test.md) | Gotas colorimétricas | **Antes de ciclar** e investigación de oscilaciones | Adquirido; caducidad indicada 12/2028 | — | Línea base suficiente para una comprobación puntual, con pasos aproximados de 0,2 pH. |
| Hanna HI780 | Fotómetro marino, 6,3–8,6 pH | Si se quiere eliminar la lectura visual en muestras puntuales | Pendiente | ~71 € | Da número digital, pero su resolución 0,1 y precisión declarada ±0,2 pH no cambian materialmente el uso inicial. |
| Hanna HI981520-02 | Monitor de pH, salinidad y temperatura | Seguimiento continuo que justifique calibración y mantenimiento | Pendiente | ~355 € | Aporta evolución temporal de las tres magnitudes; no mide nutrientes ni alcalinidad. |
| Hanna HI98194 | Multiparámetro con pH, ORP, CE, TDS, salinidad, OD y temperatura | Diagnóstico profesional o validación avanzada de agua | Pendiente | ~1.850 € sin IVA | Suma oxígeno disuelto y medidas electroquímicas; es sobredimensionado para Veril hoy. |
| Hanna HI97115 Marine Master | Fotómetro multiparámetro con reactivos | Programa amplio de análisis | Pendiente | ~485 € sin IVA | Agrupa pH y siete análisis químicos, pero no registra pH continuamente. |

### [Calcio (Ca)](../../quimica/calcio/calcio.md)

| Alternativa | Tipo | Cuándo | Estado / caducidad | Precio aprox. | Mejora real frente a la opción anterior |
| --- | --- | --- | --- | --- | --- |
| [Salifert Calcium Profi Test](../../quimica/calcio/salifert-calcium-profi-test.md) | Titulación | Antes de dosificar y con consumo calcificador | Kit documentado en Veril | ~15 € | Suficiente para la frecuencia baja prevista inicialmente. |
| Hanna HI758 | Fotómetro marino, 200–600 ppm | Series frecuentes o necesidad de reducir el punto final visual | Pendiente | ~71 € | Resultado numérico repetible, pero aún exige técnica cuidadosa y reactivos; retorno limitado al principio. |
| Hanna HI97115 Marine Master | Fotómetro multiparámetro con reactivos | Programa amplio de análisis | Pendiente | ~485 € sin IVA | Centraliza calcio con KH/Mg/nutrientes; no es una mejora proporcional para la cadencia inicial. |

### [Magnesio (Mg)](../../quimica/magnesio/magnesio.md)

| Alternativa | Tipo | Cuándo | Estado / caducidad | Precio aprox. | Mejora real frente a la opción anterior |
| --- | --- | --- | --- | --- | --- |
| [Salifert Magnesium Profi Test](../../quimica/magnesio/salifert-magnesium-profi-test.md) | Titulación | Antes de dosificar y con consumo calcificador sostenido | Kit documentado en Veril | ~15 € | Opción razonable porque Mg suele variar lentamente. |
| Hanna HI783 | Fotómetro marino | Si se requiere mayor cadencia o seguimiento numérico continuo | Pendiente | ~80 € | Reduce subjetividad, pero el valor práctico es pequeño mientras no haya consumo rápido. |
| Hanna HI97115 Marine Master | Fotómetro multiparámetro con reactivos | Programa amplio de análisis | Pendiente | ~485 € sin IVA | Añade siete magnitudes, sin evitar consumibles ni confirmar una desviación aislada. |

### [Salinidad](../../quimica/salinidad/salinidad.md)

| Alternativa | Tipo | Cuándo | Estado / caducidad | Precio aprox. | Mejora real frente a la opción anterior |
| --- | --- | --- | --- | --- | --- |
| D-D The Aquarium Solution AQPR001 | Refractómetro óptico para agua marina | Antes, durante y después del ciclado; al preparar o corregir agua | **Disponible**; sin caducidad de reactivo registrada | Precio histórico no registrado | Método específico disponible; requiere limpieza, estabilización térmica, cero y contraste. |
| Hanna HI98319 | Medidor digital específico de salinidad | Si se busca una lectura numérica portátil adicional | Pendiente | ~95–120 € | Evita la lectura de la línea óptica y da PSU/ppt/SG, pero su precisión declarada de SG no elimina la necesidad de contrastar el instrumento ni justifica sustituir el refractómetro disponible. |
| Milwaukee MA887 | Refractómetro digital óptico | Solo si se necesita un segundo método óptico digital | Pendiente | ~150–220 € | Digitaliza la lectura y cubre salinidad/PSU/SG; no aporta una medición continua ni una mejora proporcional sobre un refractómetro bien contrastado. |
| Hanna HI981520-02 | Monitor de pH, salinidad y temperatura | Solo si se justifica un registro continuo con mantenimiento de sondas | Pendiente | ~355 € | Añade tendencia temporal y pH/temperatura; no sustituye por sí solo una comprobación independiente. |
| Hanna HI98194 | Multiparámetro profesional | Diagnóstico avanzado; incluye CE, TDS, OD y temperatura | Pendiente | ~1.850 € sin IVA | Añade contexto físico y oxígeno disuelto, pero no KH, nitrógeno ni nutrientes. No es prioritario. |

### [Temperatura](../../quimica/temperatura/temperatura.md)

| Alternativa | Tipo | Cuándo | Estado / caducidad | Precio aprox. | Mejora real frente a la opción anterior |
| --- | --- | --- | --- | --- | --- |
| Sonda `off-sns-05` | Telemetría | Siempre; contrastar antes de una corrección química relevante | **Disponible**; sin caducidad | Precio histórico no registrado | Permite seguir la evolución, pero una lectura aislada no es prueba metrológica. |
| Hanna HI981520-02 | Monitor pH/salinidad/temperatura | Seguimiento conjunto continuo | Pendiente | ~355 € | Integra tres series que ayudan a explicar cambios; introduce calibración y mantenimiento. |
| Hanna HI98194 | Multiparámetro profesional | Diagnóstico avanzado | Pendiente | ~1.850 € sin IVA | Añade temperatura junto a OD y electroquímica; no resulta proporcionado para una única temperatura. |

### [PAR / PPFD e iluminación](../../conocimiento/01_dimensiones/04_iluminacion.md)

| Alternativa | Tipo | Cuándo | Estado / caducidad | Precio aprox. | Mejora real frente a la opción anterior |
| --- | --- | --- | --- | --- | --- |
| DanoPlus DP-414 | Medidor cuántico subacuático | Al crear o revisar el mapa de luz; antes de zonificar corales | **Disponible** según confirmación del usuario; sin reactivo ni caducidad | Precio histórico no registrado | Permite construir un mapa espacial repetible de PPFD. La unidad principal no se sumerge y la exactitud absoluta sigue pendiente de contraste. |
| Apogee MQ-510 | Medidor cuántico subacuático de referencia | Solo si es necesario validar el sesgo de la unidad DanoPlus | Pendiente | ~550–700 € | Mayor confianza para contrastar exactitud absoluta. No mide pH, salinidad ni química; tampoco sustituye un protocolo de posiciones repetibles. |

### Sistemas electrónicos con cobertura múltiple

Estas alternativas no desplazan automáticamente las opciones anteriores. Se
incluyen para decidir con qué coste y mantenimiento se compraría comodidad,
repetibilidad o telemetría, no para asumir que una marca “digital” es más
precisa en cualquier magnitud.

| Sistema | Magnitudes declaradas | Cuándo tendría sentido | Estado / precio aprox. | Mejora real y límite |
| --- | --- | --- | --- | --- |
| Seneye Reef | Temperatura, NH3 libre, pH, nivel y lecturas ópticas de luz | Aviso temprano continuo si se acepta su consumible periódico | Pendiente; ~170 € + `slide` mensual (~9 €) | Añade tendencia y alerta de NH3 libre. No sustituye los tests de NO2, NO3, PO4, KH, Ca o Mg ni un mapa de PPFD con el DanoPlus. |
| Hanna HI97115 Marine Master | pH, KH, NH3, NO2, NO3, PO4, Ca y Mg mediante reactivos | Programa manual frecuente y concentrado en un solo fotómetro | Pendiente; ~485 € sin IVA | Reduce instrumentos y subjetividad en varias lecturas, pero conserva cubetas, reactivos y preparación de cada muestra; no es una sonda continua. |
| Neptune Trident + Trident NP | KH, Ca y Mg; junto a NP, NO3 y PO4 | Solo con una estrategia de automatización basada en Apex y consumo suficiente | Pendiente; ~1.400–2.000 € incluyendo controlador y ambos analizadores, sin reactivos | Automatiza tendencias y puede detectar consumo. Requiere un Apex A2/A3, reactivos, mantenimiento y validación frente a un método independiente. |
| Focustronic Alkatronic | KH | Si KH se mide a alta cadencia y guía una dosificación | Pendiente; ~600–900 € + reactivo y tubo | Automatiza la serie de KH; no cubre Ca, Mg, nutrientes ni pH. |
| Focustronic Mastertronic Essentials | KH, Ca, Mg, NO3, PO4 y otros parámetros declarados por su configuración | Automatización avanzada que justifique coste y consumibles | Pendiente; ~1.600 € + reactivos | Reúne una rutina amplia sin Apex, pero sigue siendo un sistema con reactivos y mantenimiento; no sustituye investigar una desviación ni un ICP. |

## Análisis ICP de laboratorio

La explicación del método, sus límites y las precauciones de muestreo están en
[Análisis ICP de agua marina](../../conocimiento/06_procesos/10_analisis-icp.md).
Aquí se decide su empleo concreto en Veril. El ICP será un contraste elemental
por etapas: no reemplaza los criterios de NH3/NH4 y NO2 del ciclado ni convierte
un resultado de laboratorio en una corrección automática.

### Catálogo localizado en Elite Reef Kanarias

La siguiente es una fotografía del resultado de búsqueda `ICP` comunicada por
el usuario el **20 de septiembre de 2026**. Disponibilidad, condiciones de
envío y contenido exacto del kit deben verificarse de nuevo al comprar; los
precios son los publicados por la tienda y no incluyen implícitamente el envío
de la muestra al laboratorio.

La comparación siguiente recoge solo parámetros que el laboratorio declara de
forma concreta. «No declarado» no prueba que el analito esté ausente del
informe: significa que no se ha encontrado una especificación suficiente para
usarlo como criterio de compra. Los precios son los de Elite Reef Kanarias y
la descripción técnica procede de cada laboratorio.

| Kit localizado | Muestra de acuario / RO | Método declarado | Cobertura que importa a Veril | Ausencias o límite decisivo |
| --- | --- | --- | --- | --- |
| ATI ICP-OES Pro Analysis — 34,90 € | 3 viales de acuario + 1 de RO | ICP-OES, cromatografía iónica y titulación | Salinidad, KH, NO3, P/PO4, F, macroelementos, 18 trazas, 9 contaminantes y control RO. | No declara pH ni NO2. Las trazas quedan en límites de detección OES medios; no incorpora el barrido ultra-traza ICP-MS de ATI Ultimate. |
| Fauna Marin Reef ICP M — 2 tests, 37,00 € | 2 análisis básicos de acuario; sin muestra RO declarada | ICP-OES | 37 valores: macro/halógenos, P/PO4 total, silicio, trazas y contaminantes. | No declara salinidad, KH, NO3, NO2, pH ni RO/DI. Es composición elemental, no un análisis de nutrientes completo. |
| Fauna Marin Reef ICP L 3+1 — fuera de stock, 69,00 € | 4 análisis básicos de acuario; sin muestra RO declarada | ICP-OES | El mismo panel básico de 37 valores repetido cuatro veces. | Misma cobertura y límites que M; solo cambia la cantidad. La denominación pertenece al catálogo anterior de Fauna Marin y debe verificarse por EAN/lote al volver a estar disponible. |
| AquaForest MarinLab ICP Analysis Test Kit + ROwater2 — 45,00 € | 1 muestra de acuario + 1 de RO; 2 viales | ICP-OES | 39 valores: salinidad, KH, NO3, P/PO4, 8 macro/halógenos, 26 trazas/contaminantes y RO. | No declara pH, NO2, cloruro, fluoruro ni carbono orgánico. |
| Modern Reef ICP Reef Water Analysis Pro Dúo — 42,00 € | El título de Elite comunica 1 Reef Pro + 1 RO/DI Pro | ICP-OES, cromatografía iónica y otros métodos no detallados | Salinidad, KH, NO3, P/PO4, F, Cl, elementos principales, trazas y contaminantes; añade MRNU y PARL declarados por Modern Reef. | No declara pH, NO2 ni carbono orgánico. Afirma 52 parámetros, pero su listado público nombra 48: quedan 4 sin identificar. El alcance de la muestra RO/DI no está detallado por Modern Reef en la fuente recuperada. |

### Valores declarados por cada análisis

#### ATI ICP-OES Pro Analysis

ATI declara cuatro viales: **tres de agua del acuario y uno de RO**. Combina
ICP-OES, cromatografía iónica y titulación. Los valores declarados son:

- Salinidad.
- KH o alcalinidad, por titulación.
- Nitrato y fluoruro, por cromatografía iónica.
- Fósforo/fosfato, por ICP-OES.
- Elementos principales: sodio, calcio, cloruro, magnesio, azufre, potasio,
  bromo, estroncio y boro.
- Trazas OES: arsénico, bario, berilio, cromo, cobalto, hierro, yodo, cobre,
  litio, manganeso, molibdeno, níquel, selenio, plata, silicio, vanadio, zinc y
  estaño.
- Contaminantes OES: aluminio, antimonio, bismuto, cadmio, lantano, talio,
  titanio, wolframio y mercurio.
- Análisis ICP-OES del agua de RO.

No declara pH, nitrito, carbono orgánico total/disuelto, oxígeno, amonio ni las
trazas ultra-bajas que ATI reserva para Ultimate MS. Es el único kit disponible
en Elite que declara explícitamente métodos distintos para KH y NO3 y que
explica su protocolo de tres viales del acuario más uno de RO.

#### Fauna Marin Reef ICP básico: M y L

La documentación de Fauna Marin correspondiente a la nomenclatura que aparece
en Elite identifica **M como dos análisis** y **L 3+1 como cuatro análisis**.
Ambos son repeticiones del mismo **Reef ICP básico**, no el paquete *Reef ICP
Total*. Declara 37 valores:

- Macroelementos y halógenos: sodio, azufre, potasio, boro, magnesio, calcio,
  estroncio, yodo y bromo.
- Nutrientes/minerales: fósforo, fosfato total calculado y silicio.
- Trazas relevantes: zinc, vanadio, cobre, níquel, manganeso, molibdeno,
  hierro, cromo y cobalto.
- Otras trazas y contaminantes: litio, bario, aluminio, antimonio, estaño,
  berilio, selenio, plata, wolframio, lantano, titanio, circonio, arsénico,
  cadmio, mercurio y plomo.

No se debe confundir con **Fauna Marin Reef ICP Total**, que el laboratorio
presenta como un análisis diferente de más de 90 valores, con conductividad,
densidad, salinidad, pH, KH, CO2, nitrito, nitrato, fosfato orto y otros. Ese
producto no aparece en la búsqueda de Elite Reef Kanarias y no se presupone
incluido en M ni L. Las muestras RO/DI tampoco están declaradas para los sets
básicos M/L.

#### AquaForest ICP Test 2, vendido por Elite como MarinLab + ROwater2

AquaForest declara **dos viales, uno de acuario y otro de RO**, un código y
una envoltura de envío. El panel declarado contiene 39 valores:

- Salinidad, KH y NO3.
- Fósforo y PO4.
- Elementos mayoritarios/halógenos: sodio, calcio, magnesio, potasio, bromo,
  boro, estroncio y azufre.
- Trazas y contaminantes: litio, silicio, yodo, bario, molibdeno, níquel,
  manganeso, berilio, cromo, cobalto, hierro, vanadio, zinc, mercurio, selenio,
  cadmio, estaño, antimonio, arsénico, aluminio, plomo, titanio, cobre,
  lantano, escandio y wolframio.

No declara pH, nitrito, amonio, carbono orgánico, cloruro ni fluoruro. La ficha
enumera los 39 resultados del análisis, pero no separa qué analitos se
informan en la muestra de RO; se comprobará el informe/instrucción vigente
antes de basar una decisión en esa cobertura concreta.

#### Comparación y selección: Aquaforest ICP Test 2 y [TRITON ICP-OES](../../conocimiento/05_productos/22_triton-icp-oes/triton-icp-oes.md)

<a id="eleccion-del-laboratorio"></a>

**Estado de la elección.** La comparación original atribuye al propietario la elección de TRITON ICP-OES para los tres hitos tras revisar un caso de Tenerife y comentarios sobre el envío de agua RO. En ese mismo plan, el [calendario por etapas](#calendario-adoptado-por-etapas) y la [ficha de TRITON](../../conocimiento/05_productos/22_triton-icp-oes/triton-icp-oes.md#encaje-en-veril) dejan abierta la elección para cada hito. Se conserva esa discrepancia. La comparación documenta los motivos para considerar TRITON sin dar por cerrado el laboratorio de cada muestra.

La adquisición del análisis, la viabilidad del envío desde Veril y la admisión de una muestra RO son cuestiones separadas. Un análisis por sí solo tampoco implica adoptar el método de mantenimiento TRITON ni sus pautas de suplementación.

Aquaforest Test 2 declara un vial de acuario, otro de RO, KH y NO3. Cuando se realizó la comparación, la sal de referencia era Aquaforest Reef Salt. Para las próximas preparaciones se eligió [Tropic Marin Pro-Reef](../../cambios-de-agua.md#referencias-para-cambios-de-agua). La experiencia local y los comentarios revisados
se citaron a favor de TRITON, independiente del fabricante de la
sal. Esa independencia evita que el mismo fabricante de la sal analice su
propio producto, pero **no demuestra por sí sola mayor exactitud ni neutralidad
comercial**: TRITON también vende suplementos y da recomendaciones de sus
productos. No se ha encontrado aquí una comparación interlaboratorio
independiente que cuantifique qué laboratorio representa mejor el valor real.

| Criterio | Aquaforest ICP Test 2 | TRITON ICP-OES |
| --- | --- | --- |
| Método declarado | ICP-OES | ICP-OES |
| Muestras anunciadas | Dos viales: agua marina del acuario y agua RO | La tienda europea anuncia dos viales; la página general actual de TRITON describe tres. Confirmar la presentación regional antes de comprar. |
| Panel útil para Veril | Declara 39 parámetros: elementos, fósforo/fosfato y, además, salinidad, KH y NO3 | La tienda europea enumera elementos, salinidad, P y PO4; no declara KH ni NO3 en la lista del producto. Incluye cloruro y fluoruro. |
| Agua RO/DI | El Test 2 se anuncia expresamente para agua marina y RO. La página no aclara si cada parámetro del panel se informa para ambos viales; comprobarlo en las instrucciones o en un informe de muestra vigente. | Dos comentarios del vídeo de Michael Reef Tenerife afirman que enviaron o que se puede enviar agua de ósmosis, uno aconseja declararla sin sal y registrarla como acuario aparte. Las páginas oficiales consultadas describen agua de acuario, pero no publican ese procedimiento RO. Confirmar si la aceptan, cómo registrarla y si requiere otro vial/código. |
| Informe | Resultados en la plataforma y estrategia de suplementación sugerida con productos Aquaforest. Es una recomendación del proveedor, no una pauta adoptada automáticamente por Veril. | Informe con rangos, seguimiento de tendencias y recomendaciones personalizadas por tipo de acuario; TRITON afirma compararlo con su base de más de 500.000 análisis. Es una prestación declarada por el proveedor, no una validación independiente de exactitud. |
| Precio de referencia | 29,90 € de precio recomendado | 34,99 € en la tienda europea consultada |

Los precios son referencias oficiales consultadas el **27 de septiembre de
2026**. No incluyen necesariamente transporte, devolución, recargos ni
condiciones aduaneras para Canarias. A precio de catálogo, tres unidades del
Test 2 serían 89,70 €, frente a 104,97 € para tres TRITON, antes de esos costes.
Esta multiplicación no es un presupuesto de compra. TRITON indica que el porte
de devolución prepagado depende de la región; una experiencia enviada desde
Tenerife no confirma las condiciones actuales para cada futuro kit.

Las cifras de cobertura requieren cautela: Aquaforest comercializa hoy el Test
2 como análisis de 39 parámetros, mientras que su guía de producto de 2024
hablaba de 38 parámetros más salinidad y KH. TRITON anuncia 45 parámetros en
su página general, 41+ en preguntas frecuentes y la tienda europea enumera 39
resultados. Sus fuentes públicas también difieren en el número de viales y en
si la alcalinidad aparece incluida. La ficha europea enumera salinidad, P y
PO4, pero no KH ni NO3; la FAQ inglesa actual menciona alcalinidad y no
describe el método. Por tanto, para Veril el KH seguirá midiéndose con el
método doméstico y no se contará TRITON como sustituto de KH o NO3 hasta que el
informe específico del kit confirme alcance y método. Las cifras de panel no
prueban por sí solas una diferencia de calidad.

**Experiencia local revisada:** en el vídeo *Acuario marino, Triton ICP,
Fluor o Potasio o quizás Iodine. Qué pasa en mi acuario. Acropora muerto*,
publicado el 14 de marzo de 2026 por el canal Michael Reef Tenerife, el autor
enseña un informe TRITON, dice que tardó aproximadamente **13 días** y comenta
varios resultados. No desglosa el plazo entre preparación, tránsito de ida,
análisis y retorno, así que sirve como precedente de una experiencia completa,
no como plazo garantizado ni prueba de que todas las expediciones actuales
desde Tenerife sean viables. En el mismo vídeo atribuye tentativamente el
crecimiento/coloración a un déficit de fluoruro; varios comentarios cuestionan
esa causa y apuntan a biología, estabilidad u otros parámetros. Ese diagnóstico
no se adopta para Veril.

Se recuperaron **21 comentarios visibles** durante la revisión. Dos usuarios
afirman que TRITON acepta agua de ósmosis; uno aconseja etiquetarla como RO sin
sal y crear un perfil separado. Es evidencia comunitaria útil para formular la
consulta al laboratorio, no una instrucción oficial ni una validación analítica
del procedimiento. El vídeo y sus comentarios no permiten concluir qué
proporción de referentes de acuariofilia usa TRITON ni medir la popularidad
relativa de los laboratorios.

**Encaje con el calendario de Veril:** ICP-01, ICP-02 e ICP-03 son hitos
previstos, pero el laboratorio no queda seleccionado de antemano. Cuando se
aproxime cada hito se elegirá el análisis más adecuado a la pregunta, el panel y
método disponibles, la logística y el coste. Mantener la misma familia de
análisis puede facilitar la comparación de tendencias, pero no se impondrá si
deja de ser la opción más adecuada. La primera muestra responderá a la línea
base del acuario. Si se acepta analizar RO/DI, se considerará enviarla como
muestra/perfil separado solo después de confirmar por escrito el procedimiento,
el código, el coste y el alcance de resultados. Para interpretar la relación entre laboratorio y proveedor de sal, identifica el producto utilizado en la muestra concreta.

Ninguno sustituye los tests de rutina ni los criterios de ciclado: ICP-01 no
demuestra capacidad nitrificante; KH y NO3 se seguirán según los procedimientos
de Veril; ni un valor aislado ni la recomendación comercial de dosificación
justifican corregir el agua sin revisar método, límites, tendencia y fuente
plausible.

#### Modern Reef Reef Water Analysis Pro Dúo

Elite describe el dúo como una muestra **Reef Pro** y otra **RO/DI Pro**.
Modern Reef declara usar ICP-OES, cromatografía iónica y otros métodos de
laboratorio; afirma 52 parámetros en la muestra Reef Pro, pero el listado
público recuperado nombra 48. Esos 48 son:

- Salinidad (PSU), KH, claridad del agua MRNU y pérdida de PAR (PARL).
- Calcio, cloruro, boro, bromo, potasio, magnesio, fluoruro, sodio, azufre y
  estroncio.
- Bario, cobalto, cromo, cobre, hierro, yodo, litio, manganeso, molibdeno,
  níquel, selenio, vanadio y zinc.
- Nitrato, fósforo, fosfato y silicio.
- Aluminio, arsénico, plata, berilio, bismuto, lantano, indio, niobio, plomo,
  antimonio, escandio, estaño, telurio, titanio, talio, wolframio y circonio.

No declara pH, nitrito, amonio, CO2, oxígeno ni carbono orgánico. La diferencia
entre los 52 anunciados y los 48 enumerados, y el panel específico de RO/DI,
permanecen **pendientes de confirmación escrita del laboratorio o del kit**.

#### TRITON N-DOC: complemento, no ICP

El `TEST N-DOC` de Elite cuesta 25,00 € y no compite con los anteriores como
un ICP. TRITON declara tres resultados: **TIC** (carbono inorgánico total),
**TOC** (carbono orgánico total) y **TNb** (nitrógeno total ligado). A partir
de TIC interpreta alcalinidad real; TNb agrupa especies de nitrógeno y no
separa NH3/NH4, NO2 o NO3. No aporta el panel elemental, Ca/Mg/trazas o
contaminantes de un ICP.

Para Veril solo tendría sentido como diagnóstico complementario de carga
orgánica/nitrógeno cuando exista una razón concreta —por ejemplo, una
incoherencia entre nutrientes, biofilm y respuesta del sistema—, no al final
de cada fase de forma rutinaria.

Los productos CORE7, ATI Essentials y suplementos Triton son métodos de
aporte: tampoco son análisis de laboratorio ni justifican dosificar sin un
diagnóstico.

### Calendario adoptado por etapas

El [calendario de mantenimiento](README.md#calendario-de-consulta) incluye un ICP-OES semestral. Los hitos de esta tabla describen preguntas ligadas a la evolución del acuario. Si coinciden, comprueba qué preguntas permite responder la misma muestra según su fecha, origen y panel. La coincidencia de previsiones no documenta dos análisis realizados.

| Hito | Acción ICP prevista | Pregunta que responde | No decide por sí solo |
| --- | --- | --- | --- |
| Cierre del ciclado sin peces | Tomar **ICP-01** de acuario; añadir muestra RO/DI si la variante seleccionada la incluye. | Línea base elemental y posible contaminación del agua de aporte antes de aumentar complejidad. | La capacidad nitrificante: esta queda cerrada únicamente por las dos cargas de NH3/NH4 y NO2. |
| Cierre de la maduración inicial, antes de una primera carga calcificadora o de dosificación | Tomar **ICP-02**; elegir el laboratorio cuando se aproxime el hito. Si continúa siendo adecuado, mantener la familia de análisis de ICP-01; añadir RO/DI solo si procede y está admitido. | Evolución de elementos, contaminantes y agua de aporte tras la sucesión inicial. | Que el sistema sea apto para cualquier especie o que haya que corregir un elemento aislado. |
| Cambio a operación con consumo calcificador o cambio relevante de sal, aporte o dosificación | Tomar **ICP-03** antes de empezar la pauta y repetir solo después de un periodo estable o ante una incidencia razonada. | Línea base para atribuir consumos y contrastar Ca/Mg/trazas. | La dosis diaria: KH y los tests de rutina siguen guiando el ajuste. |
| Incidencia compatible con contaminación o desviación de elementos | Solicitar una muestra dirigida, tras verificar primero las medidas domésticas. | Si existe una señal elemental que justifique investigar fuente y confirmar. | Una causa única o una intervención inmediata sin revisar muestra y contexto. |

La [comparación de TRITON y Aquaforest](#eleccion-del-laboratorio) explica la discrepancia sobre la selección de laboratorio. El plan recoge TRITON como pendiente de adquisición y prueba. Antes de cada hito se valorarán las
opciones disponibles y se confirmarán el vendedor, el coste total, el porte de
devolución desde Canarias, el número de viales y códigos, el plazo realista y
el panel del informe. La posibilidad de enviar RO se tratará como pendiente
hasta recibir confirmación del laboratorio o distribuidor. Mantener laboratorio
y método facilitaría comparar tendencias; cambiar de laboratorio o método no
invalida una muestra, pero limita su comparación directa.

### Procedimiento recurrente de ICP

1. Abrir una operación antes de tomar la muestra y anotar el hito, kit, código,
   laboratorio, fecha, salinidad, temperatura, pH, KH, NO3 y PO4.
2. Anotar cambios de agua, lote de sal, aditivos, alimentación, limpieza,
   metales/equipos y cualquier incidencia reciente. No se programa una
   corrección solo para “mejorar” la muestra.
3. Tomar, etiquetar, activar y enviar la muestra según las instrucciones del
   kit seleccionado. Si incluye RO/DI, registrar además los TDS disponibles y
   su punto de toma.
4. Archivar el informe original y transcribir a la operación solo los valores,
   unidades, método declarado, límites y recomendaciones que sean relevantes.
5. Clasificar cada desviación como confirmada, pendiente de confirmar o no
   accionable. Antes de corregir, repetir una lectura doméstica relevante y
   buscar una fuente plausible.
6. Si se interviene, documentar producto, lote, cálculo, ritmo y criterio de
   seguimiento; una nueva muestra se decidirá por la estabilidad posterior, no
   por una fecha arbitraria.

## Orden de adquisición

La lista recoge la prioridad del plan inicial. Para identificar los métodos documentados, consulta el [resumen de disponibilidad](#resumen-de-disponibilidad-y-compras-pendientes).

1. **KH/Alk Salifert:** disponible; debe medirse en la línea base antes del ciclado.
2. **pH Salifert:** compra comunicada el 19/10/2026; el plan contempla una lectura de línea base antes del ciclado.
3. **NO₃ Salifert.** Disponible para el cierre del ciclado y la maduración.
4. **Hanna HI736:** referencia prioritaria para fosfato bajo. El HI774 queda como alternativa de lectura directa.
5. **Ca y Mg Salifert.** Kits documentados en Veril. La planificación inicial los situaba antes de introducir carga calcificadora o dosificar.
6. Los demás Hanna solo se reconsiderarán si aumenta la frecuencia de medida o aparece una necesidad de diagnóstico concreta.

## Aplicación por fases

### Línea base y ciclado

El plan de arranque incluyó salinidad, temperatura, pH, alcalinidad, nitrógeno amoniacal y nitrito. Nitrato y fosfato aportaban contexto. El [ciclado se cerró el 18 de noviembre de 2026](../ciclado/README.md). Para estudiar qué se midió y con qué método en cada ronda, consulta la [tabla de seguimiento](../ciclado/README.md#seguimiento-y-resumen-de-mediciones).

### Maduración

La [configuración química](../../sistema/01_dimensiones/05_quimica.md#referencias-químicas-para-la-maduración) recoge bandas orientativas de **5–25 mg/L de NO₃** y **0,03–0,10 mg/L de PO₄**. Compara ambas series con la carga, los aportes, las limpiezas y los cambios de agua. Las bandas ayudan a interpretar tendencias y no activan correcciones automáticas.

### Carga calcificadora

KH mantiene prioridad. Calcio y magnesio se medirán antes de iniciar una
dosificación o cuando se observe un consumo que justifique su seguimiento.

## Criterios de calidad de medida

- Mantener método, unidad, procedimiento, iluminación y hora comparables cuando sea posible.
- Registrar fecha, hora, lote, caducidad y cualquier intervención previa relevante.
- Repetir una lectura inesperada antes de corregir la química.
- No comparar directamente escalas de marcas distintas sin conservar su unidad y método.
- Para pH electrónico futuro, exigir calibración, solución de conservación y una rutina de verificación antes de sustituir el método de gotas.

## Fuentes

- [Lista de precios Hanna Instruments España 2026](https://www.hannainst.es/img/cms/2025/Blog/Lista_de_precios_HANNA_Instruments_2026.pdf): modelos y precios de referencia de los Checkers marinos.
- [Hanna HI780, especificaciones de pH marino](https://www.hannainst.es/productos/5946-checker-ph-para-agua-marina-63-a-86-ph.html)
- [Hanna HI98194, multiparámetro portátil](https://www.hannainst.es/parametros/4646-multiparametrico-portatil-ph-mv-orp-ce-tds-resistividad-salinidad-od-y-temperatura.html)
- [Hanna HI97115, Marine Master multiparámetro](https://hanna.pt/produto/hi97115)
- [Hanna HI98319, medidor digital de salinidad](https://hannainst.com/marine-salinity-tester-hi98319.html)
- [Milwaukee MA887, refractómetro digital de salinidad](https://milwaukeeinstruments.eu/digital-salinity-retractometer)
- [Seneye Reef](https://www.seneye.com/store/seneye-reef.html): magnitudes declaradas y consumible asociado.
- [Neptune Trident](https://www.neptunesystems.com/trident/) y [Trident NP](https://www.neptunesystems.com/trident/): cobertura declarada y requisito de Apex.
- [Focustronic Alkatronic](https://aquariumcoenen.nl/webwinkel/techniek/dosering/focustronic-alkatronic/) y [Mastertronic Essentials](https://marineaquatics.co.uk/shop/dosing-pumps-equipment/alktronic-dosetronic/mastertronic-essentials-automated-water-testing-unit/): alcance y precio orientativo de automatización.
- [Precios y presentaciones Salifert en comercio español](https://barcelonareef.com/es/210-salifert)
- [Búsqueda `ICP` de Elite Reef Kanarias](https://www.elitereefkanarias.es/busqueda?controller=search&s=ICP&stsb_search_form_submit=): catálogo y precios observados el 20 de septiembre de 2026.
- [ATI ICP-OES Pro Analysis](https://shop.atiaquaristik.com/en/icp-lab-analysis-pro-eu-non-eu/3000011EU/): alcance declarado y toma de muestra.
- [Fauna Marin Reef ICP](https://www.faunamarin.de/reef-icp/): alcance declarado de la variante básica.
- [Sets Fauna Marin Reef ICP (catálogo 2022)](https://www.faunamarin.de/FM_Katalog_22_web_180522.pdf): correspondencia de los formatos M (2) y L (3+1) de la nomenclatura de Elite.
- [Fauna Marin Reef ICP Total](https://www.faunamarin.de/en/reef-icp-test-total/): panel distinto de más de 90 valores; se incluye para evitar confundirlo con el Reef ICP básico.
- [AquaForest Lab ICP Test 2](https://aquaforestlab.com/product/icp-test-2): panel, contenido del kit y protocolo de muestreo acuario/RO.
- [Manual de TRITON ICP-OES](https://www.triton-lab.de/fileadmin/user_upload/support-uploads/Manuals/Manual_ICP_EN.pdf), panel de elementos y toma de muestras.
- [TRITON ICP testing](https://www.triton.de/en/icp-testing): panel general, tipo de informe y prestaciones declaradas por el laboratorio.
- [TRITON FAQ sobre envío, plazos y uso opcional del ICP](https://www.triton.de/en/faq): devolución prepagada según región, resultados tras recepción y confirmación de que el ICP se puede usar sin adoptar el método completo.
- [TRITON: límites de detección y calibración ICP, versión 1.1](https://www.triton-lab.de/fileadmin/triton-lab/triton_lod.pdf): límites declarados, calibración y representación de valores bajo/sobre LOD.
- [Michael Reef Tenerife: experiencia con TRITON ICP](https://www.youtube.com/watch?v=r9trBAU4ei0&t=263s), publicado el 14 de marzo de 2026; vídeo y comentarios revisados el 27 de septiembre de 2026.
- [Guía de productos Aquaforest 2024](https://aquaforest.eu/wp-content/uploads/2024/09/AF_Products-Guide_EN_WEB_241120.pdf): nomenclatura y recuento histórico del panel ICP.
- Modern Reef comercializaba el análisis Pro Duo. La [ficha de ICP Flex Duo](https://www.modernreefusa.com/shop/icp-ic-reef-lab-water-analysis/icp-flex-duo-1-set-1-icp-reef-water-icp-flex-1-ro-di-water-analysis-pro/) permite comparar el análisis de agua de arrecife y de ósmosis en otra presentación. Los paneles pueden diferir.
- [TRITON N-DOC](https://www.triton.de/en/n-doc): alcance declarado de TIC, TOC y TNb, complementario del ICP.
- [Análisis ICP de agua marina](../../conocimiento/06_procesos/10_analisis-icp.md): método, límites e interpretación.
- [DanoPlus DP-414](../../conocimiento/04_hardware/danoplus-dp-414/danoplus-dp-414.md)
- [Refractómetro D-D AQPR001](../../conocimiento/05_productos/06_dd-aquarium-solution-aqpr001/dd-aquarium-solution-aqpr001.md)
- [Salifert KH/Alkalinity Profi Test: rango, procedimiento y uso marino](https://www.shop-meeresaquaristik.de/Water-tests/Salifert/Salifert-Profi-Test-Carbonate-Alkalinity::489.html?language=en)
- [Instrucciones de Salifert pH Profi Test](https://www.shop-meeresaquaristik.de/downloads/1348_1_anleitung-f%C3%BCr-den-salifert-ph-profi-test.pdf)
- [Plan de ciclado](../ciclado/01_plan.md)
- [Runbook de ciclado](../ciclado/02_runbook.md)
