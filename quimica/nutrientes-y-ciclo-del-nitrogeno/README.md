# Nutrientes y ciclo del nitrógeno

[Química de Veril](../README.md)

## Parámetros de esta área

| Parámetro | Método o instrumento | Qué comprobar | Mediciones de Veril | Qué registrar |
| --- | --- | --- | --- | --- |
| [Amonio y amoníaco](amonio/amonio.md) | [Salifert Ammonia](amonio/salifert-ammonia-profi-test/salifert-ammonia-profi-test.md) | ¿Se conservó el signo del límite? | [Ver serie](amonio/amonio.md#evolución-en-veril) | Categoría de la carta con su unidad y sus signos de límite. Para interpretar la fracción de NH₃, consulta también pH, temperatura y salinidad. |
| [Nitrito](nitrito/nitrito.md) | [Salifert NO₂](nitrito/salifert-nitrite-profi-test/salifert-nitrite-profi-test.md) | ¿Desde dónde se miró el vial? | [Ver serie](nitrito/nitrito.md#evolución-en-veril) | Escala como NO₂⁻, lectura desde arriba o lateral e intervalo si el color cae entre parches. |
| [Nitrato](nitrato/nitrato.md) | [Salifert NO₃](nitrato/salifert-nitrate-profi-test/salifert-nitrate-profi-test.md) | ¿Coincide con un parche o queda entre dos? | [Ver serie](nitrato/nitrato.md#evolución-del-nitrato-en-veril) | Escala como NO₃⁻, modo de lectura y si el valor es un parche, un intervalo o una estimación. |
| [Fosfato](fosfato/fosfato.md) | [Hanna HI736](fosfato/hanna-hi736/hanna-hi736.md) | ¿Qué magnitud muestra la pantalla? | [Ver serie](fosfato/fosfato.md#evolución-en-veril) | Lectura original del medidor, con su unidad y forma química. Para el HI736, conserva los ppb de P y la conversión a PO₄. |

Las lecturas de amoníaco total, nitrito y nitrato ayudan a seguir las
transformaciones del nitrógeno. El fosfato se interpreta junto con el
nitrato para entender la disponibilidad de nutrientes y el efecto de
las entradas y de la exportación.

[Reconstruir las fechas del amoníaco total y el nitrato](../medicion/interpretar-una-serie.md#reconstruir-dos-fechas) · [Distinguir una caída transitoria de un cambio sostenido](../medicion/interpretar-una-serie.md#elegir-una-muestra-que-distinga-explicaciones)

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

[Ejercicio de balance de nitrógeno](#caso-balance-nitrogeno) · [El nitrato antes y después del cambio de noviembre](nitrato/nitrato.md#caso-nitrato-y-cambio)

## Dilución, rebote y efecto sostenido

Para evaluar una intervención, son útiles tres lecturas de la misma
serie: **antes**, **tras homogeneizar** y **al cabo del intervalo que
quieras evaluar**. La primera y la segunda describen el efecto inmediato.
La segunda y la tercera permiten seguir la evolución con el nuevo
punto de partida. Si interesa averiguar si el agua nueva aporta
nutrientes, mídela por separado y usa su concentración en el
[cálculo de dilución](../condiciones-del-agua/preparacion-y-cambios/preparacion-y-control-del-agua-salada.md#efecto-del-agua-nueva-en-el-acuario).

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

- [Condiciones del agua](../condiciones-del-agua/README.md) para interpretar temperatura, salinidad y oxígeno.
- [Sistema carbonato y calcificación](../sistema-carbonato/README.md) para distinguir cambios de pH y alcalinidad durante el seguimiento.

[Química del agua](../README.md)

## Ciclado de Veril

- [Ciclado sin peces](ciclado/ciclado.md). Fundamento, receta, condiciones, procedimiento y criterio de cierre.
- [Seguimiento y cierre](ciclado/seguimiento-del-ciclado.md). Serie completa, gráficas y ejercicios de interpretación del ensayo.

## Casos prácticos

<a id="caso-balance-nitrogeno"></a>

### ¿Dónde acaba el nitrógeno cuando baja el amonio?

El 18 de noviembre de 2026, la [ronda de cierre](ciclado/seguimiento-del-ciclado.md#seguimiento-y-resumen-de-mediciones) recogió ceros de amonio y nitrito junto a **25 mg/L de nitrato**. ¿Cómo puede quedar nitrógeno en el agua después de superar la prueba?

<a id="caso-balance-nitrogeno-seguir-el-elemento-a-través-de-sus-formas"></a>

### Seguir el elemento a través de sus formas

En la nitrificación cambia la molécula que contiene el nitrógeno. El átomo de N que estaba en el amonio puede terminar en el nitrato. Cada test ve una parte de ese recorrido. Si el nitrógeno se incorpora a un organismo, también puede dejar de aparecer en esos tests y seguir dentro de la urna.

```mermaid
flowchart TD
    A["Nitrógeno del alimento"] --> B["Biomasa y restos orgánicos"]
    B -->|Descomposición y excreción| C["Amoníaco y amonio"]
    C -->|Oxidación| D["Nitrito"]
    D -->|Oxidación| E["Nitrato"]
    E -->|Asimilación| B
    B -->|Retirada de material| F["Fuera del acuario"]
    E -->|Agua retirada| F
```

El esquema recoge algunas rutas posibles. Una flecha representa un proceso. Su grosor no indica cuánto pasó por esa ruta en Veril.

<a id="caso-balance-nitrogeno-por-qué-un-miligramo-puede-convertirse-en-443"></a>

### Por qué un miligramo puede convertirse en 4,43

Un mol de nitrato contiene un mol de nitrógeno y tres de oxígeno. Usando masas molares redondeadas, 14 g de N forman parte de 14 + 3 × 16 = 62 g de NO₃⁻. Por eso **62 ÷ 14 ≈ 4,43**. El oxígeno incorporado explica la masa adicional.

Antes de usar ese factor, busca si la cifra de partida está expresada como masa de N o del compuesto completo. Una lectura de [amoníaco total](amonio/amonio.md#terminología-y-escalas) requiere comprobar la escala del método. Además, una lectura puntual mide lo que queda en la muestra y puede omitir lo que ya se transformó.

<a id="caso-balance-nitrogeno-práctica-hipotética"></a>

### Práctica hipotética

En un modelo se oxidan por completo **0,50 mg/L expresados como N amoniacal**. Todo el nitrato formado permanece disuelto. ¿Qué aumento esperas? ¿Qué costes teóricos tendría en oxígeno y alcalinidad? Usa los factores del [balance teórico](#el-coste-de-la-nitrificación-en-oxígeno-y-alcalinidad).

<details>
<summary>Resolver y comparar con una medición puntual</summary>

| Magnitud | Cálculo | Interpretación |
| --- | --- | --- |
| NO₃⁻ formado | 0,50 × 4,43 ≈ 2,22 mg/L | Se suma al nitrato que ya había. |
| O₂ consumido | 0,50 × 4,57 ≈ 2,29 mg/L | Es el consumo acumulado durante el proceso. El intercambio con el aire puede reponer oxígeno mientras tanto. |
| Alcalinidad consumida | 0,50 × 0,40 ≈ 0,20 dKH | Otros procesos y el agua de reposición de un cambio pueden alterar la diferencia observada. |

Si al terminar mides la misma concentración de oxígeno que al principio, el consumo y la reposición podrían haberse compensado. Para reconstruir el balance de Veril haría falta conocer las cantidades transformadas y las demás entradas y salidas. Los 25 mg/L del cierre incluyen cualquier nitrato previo que permaneciera en el agua.

</details>

Continúa con [el cambio del 6 de noviembre](nitrato/nitrato.md#caso-nitrato-y-cambio), [el oxígeno disuelto](../condiciones-del-agua/oxigeno/oxigeno.md#caso-oxigeno) o [las causas de un descenso de KH](../sistema-carbonato/alcalinidad/alcalinidad.md#caso-consumo-kh).
