# Dimensión química

[Química del agua](README.md) · [Referencias químicas](referencias-quimicas.md) · [Las siete dimensiones](../sistema/README.md#cómo-se-relacionan-las-áreas)

## Pregunta y alcance

¿Qué ha cambiado en el agua y qué observación permitiría explicar el cambio? Una lectura depende de la composición del agua, de dónde y cuándo se tomó la muestra y de cómo se midió. En Veril conviene separar tres preguntas. ¿Cambió la cantidad de sustancia en el sistema? ¿Cambió el volumen en el que está disuelta? ¿Cambió la forma de medirla o expresarla?

## Magnitudes y mecanismos

```mermaid
flowchart
    E[Entradas<br/>sal, agua, alimento,<br/>aditivos y contaminantes]
    C[Composición del agua<br/>salinidad, iones,<br/>ácido-base y gases]
    T[Transformaciones<br/>nitrificación, consumo,<br/>precipitación y redox]
    B[Biología<br/>microorganismos,<br/>algas, corales y fauna]
    M[Medición e interpretación<br/>método, unidad,<br/>tendencia y contexto]
    A[Ajustes y mantenimiento<br/>cambios de agua,<br/>dosificación y retirada]
    R[Condición química<br/>compatible y estable]

    E --> C
    B --> T
    C --> B
    C --> T
    T --> C
    C --> M
    M --> A
    A --> C
    C --> R
    B --> R
```

### Agua y sales

La concentración relaciona cantidad y volumen. La evaporación concentra las sales. Retirar agua salada bien mezclada reduce a la vez la cantidad de sal y el volumen. Si se repone esa retirada con agua dulce, baja la salinidad. Un sensor de nivel detecta ambas pérdidas, pero por sí solo no distingue sus causas. [Balance de reposición](condiciones-del-agua/salinidad/salinidad.md#caso-reposicion).

### Gases, carbono y calcificación

La respiración consume oxígeno y aporta CO₂. La fotosíntesis puede invertir esa tendencia durante el periodo de luz. El intercambio con la atmósfera depende también del movimiento superficial y de la diferencia entre el agua y el aire. Compara [temperatura y saturación de oxígeno](condiciones-del-agua/README.md) en el mismo lugar y momento.

El CO₂ puede cambiar el pH sin modificar directamente la alcalinidad total. La formación de carbonato cálcico retira tanto calcio como alcalinidad. Ese patrón puede deberse al crecimiento de organismos o a precipitación sobre los equipos. Para distinguirlos, revisa los depósitos, los aportes y las [series de KH, Ca y Mg](sistema-carbonato/README.md) a salinidad comparable.

### Nutrientes y procesamiento

El alimento aporta nitrógeno y fósforo. La nitrificación transforma el amonio en nitrito y luego en nitrato, con demanda de oxígeno y alcalinidad. La incorporación a biomasa puede reducir la fracción disuelta sin que el elemento haya salido del acuario. Para evaluar exportación hay que identificar qué se retiró. El [seguimiento del ciclado](nutrientes-y-ciclo-del-nitrogeno/README.md) y la [comparación entre cambios](medicion/interpretar-una-serie.md) responden a preguntas distintas.

### Trazas y contaminantes

Una salinidad correcta admite distintas composiciones. Si se sospecha un aporte de metales, identifica el elemento, el material o agua de origen y el límite de cuantificación necesario. Distingue el [informe del lote de sal](condiciones-del-agua/salinidad/aquaforest-reef-salt/aquaforest-reef-salt-unidad.md) del [análisis de una muestra del acuario](medicion/icp/README.md).

## Ejemplo aplicado a Veril

El 23/12/2026, antes del cambio, el acuario estaba a **35 ppt y 24,8 °C**. La jeringa de magnesio quedó en **0,08 mL**, que la tabla Salifert traduce a **1.380 ppm**. Con la densidad de referencia del fabricante, 1.380 × 1,023 = **1.411,74 mg/L**. Son dos expresiones de la misma lectura. La densidad empleada es una convención de la tabla, no una medición de esa muestra.

La banda local de comparación llega a **1.400 mg/L**. Comparar directamente 1.380 con 1.400 ocultaría la diferencia de escala. El resultado convertido supera la banda en unos 12 mg/L. Para decidir si existe una desviación sostenida hay que contrastar [resolución y serie de magnesio](sistema-carbonato/magnesio/magnesio.md), salinidad y composición de la mezcla. Esa diferencia por sí sola no determina una dosis.

## Qué comprobar y límites

- **Durante el ciclado**, interpreta las cargas y la respuesta temporal de amoníaco total y nitrito. La capacidad demostrada corresponde a las condiciones ensayadas.
- **Durante la maduración**, compara tomas equivalentes y registra alimentación, población y mantenimiento. Una concentración estable puede coexistir con entradas y retiradas importantes.
- **Al cambiar de sal, método o pauta**, conserva una referencia anterior y mide después de mezclar. Para estimar consumo, parte de la lectura posterior al cambio y registra los aportes hasta la siguiente toma.
- **Antes de corregir**, confirma muestra, escala y repetibilidad. En un sistema pequeño, el efecto de una cantidad fija depende del volumen efectivo. Los 75 L del sistema y 60 L del display son bases nominales. [Caso de corrección](referencias-quimicas.md#caso-valorar-correccion).

## Fuentes

- Operaciones del 23/12/2026, muestra anterior al cambio. [Tabla del test de magnesio](sistema-carbonato/magnesio/salifert-magnesium-profi-test/salifert-magnesium-profi-test.md) y [referencias locales](referencias-quimicas.md).
- [Dickson, Sabine y Christian, *Guide to Best Practices for Ocean CO₂ Measurements*](https://doi.org/10.25607/OBP-1342): Referencia metodológica para química marina, medición, equilibrio del sistema carbonato y trazabilidad analítica. Su contexto oceánico no establece objetivos universales para acuarios domésticos
- [Zeebe y Wolf-Gladrow, *CO₂ in Seawater: Equilibrium, Kinetics, Isotopes*](https://shop.elsevier.com/books/co2-in-seawater-equilibrium-kinetics-isotopes/zeebe/978-0-444-50946-8): Tratamiento de los equilibrios y la química del dióxido de carbono en agua de mar. Respalda la relación entre CO₂, pH, bicarbonato y carbonato, pero no prescribe una estrategia de mantenimiento doméstico
- [Millero, *Chemical Oceanography*](https://www.routledge.com/Chemical-Oceanography/Millero/p/book/9781466512498): Referencia general sobre salinidad, iones, gases, equilibrios y procesos químicos del agua marina. Su escala y propósito son oceanográficos, no una guía de dosificación para arrecifes domésticos
- [Fichas de parámetros del acuario marino](README.md): Desarrollo local de las variables, unidades, relaciones, métodos de medición y límites de interpretación utilizados por esta dimensión

La evidencia química permite describir equilibrios, relaciones y métodos de medición, pero no proporciona una combinación universal de valores para todas las comunidades. Los rangos orientativos deben interpretarse junto con salinidad, temperatura, biología, alimentación, procesamiento, hidráulica, iluminación y tendencia temporal. Las decisiones de Veril, las dosis, los productos y los objetivos operativos deben permanecer en sus documentos propietarios y en los registros de medición.
