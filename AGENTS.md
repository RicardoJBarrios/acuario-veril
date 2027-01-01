# Trabajar en la edición de Veril

Empieza por el [README](README.md) y lee las instrucciones del área antes
de editar. Desde la raíz, ejecuta
`graphify query "tema" --graph .tools/graphify-out/graph.json`.
Sigue las relaciones `incluye`, `se_mide_con` y `tiene_unidad` cuando
correspondan. Confirma los datos en el Markdown y busca variantes de nombre
si el grafo no encuentra un resultado.

Para consultar las unidades o conversiones de un test, ejecuta desde la raíz
`python3 .tools/documentacion/herramientas/consultar-medicion.py calcio salifert`. Cada resultado indica el
uso del método, la unidad de lectura, la conversión, la escala, la exactitud
documentada y las referencias químicas del parámetro. Compara siempre en
la misma magnitud y unidad. Distingue resolución y exactitud, y conserva
los límites que el método no permite resolver.
Con el nombre del parámetro solo, devuelve el instrumento por defecto cuando
esté documentado. Usa `--metodo Tetra` para indicar otro instrumento o
`--todos` para ver las alternativas registradas. El instrumento por defecto
sirve para interpretar la consulta y no acredita con qué equipo se tomó una muestra.

## Grafo y herramientas

Usa `.tools/graphify-out/graph.json` para localizar conocimiento y el grafo de Biología cuando corresponda. Para preguntas sobre fechas y mediciones consulta también SQLite. Verifica los datos en sus fuentes y amplía la búsqueda si el grafo o el índice pueden estar desactualizados. El archivo histórico está en `privado/archivo-raiz-veril/old/` y el grafo anterior en `privado/archivo-raiz-veril/graphify-out/`. Mantén el submódulo privado y los metadatos de Git fuera del grafo de la edición.

## Integrar y comprobar el contenido

1. Revisa las fichas y referencias del tema completo. Decide qué pregunta
   responde cada documento y qué ficha debe contener cada dato. Integra en
   una ficha existente el material que encaje. Mantén los casos prácticos
   junto a la explicación que aplican. El índice enlaza a los casos por tema.
2. Redacta o adapta solo el contenido necesario. Preserva las fuentes,
   las tablas de datos, los límites y las diferencias entre versiones. Copia
   un adjunto cuando haga falta para consultar un manual, comprobar evidencia
   o ejecutar un procedimiento.
3. Tras fusionar o mover, actualiza el índice, los enlaces entrantes, las
   referencias pendientes y los registros de procedencia. Conserva las anclas
   usadas o actualiza todos sus enlaces. Los enlaces locales son relativos y
   se resuelven dentro de la edición. Si falta un destino, escribe «(enlace
   pendiente)» junto al texto y regístralo en `.tools/documentacion/migracion/referencias-pendientes.json`.
   Las URL públicas pueden figurar como fuentes.

## Registrar y archivar una migración

- Registra en `.tools/documentacion/migracion/origen.json` la ruta de cada documento o adjunto incorporado
  y la ruta que tenía en el árbol original. Si integras una fuente en una
  ficha existente, registra en `.tools/documentacion/migracion/origenes-integrados.json` la ruta original,
  el documento receptor y el ancla.
- Comprueba que cada destino contiene lo necesario, también si se repartió
  entre varias fichas. Verifica los enlaces antes de mover el original a
  `privado/archivo-raiz-veril/old/`. Conserva su ruta relativa, comprueba que el destino esté libre y
  verifica que el archivo se haya conservado. Las fuentes solo consultadas y
  la documentación aún pendiente de migrar conservan su ubicación.
- Elimina las carpetas de origen que queden vacías, desde las más profundas.

## Productos, aparatos y unidades

Cuando propongas una cantidad volumétrica que sea apropiada para medir con
cazos o cucharas, ofrece también una combinación de las capacidades disponibles
en [cazos y cucharas medidoras](quimica/medicion/cazos-y-cucharas-medidoras/cazos-y-cucharas-medidoras-unidad.md).
Ejecuta `python3 .tools/documentacion/herramientas/combinar-medidas.py <mL>` desde la raíz para obtener la
combinación exacta o más cercana con menos llenados. Indica cualquier diferencia
y no sustituyas por estas medidas el instrumento que requiera el procedimiento.

Aplica la [norma de fichas de producto y unidad](.tools/documentacion/fichas-de-producto-y-unidad.md)
y sus plantillas obligatorias. La ficha del producto incorpora el contenido
disponible del manual, caja y ficha oficial en español, con atribución y
cobertura. La ficha contigua de unidad reúne la adquisición, identificación,
uso y comprobaciones del ejemplar. Enlaza ambas fichas y consulta Operaciones
para verificar la adquisición. Distingue compra, préstamo y uso documentado.

Incluye las alternativas en el listado o comparativa del tema. Crea una
ficha individual cuando Veril disponga del producto o el propietario la pida.

## Mantener el estado del sistema

Tras registrar una medición, cambio de equipo, configuración, habitante, operación o decisión que afecte al estado vigente, revisa y actualiza [Estado del sistema](estado-del-sistema.md) en la misma tarea. Conserva la fecha y el contexto de cada dato, distingue muestra anterior y posterior a un cambio y enlaza su fuente. Comprueba también la fecha de cobertura y conserva las últimas lecturas disponibles de los parámetros que no se hayan medido de nuevo. Si el registro solo añade un dato histórico que no cambia la síntesis vigente, verifica el índice y conserva el estado actual.

## Hora de los registros

Cuando el propietario comunique una actuación u observación sin indicar hora, registra como hora asumida la hora local de recepción de su mensaje en Atlantic/Canary. Obtén la hora del mensaje a partir de sus metadatos cuando estén disponibles. Si no están disponibles, consulta el reloj local al comenzar a procesar el mensaje y registra esa hora como aproximación de la hora de comunicación. Señala que la hora es asumida. Si el propietario proporciona o corrige la hora, usa la indicada y actualiza los registros relacionados. Si el mensaje sitúa el hecho en otro momento o con aproximación, conserva esa indicación.

## Cálculos en Operaciones

En cada entrada de Operaciones incluye los cálculos correspondientes a las lecturas o actuaciones registradas. Conserva el dato original y presenta por separado el resultado derivado, su fórmula o tabla, unidades, aproximación y supuestos. Indica las filas interpoladas y enlaza el método cuando corresponda. Sincroniza las fichas y el histórico con estos datos.

## Histórico de Veril

Ante preguntas sobre una fecha, evolución, actuación o medición, consulta el [histórico SQLite](operaciones/historico/README.md) junto con el grafo y verifica las entradas del diario pertinentes. Consulta `dia`, `operaciones --texto` o `mediciones` según la pregunta. Los días están indexados íntegramente y las series contienen una selección de lecturas verificadas; busca en el diario si la serie es incompleta o no devuelve resultados.

Registra las actuaciones y lecturas en el diario. Usa `python3 .tools/historico/historico.py registrar` para estructurar cada nueva lectura ya asentada, con la línea exacta como evidencia. Tras editar el diario o corregir el índice, usa `python3 .tools/historico/historico.py sincronizar`. Conserva muestra, unidad, método y evidencia de cada lectura, con sus límites o aproximaciones. Comprueba que la consulta afectada devuelve el dato y que el día coincide con el diario.

## Cerrar una edición

Desde la raíz del repositorio, ejecuta
`python3 .tools/documentacion/herramientas/localizar-enlaces.py --comprobar`. Cuando cambien los Markdown
de la edición, regenera el grafo según la [guía de la edición](.tools/documentacion/edicion.md#regenerar-el-grafo).
Recorre desde el índice o el grafo las consultas que motivaron el cambio.
Comprueba que se llega a la ficha, al apartado o a la unidad esperada y que
el texto permite resolver la consulta.

## Redacción

Registra directamente los datos que da el propietario. Cuando el dato venga de una foto, un catálogo, un sensor u otra fuente, indica cuál. Incluye la fecha cuando corresponda. Evita repetir lo que ya indica la etiqueta, la fecha o el estado. Explica una limitación cuando afecte a una decisión, una comparación o un procedimiento.
