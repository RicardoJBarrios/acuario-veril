# Medición e interpretación

[Química de Veril](../README.md)

[Histórico de mediciones](../../operaciones/historico/README.md) · [Consulta de reglas del grafo](../../.tools/documentacion/herramientas/consultar-medicion.py).

## Medir o elegir un método


- [Procedimiento de medición](procedimiento.md). Cuándo medir, opciones por magnitud, controles de calidad y análisis de laboratorio.
- [Análisis ICP de laboratorio](icp/README.md). Opciones viables según la pregunta, comparación de paneles y muestreo.
- [Cazos y cucharas medidoras](cazos-y-cucharas-medidoras/cazos-y-cucharas-medidoras-unidad.md). Capacidades disponibles y cálculo de combinaciones de volumen.
- [Tetra Test 7 en 1](tetra-test-7-en-1/tetra-test-7-en-1.md). Método auxiliar que abarca varias magnitudes. Su unidad está en esta carpeta.
- Las fichas de métodos específicos están junto a su parámetro. Las alternativas sin unidad documentada se consultan en la [comparación de métodos](procedimiento.md#opciones-por-magnitud-medida) o en la [comparativa ICP](icp/comparativa.md).

## Gráficas de Veril

Para el agua de partida, usa la [tabla de TDS por origen](../condiciones-del-agua/tds/tds.md#evolución-en-veril). Cada gráfica reúne las muestras del acuario. Despliega la tabla de la ficha para consultar las lecturas originales y localizar la fecha de origen. Las líneas orientan la lectura entre tomas. Las áreas representan el intervalo, la resolución o la tolerancia que se explica en cada ficha. Un punto sin banda carece de margen cuantificado.

- **Condiciones del agua** · [Temperatura](../condiciones-del-agua/temperatura/temperatura.md#evolución-en-veril) · [Salinidad y densidad relativa](../condiciones-del-agua/salinidad/salinidad.md#evolución-en-veril) · [Oxígeno disuelto, pendiente de primera lectura](../condiciones-del-agua/oxigeno/oxigeno.md#seguimiento-en-veril)
- **Sistema carbonato** · [pH](../sistema-carbonato/ph/ph.md#evolución-en-veril) · [Alcalinidad](../sistema-carbonato/alcalinidad/alcalinidad.md#evolución-en-veril) · [Calcio](../sistema-carbonato/calcio/calcio.md#evolución-en-veril) · [Magnesio](../sistema-carbonato/magnesio/magnesio.md#evolución-en-veril)
- **Nutrientes y ciclo del nitrógeno** · [Amoníaco total](../nutrientes-y-ciclo-del-nitrogeno/amonio/amonio.md#evolución-en-veril) · [Nitrito](../nutrientes-y-ciclo-del-nitrogeno/nitrito/nitrito.md#evolución-en-veril) · [Nitrato](../nutrientes-y-ciclo-del-nitrogeno/nitrato/nitrato.md#evolución-del-nitrato-en-veril) · [Fosfato](../nutrientes-y-ciclo-del-nitrogeno/fosfato/fosfato.md#evolución-en-veril)

## Interpretar una serie

[Reconstruye las mediciones de diciembre](interpretar-una-serie.md#reconstruir-dos-fechas) y comprueba qué filas puedes comparar. Después [simula un cambio de agua](interpretar-una-serie.md#separar-el-efecto-de-la-mezcla) para separar lo que explica la mezcla de lo que sucede durante las 48 horas siguientes.

| Si te preguntas… | Empieza por | Después contrasta |
| --- | --- | --- |
| ¿Por qué una cifra encaja en una tabla y queda fuera de otra? | [Referencias generales y locales de nitrato](../nutrientes-y-ciclo-del-nitrogeno/nitrato/nitrato.md#interpretar-una-lectura) | [Qué significa el nominal de KH](../sistema-carbonato/alcalinidad/alcalinidad.md#interpretar-una-lectura) |
| ¿Pueden cambiar dos valores a la vez por una misma causa? | [Salinidad y magnesio](../sistema-carbonato/magnesio/magnesio.md#interpretar-una-lectura) | [pH y alcalinidad](../sistema-carbonato/ph/ph.md#interpretar-una-lectura) |
| ¿Ha cambiado el agua o la forma de expresar el resultado? | [Calcio en ppm y mg/L](../sistema-carbonato/calcio/calcio.md#interpretar-una-lectura) | [Oxígeno en mg/L y porcentaje](../condiciones-del-agua/oxigeno/oxigeno.md#interpretar-una-lectura) |
| ¿Qué se pierde al guardar solo el número? | [Límite del test de amonio](../nutrientes-y-ciclo-del-nitrogeno/amonio/amonio.md#interpretar-una-lectura) | [Orientación del vial de nitrito](../nutrientes-y-ciclo-del-nitrogeno/nitrito/nitrito.md#interpretar-una-lectura) y [pantalla del fotómetro](../nutrientes-y-ciclo-del-nitrogeno/fosfato/fosfato.md#interpretar-una-lectura) |

## Cuando cambian varias lecturas

La nitrificación conecta el [destino del nitrógeno](../nutrientes-y-ciclo-del-nitrogeno/README.md#caso-balance-nitrogeno) con el consumo de oxígeno y alcalinidad. Para investigar una variación, comprueba primero si hubo [dilución](../nutrientes-y-ciclo-del-nitrogeno/nitrato/nitrato.md#caso-nitrato-y-cambio) y si las mediciones son comparables. Después contrasta las [posibles causas de un descenso de KH](../sistema-carbonato/alcalinidad/alcalinidad.md#caso-consumo-kh).

Antes de interpretar una diferencia como motivo para ajustar el agua, [revisa las unidades, la referencia y el volumen](../referencias-quimicas.md#caso-valorar-correccion).

## Antes de comparar dos resultados

- **Cartas de color.** [Comprueba el sentido de lectura](procedimiento.md#caso-leer-colores) antes de aplicar un factor.
- **Fotómetros.** [Identifica qué muestra la pantalla](../nutrientes-y-ciclo-del-nitrogeno/fosfato/fosfato.md#caso-fosforo-y-fosfato) antes de convertir fósforo en fosfato.
- **Titulaciones.** [Identifica los reactivos y las unidades](../sistema-carbonato/README.md#caso-calcio-y-magnesio) antes de elegir una tabla.
- **Sensores.** [Compara la hora y el lugar de las muestras](../condiciones-del-agua/temperatura/temperatura.md#caso-temperatura) antes de atribuir una diferencia al instrumento.

## Cómo registrar una medición

| Dato | Qué anotar |
| --- | --- |
| Muestra | Acuario, agua preparada o agua de partida, con fecha y hora cuando se conozcan. |
| Método | Test o instrumento y modo de lectura, como comparación desde arriba, lateral o titulación en modo reducido. |
| Lectura original | Posición final de la jeringa, parche de color, intervalo observado o valor mostrado por el instrumento. |
| Resultado | Valor con la magnitud y unidad de la escala original. Conserva signos como «<» y «>» y califica las estimaciones. |
| Conversión | Si hace falta comparar, añade el equivalente calculado junto a la lectura original e indica el factor empleado. |

Las fichas de los tests contienen el procedimiento y las tablas de lectura.
Las guías de cada parámetro explican cómo interpretar el resultado y
relacionarlo con el resto de las mediciones.
