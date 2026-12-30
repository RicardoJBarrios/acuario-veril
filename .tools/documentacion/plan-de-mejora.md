# Plan de mejora de Veril

La [portada](../../README.md) orienta la consulta. Cada ficha conserva el contenido necesario para su función, y el grafo enlaza la decisión, su aplicación y su evidencia. El diario conserva los hechos fechados y SQLite los hace consultables en serie.

| Etapa | Trabajo | Por qué | Comprobación |
| --- | --- | --- | --- |
| Peces | Dar un punto de entrada a la composición y enlazar desde cada especie su alimentación en Veril, productos, salud, cuarentena, fotos y unidades. El calendario conserva las ventanas por fecha. | Permite pasar de la pregunta sobre población a una acción o condición concreta. Las imágenes de referencia y las fotos de ejemplares cumplen funciones diferentes. | Llegar en un salto desde la ficha al plan de alimentación, la guía sanitaria y la cuarentena. Acceder a las ventanas por especie y a la ficha del alimento. |
| Agua y RO/DI | Reunir en la carpeta de preparación una entrada común, la mezcla y estación, la ejecución del cambio y los casos. Conservar la fórmula en la ficha de la sal y las mediciones de cada tanda en Operaciones. Enlazar la instalación y la toma de TDS desde el procedimiento. | Permite distinguir preparación, ejecución y evaluación. Conserva el valor calculado, el añadido y el medido como datos de naturaleza distinta. | Comparar el ensayo del 30/12, encontrar el punto de medida instalado y comprobar el alcance de cada ancla. |
| Navegación y grafo | Dar contexto a encabezados homónimos del grafo y relaciones explícitas a alimentación, producto, salud, imágenes, propuesta, evidencia y unidad. Enlazar los organismos con su uso o zona cuando proceda. | Facilita la consulta dirigida sin perder las secciones habituales de las fichas. | Comprobar consultas de peces, un animal presente, la Cornisa, el RO/DI y un instrumento. |
| Herramientas, plantillas y procedencia | Situar cada calculadora junto a sus datos, las herramientas transversales junto a la guía de edición y las plantillas en la subruta de su tema. Mantener los comandos anteriores como entradas de compatibilidad. Revisar destinos, anclas y referencias pendientes. | Hace visible qué documento alimenta a cada herramienta y evita perder la trazabilidad al mover una ficha. | Ejecutar los comandos desde la raíz, comprobar enlaces y revisar los registros de procedencia. |
| Histórico SQLite | Crear una base local en Operaciones. Indexar íntegramente los días del diario. Incorporar mediciones estructuradas con literal, fecha, fuente, muestra, magnitud, unidad, instrumento cuando conste, intervalo o aproximación y lectura de jeringa cuando exista. Mantener consultas de histórico y acceso a la fuente. | SQLite permite filtrar, ordenar y comparar series. El grafo permite encontrar el parámetro, el instrumento, la operación y la explicación. | Reimportar sin duplicados, probar consultas por día, periodo, muestra y parámetro y cotejar las filas con el diario. |

## Autoridad y mantenimiento del histórico

El Markdown de Operaciones es la autoridad para los registros de Veril. La base se reconstruye a partir del diario y de una selección de lecturas estructuradas verificadas contra esos textos. Cada lectura apunta al día y a su evidencia literal. Una lectura sin unidad, instrumento o momento documentado conserva ese campo vacío. Las conversiones y las referencias se consultan en Química y el grafo. Las filas de muestras diferentes y los métodos alternativos de una misma toma se pueden consultar por separado.

Para añadir una operación, se registra el hecho en el diario. Para que una lectura se pueda filtrar como serie, se añade al índice de mediciones con su evidencia y después se regenera la base. El registro completo de cada día sigue disponible desde SQLite aunque un pasaje aún esté pendiente de estructurar. La base es un artefacto local regenerable. El índice de mediciones y sus enlaces permiten revisarla sin editar el binario.

## Secuencia de ejecución

1. Reorganizar Peces y el procedimiento de agua. Conservar o redirigir las anclas de entrada.
2. Situar herramientas y metadatos junto a sus normas y corregir la trazabilidad.
3. Construir el histórico y vincular sus consultas desde Operaciones, Química y los nodos de fecha.
4. Regenerar las salidas y validar las rutas, las fuentes y las consultas indicadas arriba.

## Resultado

- [Peces](../../biologia/peces/README.md) reúne la selección y enlaza las fichas, el calendario y las alternativas. Desde la ficha de cada elegido, la dieta, el producto previsto, la salud y la cuarentena están a un salto en el grafo.
- [Preparación y cambios](../../quimica/condiciones-del-agua/preparacion-y-cambios/README.md) distingue la preparación de la mezcla, la ejecución del cambio y la interpretación de casos.
- El [histórico](../../operaciones/historico/README.md) incluye 80 días completos y 306 lecturas estructuradas con evidencia en el diario. Se comprobó la reconstrucción, el alta de una lectura y el rechazo de duplicados en una copia de prueba.
- La [guía de edición](edicion.md) reúne los comandos de regeneración y validación. La comparación del grafo biológico queda en `.tools/graphify-out/biologia/comparacion.json`.
