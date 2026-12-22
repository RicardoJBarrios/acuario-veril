# Nutrientes y ciclo del nitrógeno

Las lecturas de amoníaco total, nitrito y nitrato ayudan a seguir las
transformaciones del nitrógeno. El fosfato se interpreta junto con el
nitrato para entender la disponibilidad de nutrientes y el efecto de
las entradas y de la exportación.

[Reconstruir las fechas del amoníaco total y el nitrato](interpretar-una-serie.md#reconstruir-dos-fechas) · [Distinguir una caída transitoria de un cambio sostenido](interpretar-una-serie.md#elegir-una-muestra-que-distinga-explicaciones)

## Parámetros y medición

| Capítulo | Qué aporta | Qué conviene registrar |
| --- | --- | --- |
| [Amonio y amoníaco](amonio/README.md) | Amoníaco total (NH₃ + NH₄⁺) cuando se usa la carta Salifert. | Categoría de la carta con su unidad y sus signos de límite. Para interpretar la fracción de NH₃, consulta también pH, temperatura y salinidad. |
| [Nitrito](nitrito/README.md) | Intermedio de la nitrificación. | Escala como NO₂⁻, lectura desde arriba o lateral e intervalo si el color cae entre parches. |
| [Nitrato](nitrato/README.md) | Producto de la nitrificación y nutriente que puede acumularse o exportarse. | Escala como NO₃⁻, modo de lectura y si el valor es un parche, un intervalo o una estimación. |
| [Fosfato](fosfato/README.md) | Fracción de fósforo que responde al método. | Lectura original del medidor, con su unidad y forma química. Para el HI736, conserva los ppb de P y la conversión a PO₄. |

## Qué permite reconstruir una serie de ciclado

En la nitrificación, el nitrógeno amoniacal pasa por nitrito antes de
convertirse en nitrato. Una única medición no muestra en qué parte de
esa secuencia se encuentra el sistema. Tras una carga conocida,
compara las lecturas con el punto de partida y conserva las horas
transcurridas, el método y los límites de la carta. Registra también
los cambios de agua, porque alteran las concentraciones observadas
durante la prueba. [Universidad de Florida, amoníaco en sistemas acuáticos](https://ask.ifas.ufl.edu/publication/fa031)

| Patrón de la serie | Qué ayuda a interpretar |
| --- | --- |
| Baja el amoníaco total y sube el nitrito. | Es compatible con la primera etapa de la nitrificación. La medida posterior de nitrito permite seguir su evolución. |
| Bajan ambos y aumenta el nitrato. | El patrón es compatible con oxidación hasta nitrato. Para comparar dos pruebas de capacidad, usa cargas y tiempos equivalentes y considera cualquier dilución. |
| Baja el amoníaco total y apenas cambia el nitrato. | Revisa la resolución, la dilución y la posible incorporación de nitrógeno a biomasa. Un test de nitrato aislado no distingue esas vías. |
| Aparece nitrato con amoníaco y nitrito bajos. | La lectura caracteriza la muestra. Para valorar capacidad de procesamiento hacen falta la carga de partida y el tiempo que tardó en bajar. |

## El coste de la nitrificación en oxígeno y alcalinidad

El cálculo estequiométrico permite poner en escala los cambios que
podrían acompañar a una carga. Por cada **1 mg/L de nitrógeno amoniacal
expresado como N** oxidado por completo a nitrato, se consumen
teóricamente unos **4,57 mg/L de O₂** y **7,14 mg/L de alcalinidad
expresada como CaCO₃**, equivalentes a unos **0,40 dKH**. Si todo ese N
permanece como nitrato en el agua, equivale a unos **4,43 mg/L de NO₃⁻**.
[EPA, balance estequiométrico de nitrificación](https://19january2021snapshot.epa.gov/sites/static/files/2019-02/documents/nutrient-control-design-manual.pdf#page=68)

La cifra de oxígeno es el **consumo acumulado teórico** para procesar
esa carga. El oxígeno medido en un instante también refleja lo que
entra por intercambio gaseoso y lo que consume o produce el resto
del sistema. Para usar estos factores, confirma primero que la carga
está expresada **como N**. Conserva la lectura original de cada test
y consulta las escalas de [amonio](amonio/amonio.md#terminología-y-escalas)
y [nitrato](nitrato/nitrato.md#terminología-y-escalas) antes de cerrar
un balance.

[Ejercicio de balance de nitrógeno](../aprender/balance-nitrogeno.md) · [El nitrato antes y después del cambio de noviembre](../aprender/nitrato-y-cambio.md)

## Dilución, rebote y efecto sostenido

Para evaluar una intervención, son útiles tres lecturas de la misma
serie: **antes**, **tras homogeneizar** y **al cabo del intervalo que
quieras evaluar**. La primera y la segunda describen el efecto inmediato.
La segunda y la tercera permiten seguir la evolución con el nuevo
punto de partida. Si interesa averiguar si el agua nueva aporta
nutrientes, mídela por separado y usa su concentración en el
[cálculo de dilución](salinidad/preparacion-y-control-del-agua-salada.md#efecto-del-agua-nueva-en-el-acuario).

| Resultado al comparar | Qué investigar |
| --- | --- |
| Nitrato y fosfato bajan cerca de lo esperado tras mezclar. | Usa esa lectura como referencia para valorar qué ocurre después de la dilución. |
| La bajada inmediata de ambos es menor que la prevista. | Revisa el volumen realmente sustituido, la mezcla de la muestra, la concentración del agua nueva y la comparabilidad de los tests. |
| El fosfato repunta mientras el nitrato sigue estable. | Revisa aportes de fósforo y el posible intercambio con roca o sustrato. Un rebote por sí solo no identifica el origen. |
| Uno de los dos queda cerca del límite del método. | Conserva el límite o el intervalo y contrástalo en medidas sucesivas. Calcular una razón a partir de ese valor puede dar una precisión aparente. |

El comportamiento del fosfato entre cambios se desarrolla en
[fuentes y comportamiento del fosfato](fosfato/fosfato.md#fuentes-y-comportamiento).

## Cómo evaluar un cambio de rutina

La comparación más clara parte de una pregunta concreta. Si quieres
saber cuánto diluye un cambio de agua, mide inmediatamente antes y
después de homogeneizar. Si quieres estudiar el efecto de pausar un
aporte, compara la evolución durante esa pausa con un periodo de
rutina comparable, con el mismo método y un horario similar.

Si haces ambas intervenciones a la vez, la primera medida tras el
cambio sigue sirviendo de referencia para observar la evolución,
pero el seguimiento corresponde a la combinación de intervenciones.
Anota alimentación, aditivos, cambios de agua y exportación cuando
coincidan con las medidas. Para atribuir una diferencia a un producto
concreto, resulta más informativo un contraste específico con una
muestra de control que una coincidencia en la cronología del acuario.

## Lecturas relacionadas

- [Condiciones del agua](condiciones-del-agua.md) para interpretar temperatura, salinidad y oxígeno.
- [Sistema carbonato y calcificación](sistema-carbonato.md) para distinguir cambios de pH y alcalinidad durante el seguimiento.

[Química del agua](README.md)
