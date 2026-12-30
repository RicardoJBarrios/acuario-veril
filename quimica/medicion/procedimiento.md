# Plan transversal de medición y selección de tests

Para interpretar las lecturas, consulta las [referencias químicas](../referencias-quimicas.md#referencias-químicas), con los valores y el motivo de cada uno.

[Ir directamente a los métodos y tablas](../README.md#consultar-un-parámetro) · [Practicar la lectura de tests](#caso-leer-colores)

[Rutinas](../../sistema/mantenimiento.md) · [Métodos por magnitud](#opciones-por-magnitud-medida) · [Análisis ICP](#análisis-icp-de-laboratorio) · [Calidad de medida](#criterios-de-calidad-de-medida)

## Objetivo y alcance

El plan reúne qué medir en cada fase y tipo de muestra, con qué instrumento y qué evidencia conservar para comparar resultados.

## Material y condiciones previas

### Resumen de disponibilidad y compras pendientes

Esta tabla resume los métodos contemplados en el plan. «Disponible» refleja el
estado documentado en Veril; no confirma por sí solo que el método esté
contrastado. Las compras pendientes son propuestas, no pedidos realizados. El
Salifert KH/Alk recibido el 9 de octubre de 2026 está registrado en el
[registro de compra](../../operaciones/2026/10.md#dia-09);
su caducidad comunicada es **02/2031**. El [Tetra Test 7 en 1](tetra-test-7-en-1/tetra-test-7-en-1.md) figura como método auxiliar. La ronda del 6 de noviembre permite [contrastar sus lecturas con Salifert](interpretar-una-serie.md#caso-tests-discrepantes).

| Magnitud / uso | Material documentado en Veril | Opciones del plan | Cuándo hace falta |
| --- | --- | --- | --- |
| Amoníaco total (NH₃ + NH₄⁺) | Salifert Ammonia NH₃ Profi Test; caducidad registrada **10/2027**. | Nada para la línea base actual. | Durante el ciclado y ante incidencias de biofiltración. |
| Nitrito (NO₂) | Salifert NO₂ Profi Test; caducidad registrada **06/2029**. | Nada para la línea base actual. | Durante el ciclado; después, para diagnóstico puntual. |
| Nitrato (NO₃) | Salifert Nitrate Profi Test; caducidad indicada **09/2028**. | — | Al cierre del ciclado y durante la maduración, cuando aporte contexto útil. |
| Fosfato (PO₄) | Hanna HI736 recibido en préstamo y reactivo HI736-25 comprado el 07/12/2026. | Hanna HI736 como referencia prioritaria | Durante la maduración y antes de decidir cambios de alimentación o adsorbentes. |
| Alcalinidad (KH) | Salifert KH/Alk Profi Test; caducidad **02/2031**. | Hanna HI772, aprox. **71 €** | **Antes de iniciar el ciclado**; después, según fase y consumo. |
| pH | Salifert pH Profi Test; caducidad indicada **12/2028**. | — | **Antes de iniciar el ciclado** y para investigar oscilaciones. |
| Calcio (Ca) | [Salifert Calcium Profi Test](../sistema-carbonato/calcio/salifert-calcium-profi-test/salifert-calcium-profi-test.md), versión de dos reactivos. | — | Antes de introducir carga calcificadora o iniciar dosificación. |
| Magnesio (Mg) | [Salifert Magnesium Profi Test](../sistema-carbonato/magnesio/salifert-magnesium-profi-test/salifert-magnesium-profi-test.md), versión de dos reactivos. | — | Antes de introducir carga calcificadora o iniciar dosificación. |
| Salinidad | Refractómetro óptico D-D AQPR001. | Hanna HI98319, aprox. **100 €** | Antes, durante y después del ciclado; también al preparar o corregir agua. |
| Temperatura | Sonda `off-sns-05` (telemetría); termómetro de cristal ICA KA21 para comprobación manual ([compra comunicada el 10/10/2026](../../operaciones/2026/10.md#dia-10)). | — | Seguimiento continuo; contrastar la lectura antes de una corrección relevante. |
| Oxígeno disuelto | [Sin serie documentada](../condiciones-del-agua/oxigeno/oxigeno.md#evolución-en-veril) | Registrar método y condiciones de saturación | Para evaluar directamente la disponibilidad de oxígeno. |
| PAR / PPFD | Medidor cuántico [DanoPlus DP-414](../../sistema/iluminacion/danoplus-dp-414.md), según confirmación registrada. | Nada para la línea base actual. | Al [comprobar una base o revisar el mapa](../../sistema/iluminacion/procedimiento-de-medicion.md). El contraste externo es opcional. |
| [TDS del agua RO/DI](../condiciones-del-agua/tds/tds.md) | [ARKA myAQUA In-Line TDS Meter (TDSIL)](../condiciones-del-agua/tds/arka-myaqua-in-line-tds/arka-myaqua-in-line-tds.md), compra comunicada el 19/10/2026. | HM Digital TDS-3, aprox. **20 €**, como medidor portátil opcional | Cuando instales el RO/DI; especialmente para vigilar salida de membrana y agotamiento de la resina DI. La ficha ARKA documenta el rango y sus límites. |

#### Alternativas MarineLab revisadas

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

### Opciones por magnitud medida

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
**12/2028**. Para revisar las escalas e instrucciones, consulta [KH](../sistema-carbonato/alcalinidad/salifert-carbonate-hardness-alcalinity-profi-test/salifert-carbonate-hardness-alcalinity-profi-test.md) y [pH](../sistema-carbonato/ph/salifert-ph-profi-test/salifert-ph-profi-test.md). Conserva la identificación del lote junto a la lectura cuando esté disponible.

#### [Amoníaco total y escalas de nitrógeno](../nutrientes-y-ciclo-del-nitrogeno/amonio/amonio.md)

| Alternativa | Tipo | Cuándo | Estado / caducidad | Precio aprox. | Mejora real frente a la opción anterior |
| --- | --- | --- | --- | --- | --- |
| [Salifert Ammonia NH3 Profi Test](../nutrientes-y-ciclo-del-nitrogeno/amonio/salifert-ammonia-profi-test/salifert-ammonia-profi-test.md) | Gotas colorimétricas | Ciclado e incidencias de biofiltración | **Disponible**; **10/2027** | ~10 € | La carta indica mg/L de NH₃ + NH₄⁺. Conserva esa escala y distingue los informes [expresados como N](https://www.epa.gov/caddis/nutrients). |
| Hanna HI784 | Fotómetro marino | Solo si se necesitan tendencias muy bajas o mayor repetibilidad | Pendiente | ~80 € | Quita subjetividad visual y entrega un valor numérico. No cambia el criterio de aceptación del ciclado, por lo que no compensa ahora. |
| Hanna HI97115 Marine Master | Fotómetro multiparámetro con reactivos | Solo si se consolida un programa amplio de análisis | Pendiente | ~485 € sin IVA | Añade siete parámetros más, no mejora por sí mismo la interpretación de TAN. |

#### [Nitrito (NO2)](../nutrientes-y-ciclo-del-nitrogeno/nitrito/nitrito.md)

| Alternativa | Tipo | Cuándo | Estado / caducidad | Precio aprox. | Mejora real frente a la opción anterior |
| --- | --- | --- | --- | --- | --- |
| [Salifert NO2 Profi Test](../nutrientes-y-ciclo-del-nitrogeno/nitrito/salifert-nitrite-profi-test/salifert-nitrite-profi-test.md) | Comparación de color | Ciclado; después diagnóstico puntual | **Disponible**; **06/2029** | ~8 € | Suficiente para seguir la desaparición de nitrito y comprobar cero operativo. |
| Hanna HI764 | Fotómetro marino ULR | Diagnóstico de trazas cuando exista una razón concreta | Pendiente | ~71 € | Aporta sensibilidad y lectura digital, pero no una decisión distinta al cierre del ciclado de Veril. |
| Hanna HI97115 Marine Master | Fotómetro multiparámetro con reactivos | Programa amplio de análisis | Pendiente | ~485 € sin IVA | Centraliza esta lectura con otros tests; no elimina reactivos ni la necesidad de interpretar el contexto. |

#### [Nitrato (NO3)](../nutrientes-y-ciclo-del-nitrogeno/nitrato/nitrato.md)

| Alternativa | Tipo | Cuándo | Estado / caducidad | Precio aprox. | Mejora real frente a la opción anterior |
| --- | --- | --- | --- | --- | --- |
| [Salifert Nitrate Profi Test](../nutrientes-y-ciclo-del-nitrogeno/nitrato/salifert-nitrate-profi-test/salifert-nitrate-profi-test.md) | Comparación de color | Final del ciclado, maduración y control rutinario | Adquirido; caducidad indicada 09/2028 | — | Opción inicial razonable para una cadencia baja. |
| Hanna HI782 | Fotómetro marino, rango alto 0,0–75,0 ppm | Si se ajustan nutrientes o se quieren comparar series semanales | Pendiente | ~71 € | Convierte tonos en tendencias numéricas repetibles; es la mejora útil si NO3 se convierte en parámetro de ajuste frecuente. |
| Hanna HI97115 Marine Master | Fotómetro multiparámetro con reactivos | Programa amplio de análisis | Pendiente | ~485 € sin IVA | Integra los rangos bajo y alto de nitrato con otros análisis; sigue requiriendo reactivo. |

#### [Fosfato (PO4)](../nutrientes-y-ciclo-del-nitrogeno/fosfato/fosfato.md)

| Alternativa | Tipo | Cuándo | Estado / caducidad | Precio aprox. | Mejora real frente a la opción anterior |
| --- | --- | --- | --- | --- | --- |
| Salifert Phosphate Profi Test | Gotas colorimétricas | Orientación inicial y comprobaciones poco frecuentes | Pendiente | ~13 € | Referencia económica, pero la lectura visual es limitada en concentraciones bajas. |
| [Hanna HI736](../nutrientes-y-ciclo-del-nitrogeno/fosfato/hanna-hi736/hanna-hi736.md) | Fotómetro marino ULR, 0–200 ppb P (≈0–0,613 ppm PO₄) | Seguimiento de fosfato bajo durante la maduración | Prioritario | — | Lectura en ppb de P. Convertir a ppm de PO₄ multiplicando por 3,066 y dividiendo por 1000. |
| Hanna HI774 | Fotómetro marino ULR, 0,00–0,90 ppm | Maduración y control de nutrientes antes de modificar alimentación o adsorbentes | Pendiente | ~71 € | Alternativa con lectura directa en ppm de PO₄ y rango más amplio. |
| Hanna HI97115 Marine Master | Fotómetro multiparámetro con reactivos | Programa amplio de análisis | Pendiente | ~485 € sin IVA | Añade los demás análisis; para PO4 no ofrece una razón clara para sustituir a un Checker dedicado. |

**Diferencias útiles en fosfato.** El Hanna HI774 lee directamente PO₄, con rango **0,00–0,90 ppm**, resolución **0,01 ppm** y exactitud declarada de **±0,02 ppm ±5 % de la lectura a 25 °C**. El manual advierte que nitrato superior a **100 ppm** puede elevar falsamente la lectura. Usa el reactivo HI774-0, con recambio HI774-25. El Salifert visual expresa PO₄ y su carta publicada para una versión distingue **0; 0,03; 0,1; 0,25; 0,5; 1 y 3 mg/L**. La detección declarada de **0,015 mg/L** no equivale a distinguir un escalón de ese tamaño. Confirma la versión de la carta antes de usarla. [Hanna HI774](https://www.hannainst.com/hi774-marine-phosphate-ultra-low-range-checker-hc.html) · [Instrucciones Salifert PO₄](https://www.jlaquatics.com/media/bss/productattachment/phosphatetest_instructions.pdf)

#### [Alcalinidad / KH](../sistema-carbonato/alcalinidad/alcalinidad.md)

| Alternativa | Tipo | Cuándo | Estado / caducidad | Precio aprox. | Mejora real frente a la opción anterior |
| --- | --- | --- | --- | --- | --- |
| [Salifert KH/Alk Profi Test](../sistema-carbonato/alcalinidad/salifert-carbonate-hardness-alcalinity-profi-test/salifert-carbonate-hardness-alcalinity-profi-test.md) | Titulación | **Antes de ciclar**, durante el ciclado y con corales | Disponible; recibido el 09/10/2026; caducidad 02/2031 | Compra comunicada en el [registro de EliteReef](../../operaciones/2026/10.md#dia-09) | Método de partida con resolución útil y coste bajo. |
| Hanna HI772 | Fotómetro marino, 0,0–20,0 dKH | Si se mide con mucha frecuencia, hay consumo o dosificación | Pendiente | ~71 € | Acelera series y mejora comparabilidad; no es necesario mientras Salifert cubra una rutina poco frecuente. |
| Hanna HI97115 Marine Master | Fotómetro multiparámetro con reactivos | Programa amplio de análisis | Pendiente | ~485 € sin IVA | Añade química de nutrientes y elementos; no sustituye la disciplina de medir antes de dosificar. |

#### [pH](../sistema-carbonato/ph/ph.md)

| Alternativa | Tipo | Cuándo | Estado / caducidad | Precio aprox. | Mejora real frente a la opción anterior |
| --- | --- | --- | --- | --- | --- |
| [Salifert pH Profi Test](../sistema-carbonato/ph/salifert-ph-profi-test/salifert-ph-profi-test.md) | Gotas colorimétricas | **Antes de ciclar** e investigación de oscilaciones | Adquirido; caducidad indicada 12/2028 | — | Línea base suficiente para una comprobación puntual, con pasos aproximados de 0,2 pH. |
| Hanna HI780 | Fotómetro marino, 6,3–8,6 pH | Si se quiere eliminar la lectura visual en muestras puntuales | Pendiente | ~71 € | Da número digital, pero su resolución 0,1 y precisión declarada ±0,2 pH no cambian materialmente el uso inicial. |
| Hanna HI981520-02 | Monitor de pH, salinidad y temperatura | Seguimiento continuo que justifique calibración y mantenimiento | Pendiente | ~355 € | Aporta evolución temporal de las tres magnitudes; no mide nutrientes ni alcalinidad. |
| Hanna HI98194 | Multiparámetro con pH, ORP, CE, TDS, salinidad, OD y temperatura | Diagnóstico profesional o validación avanzada de agua | Pendiente | ~1.850 € sin IVA | Suma oxígeno disuelto y medidas electroquímicas; es sobredimensionado para Veril hoy. |
| Hanna HI97115 Marine Master | Fotómetro multiparámetro con reactivos | Programa amplio de análisis | Pendiente | ~485 € sin IVA | Agrupa pH y siete análisis químicos, pero no registra pH continuamente. |

#### [Calcio (Ca)](../sistema-carbonato/calcio/calcio.md)

| Alternativa | Tipo | Cuándo | Estado / caducidad | Precio aprox. | Mejora real frente a la opción anterior |
| --- | --- | --- | --- | --- | --- |
| [Salifert Calcium Profi Test](../sistema-carbonato/calcio/salifert-calcium-profi-test/salifert-calcium-profi-test.md) | Titulación | Antes de dosificar y con consumo calcificador | Kit documentado en Veril | ~15 € | Suficiente para la frecuencia baja prevista inicialmente. |
| Hanna HI758 | Fotómetro marino, 200–600 ppm | Series frecuentes o necesidad de reducir el punto final visual | Pendiente | ~71 € | Resultado numérico repetible, pero aún exige técnica cuidadosa y reactivos; retorno limitado al principio. |
| Hanna HI97115 Marine Master | Fotómetro multiparámetro con reactivos | Programa amplio de análisis | Pendiente | ~485 € sin IVA | Centraliza calcio con KH/Mg/nutrientes; no es una mejora proporcional para la cadencia inicial. |

#### [Magnesio (Mg)](../sistema-carbonato/magnesio/magnesio.md)

| Alternativa | Tipo | Cuándo | Estado / caducidad | Precio aprox. | Mejora real frente a la opción anterior |
| --- | --- | --- | --- | --- | --- |
| [Salifert Magnesium Profi Test](../sistema-carbonato/magnesio/salifert-magnesium-profi-test/salifert-magnesium-profi-test.md) | Titulación | Antes de dosificar y con consumo calcificador sostenido | Kit documentado en Veril | ~15 € | Opción razonable porque Mg suele variar lentamente. |
| Hanna HI783 | Fotómetro marino | Si se requiere mayor cadencia o seguimiento numérico continuo | Pendiente | ~80 € | Reduce subjetividad, pero el valor práctico es pequeño mientras no haya consumo rápido. |
| Hanna HI97115 Marine Master | Fotómetro multiparámetro con reactivos | Programa amplio de análisis | Pendiente | ~485 € sin IVA | Añade siete magnitudes, sin evitar consumibles ni confirmar una desviación aislada. |

#### [Salinidad](../condiciones-del-agua/salinidad/salinidad.md)

| Alternativa | Tipo | Cuándo | Estado / caducidad | Precio aprox. | Mejora real frente a la opción anterior |
| --- | --- | --- | --- | --- | --- |
| D-D The Aquarium Solution AQPR001 | Refractómetro óptico para agua marina | Antes, durante y después del ciclado; al preparar o corregir agua | **Disponible**; sin caducidad de reactivo registrada | Precio histórico no registrado | Método específico disponible; requiere limpieza, estabilización térmica, cero y contraste. |
| Hanna HI98319 | Medidor digital específico de salinidad | Si se busca una lectura numérica portátil adicional | Pendiente | ~95–120 € | Evita la lectura de la línea óptica y da PSU/ppt/SG, pero su precisión declarada de SG no elimina la necesidad de contrastar el instrumento ni justifica sustituir el refractómetro disponible. |
| Milwaukee MA887 | Refractómetro digital óptico | Solo si se necesita un segundo método óptico digital | Pendiente | ~150–220 € | Digitaliza la lectura y cubre salinidad/PSU/SG; no aporta una medición continua ni una mejora proporcional sobre un refractómetro bien contrastado. |
| Hanna HI981520-02 | Monitor de pH, salinidad y temperatura | Solo si se justifica un registro continuo con mantenimiento de sondas | Pendiente | ~355 € | Añade tendencia temporal y pH/temperatura; no sustituye por sí solo una comprobación independiente. |
| Hanna HI98194 | Multiparámetro profesional | Diagnóstico avanzado; incluye CE, TDS, OD y temperatura | Pendiente | ~1.850 € sin IVA | Añade contexto físico y oxígeno disuelto, pero no KH, nitrógeno ni nutrientes. No es prioritario. |

#### [Temperatura](../condiciones-del-agua/temperatura/temperatura.md)

| Alternativa | Tipo | Cuándo | Estado / caducidad | Precio aprox. | Mejora real frente a la opción anterior |
| --- | --- | --- | --- | --- | --- |
| Sonda `off-sns-05` | Telemetría | Siempre; contrastar antes de una corrección química relevante | **Disponible**; sin caducidad | Precio histórico no registrado | Permite seguir la evolución, pero una lectura aislada no es prueba metrológica. |
| Hanna HI981520-02 | Monitor pH/salinidad/temperatura | Seguimiento conjunto continuo | Pendiente | ~355 € | Integra tres series que ayudan a explicar cambios; introduce calibración y mantenimiento. |
| Hanna HI98194 | Multiparámetro profesional | Diagnóstico avanzado | Pendiente | ~1.850 € sin IVA | Añade temperatura junto a OD y electroquímica; no resulta proporcionado para una única temperatura. |

#### [PAR / PPFD e iluminación](../../sistema/iluminacion/dimension-de-iluminacion.md)

| Alternativa | Tipo | Cuándo | Estado / caducidad | Precio aprox. | Mejora real frente a la opción anterior |
| --- | --- | --- | --- | --- | --- |
| DanoPlus DP-414 | Medidor cuántico subacuático | Al crear o revisar el mapa de luz; antes de zonificar corales | **Disponible** según confirmación del usuario; sin reactivo ni caducidad | Precio histórico no registrado | Permite construir un mapa espacial repetible de PPFD. La unidad principal no se sumerge y la exactitud absoluta sigue pendiente de contraste. |
| Apogee MQ-510 | Medidor cuántico subacuático de referencia | Solo si es necesario validar el sesgo de la unidad DanoPlus | Pendiente | ~550–700 € | Mayor confianza para contrastar exactitud absoluta. No mide pH, salinidad ni química; tampoco sustituye un protocolo de posiciones repetibles. |

#### Sistemas electrónicos con cobertura múltiple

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

### Orden de adquisición

La lista recoge la prioridad del plan inicial. Para identificar los métodos documentados, consulta el [resumen de disponibilidad](#resumen-de-disponibilidad-y-compras-pendientes).

1. **KH/Alk Salifert:** disponible; debe medirse en la línea base antes del ciclado.
2. **pH Salifert:** compra comunicada el 19/10/2026; el plan contempla una lectura de línea base antes del ciclado.
3. **NO₃ Salifert.** Disponible para el cierre del ciclado y la maduración.
4. **Hanna HI736:** referencia prioritaria para fosfato bajo. El HI774 queda como alternativa de lectura directa.
5. **Ca y Mg Salifert.** Kits documentados en Veril. La planificación inicial los situaba antes de introducir carga calcificadora o dosificar.
6. Los demás Hanna solo se reconsiderarán si aumenta la frecuencia de medida o aparece una necesidad de diagnóstico concreta.

## Pasos

### Mediciones de la semana

La tabla resume el calendario de mantenimiento (enlace pendiente). Cada columna corresponde a una muestra o momento diferente. Una raya indica que esa ronda del calendario no enumera el parámetro.

| Magnitud | Acuario antes de limpiar o añadir productos | Agua del barril antes de usarla | Acuario 30–60 min después del cambio | Mitad de semana |
| --- | --- | --- | --- | --- |
| Temperatura | Sí | Comparar con el acuario | Sí | Seguimiento diario |
| Salinidad | Sí | Sí | Sí | — |
| pH | Sí | — | — | — |
| Alcalinidad | Sí | Sí | Sí | Sí |
| Nitrato y fosfato | Sí | — | Sí | — |
| Calcio y magnesio | Sí | Primeras semanas de uso de la sal y al estrenar lote | Sí | — |

El intervalo de 30–60 minutos es la previsión del calendario. Conserva la hora real de cada toma. Si quieres calcular cuánto nitrato o fosfato entró con el agua nueva, necesitas además el resultado de esa mezcla o declarar el valor supuesto. Una raya no equivale a cero. [Resolver un ejemplo de tres semanas](../nutrientes-y-ciclo-del-nitrogeno/nitrato/nitrato.md#caso-entre-cambios).

Para contrastar el KH de mitad de semana usa como referencia la lectura posterior al cambio. Comparar solo con la previa incluiría el efecto de la mezcla. [Separar mezcla y consumo](../sistema-carbonato/alcalinidad/alcalinidad.md#caso-consumo-kh).

### Decisión de método

Veril utilizará métodos diferenciados según la fase y el parámetro. Los tests
de gotas Salifert son la base propuesta para los parámetros cuyo seguimiento
inicial requiere una titulación o una escala visual; un fotómetro no se adopta
por defecto para todos los parámetros.

Esta decisión no declara que los candidatos pendientes estén adquiridos ni que
un resultado aislado sea suficiente para corregir el agua.

### Análisis ICP de laboratorio

Para elegir un panel, consulta las [opciones ICP según la pregunta](icp/README.md). Allí están la comparación histórica entre laboratorios, los hitos de Veril y la pauta de envío y registro.

### Aplicación por fases

#### Línea base y ciclado

El plan de arranque incluyó salinidad, temperatura, pH, alcalinidad, nitrógeno amoniacal y nitrito. Nitrato y fosfato aportaban contexto. El [ciclado se cerró el 18 de noviembre de 2026](../nutrientes-y-ciclo-del-nitrogeno/ciclado/seguimiento-del-ciclado.md#seguimiento-y-resumen-de-mediciones). Para estudiar qué se midió y con qué método en cada ronda, consulta la [tabla de seguimiento](../nutrientes-y-ciclo-del-nitrogeno/ciclado/seguimiento-del-ciclado.md#seguimiento-y-resumen-de-mediciones).

#### Maduración

La [configuración química](../referencias-quimicas.md#referencias-químicas) recoge bandas orientativas de **5–25 mg/L de NO₃** y **0,03–0,10 mg/L de PO₄**. Compara ambas series con la carga, los aportes, las limpiezas y los cambios de agua. Las bandas ayudan a interpretar tendencias y no activan correcciones automáticas.

#### Carga calcificadora

Mantén el seguimiento de KH, Ca y Mg según las [rondas semanales](#mediciones-de-la-semana). Antes de valorar una dosificación, distingue el efecto del cambio de agua del consumo entre tomas.

## Criterios de aceptación y respuesta

### Criterios de calidad de medida

- Mantener método, unidad, procedimiento, iluminación y hora comparables cuando sea posible.
- Registrar fecha, hora, lote, caducidad y cualquier intervención previa relevante.
- Repetir una lectura inesperada antes de corregir la química.
- No comparar directamente escalas de marcas distintas sin conservar su unidad y método.
- Para pH electrónico futuro, exigir calibración, solución de conservación y una rutina de verificación antes de sustituir el método de gotas.

## Registro

Anota la muestra, la toma, el instrumento, la lectura original y cualquier cálculo separado. Conserva las intervenciones anteriores y las condiciones indicadass en los criterios de calidad.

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
- [Análisis ICP de agua marina](icp/README.md#qué-mide-el-icp): método, límites e interpretación.
- [DanoPlus DP-414](../../sistema/iluminacion/danoplus-dp-414.md)
- [Refractómetro D-D AQPR001](../condiciones-del-agua/salinidad/dd-atc-natural-sea-water-refractometer/dd-atc-natural-sea-water-refractometer.md)
- [Salifert KH/Alkalinity Profi Test: rango, procedimiento y uso marino](https://www.shop-meeresaquaristik.de/Water-tests/Salifert/Salifert-Profi-Test-Carbonate-Alkalinity::489.html?language=en)
- [Instrucciones de Salifert pH Profi Test](https://www.shop-meeresaquaristik.de/downloads/1348_1_anleitung-f%C3%BCr-den-salifert-ph-profi-test.pdf)
- [Plan de ciclado](../nutrientes-y-ciclo-del-nitrogeno/ciclado/ciclado.md#cargas-y-confirmación)
- [Runbook de ciclado](../nutrientes-y-ciclo-del-nitrogeno/ciclado/ciclado.md#ronda-de-seguimiento)

## Casos prácticos

<a id="caso-leer-colores"></a>

### ¿Cuándo hay que dividir la lectura entre diez?

Imagina que encuentras una nota que dice «nitrato, parche 5». ¿Cuánto nitrato había en la muestra? Para saberlo falta un detalle que se pierde fácilmente al guardar el vial. ¿Desde dónde se miró?

<a id="caso-leer-colores-una-muestra-dos-recorridos-de-la-luz"></a>

### Una muestra, dos recorridos de la luz

Visto desde un lateral, el color del test de nitrato se intensifica porque la luz atraviesa una longitud distinta de muestra. Salifert aprovecha esa diferencia para leer concentraciones bajas. Según las [instrucciones del nitrato](../nutrientes-y-ciclo-del-nitrogeno/nitrato/salifert-nitrate-profi-test/salifert-nitrate-profi-test.md#mayor-sensibilidad), se puede usar el método lateral cuando la lectura inicial es inferior a 10 mg/L.

| Test de Veril | Qué observas en el ejercicio | Qué debes consultar |
| --- | --- | --- |
| [Nitrato](../nutrientes-y-ciclo-del-nitrogeno/nitrato/salifert-nitrate-profi-test/salifert-nitrate-profi-test.md#tabla-de-lectura) | Parche 5, visto desde arriba | Columna superior |
| [Nitrato](../nutrientes-y-ciclo-del-nitrogeno/nitrato/salifert-nitrate-profi-test/salifert-nitrate-profi-test.md#tabla-de-lectura) | Parche 5, visto de lado | Columna lateral |
| [Nitrito](../nutrientes-y-ciclo-del-nitrogeno/nitrito/salifert-nitrite-profi-test/salifert-nitrite-profi-test.md#tabla-de-lectura) | Parche 4, visto de lado | Columna lateral de la carta de nitrito |
| [pH](../sistema-carbonato/ph/salifert-ph-profi-test/salifert-ph-profi-test.md#tabla-de-lectura) | Color lateral entre 8,0 y 8,15 | Escala propia del pH |

Son cuatro ejemplos independientes. Predice los resultados y decide qué escribirías en el diario.

<details>
<summary>Consultar las cuatro lecturas</summary>

- **Nitrato desde arriba.** El parche 5 representa 5 mg/L de NO₃⁻.
- **Nitrato de lado.** El parche 5 representa 0,5 mg/L de NO₃⁻.
- **Nitrito de lado.** El parche 4 representa 0,4 mg/L de NO₂⁻.
- **pH de lado.** Conserva el intervalo 8,0–8,15. La lectura lateral forma parte del procedimiento ordinario del pH.

El factor diez depende del método de cada kit. Si usas la columna lateral de nuestras tablas, la división ya está hecha. Dividir otra vez llevaría el nitrato del segundo ejemplo a 0,05 mg/L por error.

</details>

<a id="caso-leer-colores-qué-se-pierde-al-redondear"></a>

### Qué se pierde al redondear

El [test de amoníaco total](../nutrientes-y-ciclo-del-nitrogeno/amonio/salifert-ammonia-profi-test/salifert-ammonia-profi-test.md) distingue las categorías **0** y **<0,15 mg/L**. Transcribir la segunda como cero impediría saber qué categoría se eligió. También cambiaría el significado escribir 0,15 como cifra exacta.

**Otra muestra.** Desde arriba, el color del nitrato queda entre 25 y 50 mg/L. Una persona estima 35 mg/L. ¿Cómo conservarías ambas informaciones?

<details>
<summary>Ver una anotación posible</summary>

«NO₃⁻, Salifert, desde arriba. Entre los parches de 25 y 50 mg/L. Estimación visual de 35 mg/L».

La estimación expresa la apreciación del observador. El intervalo permite a quien revise la serie reconocer la separación entre parches.

</details>

[Interpretar nutrientes](../nutrientes-y-ciclo-del-nitrogeno/README.md) · [Leer una pantalla](../nutrientes-y-ciclo-del-nitrogeno/fosfato/fosfato.md#caso-fosforo-y-fosfato)

<a id="caso-cambio-de-metodo"></a>

### ¿Qué hacemos con las lecturas anteriores al corregir un test?

El 25 de octubre de 2026 el propietario comunicó que las mediciones anteriores de alcalinidad con Salifert se habían realizado incorrectamente. Ese día obtuvo **6,1 dKH** con el método correcto. Si vuelves a la tabla, verás 6,1 también el día 21. ¿Unirías esos puntos con una línea?

<a id="caso-cambio-de-metodo-reconstruir-la-serie-sin-perder-el-contexto"></a>

### Reconstruir la serie sin perder el contexto

Esta selección conserva las cifras del resumen. Las filas corresponden al KH de Salifert. La columna de dureza de carbonatos de la tira Tetra pertenece a otra serie.

| Fecha de 2026 | KH registrado | Uso en la revisión |
| --- | ---: | --- |
| 13 de octubre | 8,9 dKH | Antecedente del método cuestionado |
| 19 de octubre | 6,7 dKH | Antecedente del método cuestionado |
| 21 de octubre | 6,1 dKH | Último valor anterior a la corrección en esta selección |
| 25 de octubre | 6,1 dKH | Lectura comunicada con el método correcto |
| 3 de noviembre | 5,4 dKH | Lectura posterior con la que se puede iniciar una comparación |

Una gráfica que una los cuatro primeros puntos sugeriría un descenso seguido de estabilidad. Para conservar el historial, muestra los puntos anteriores con un símbolo distinto e identifica la corrección del 25. Inicia en esa fecha el tramo que vas a comparar. Si faltan lecturas intermedias, indica el tiempo transcurrido.

<a id="caso-cambio-de-metodo-se-pueden-recalcular-los-datos-anteriores"></a>

### ¿Se pueden recalcular los datos anteriores?

En la [tabla del test](../sistema-carbonato/alcalinidad/salifert-carbonate-hardness-alcalinity-profi-test/salifert-carbonate-hardness-alcalinity-profi-test.md#tabla-de-lectura), la fila de 6,1 dKH para 4 mL de muestra corresponde a un émbolo en 0,60 mL. Alguien propone completar la ficha del 21 de octubre anotando «émbolo en 0,60 mL». ¿Qué se perdería?

<details>
<summary>Distinguir una consulta de tabla de una lectura original</summary>

El 0,60 se ha obtenido buscando el resultado en sentido inverso. Para anotarlo como observación haría falta una lectura original de la jeringa. El resultado final tampoco identifica qué paso del método falló. Una equivocación al elegir una fila y un problema al preparar la muestra tienen consecuencias distintas.

Si se conservaran el volumen de muestra, la lectura final y la versión de la tabla, podría revisarse una transcripción. Si el problema se produjo antes de leer el émbolo, cambiar de fila podría dejar intacto el error. Conserva cualquier recálculo justificado junto al dato de origen y explica qué se corrigió.

</details>

<a id="caso-cambio-de-metodo-qué-diferencia-sí-se-puede-calcular"></a>

### ¿Qué diferencia sí se puede calcular?

Compara el 25 de octubre con el 3 de noviembre. ¿Qué describen los dos extremos? ¿Bastan para deducir una pauta diaria de consumo?

<details>
<summary>Calcular la variación neta</summary>

Entre las fechas hay nueve días de calendario. La diferencia es 5,4 − 6,1 = **−0,7 dKH**. Dividida entre nueve da una variación media aproximada de **−0,08 dKH por día**. El redondeo de la media añade decimales al cálculo, sin mejorar la resolución de los tests.

La serie admite varios recorridos entre ambos extremos. Para investigar el origen del cambio, consulta qué aportes, retiradas y transformaciones pudieron modificar la alcalinidad durante el intervalo. El [balance de nitrificación](../nutrientes-y-ciclo-del-nitrogeno/README.md#caso-balance-nitrogeno) ofrece una explicación posible durante el ciclado. Estos dos valores por sí solos dejan abierta su contribución.

</details>

[Estudiar las causas de un descenso de KH](../sistema-carbonato/alcalinidad/alcalinidad.md#caso-consumo-kh) · [Comparar dos métodos en la misma ronda](interpretar-una-serie.md#caso-tests-discrepantes)


## Alternativas de fosfato

El **Salifert Phosphate Profi Test** se estudió como método visual. La escala de la versión consultada era 0, 0,03, 0,1, 0,25, 0,5, 1 y 3 ppm de PO₄. La sensibilidad declarada de 0,015 mg/L no representa la resolución visual. La muestra descrita es de 10 mL. La duplicación de muestra y reactivos depende de la versión del manual. La instrucción consultada advierte de lecturas falsas por encima de 20 dKH. [Instrucciones Salifert](https://www.jlaquatics.com/media/bss/productattachment/phosphatetest_instructions.pdf).

El **Hanna HI774** muestra directamente PO₄ entre 0,00 y 0,90 ppm, con resolución de 0,01 ppm y exactitud declarada de ±0,02 ppm ±5 % a 25 °C. La documentación consultada indica 10 mL de muestra, reactivo HI774-0, unos dos minutos de mezcla y tres de reacción. Cita interferencias, como nitrato por encima de 100 ppm, y patrones de comprobación HI774-11. El [HI736 de Veril](../nutrientes-y-ciclo-del-nitrogeno/fosfato/hanna-hi736/hanna-hi736.md) indica fósforo en ppb.
