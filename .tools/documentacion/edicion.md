# Diseño editorial de Veril

El objetivo es que un agente llegue a la autoridad de un dato con pocos saltos y pueda explicar de dónde sale. La portada ofrece rutas por intención. Cada área tiene un índice breve, cada asunto apunta a una ficha principal y las referencias cruzadas abren las fuentes que completan el contexto.

| Tipo de consulta | Primera fuente | Otras conexiones |
| --- | --- | --- |
| Qué significa un valor | Ficha del parámetro | Referencias adoptadas, métodos, serie histórica |
| Cómo ejecutar una tarea | Procedimiento | Equipo, condiciones, registro de ejecución |
| Qué ocurrió y cuándo | Entrada del diario | Evidencia, medición, operaciones relacionadas |
| Qué está vigente o previsto | Decisión o plan que lo establece | Fundamento, criterios y estado |
| Qué es un organismo o producto | Ficha de conocimiento | Aplicación en Veril, inventario o procedimiento |

## Lo que mostró el grafo original

Química compartía comunidad con productos, operaciones y cambios de agua. Esas conexiones ayudan a investigar, pero al responder «¿cómo mido el amonio?» interesa abrir primero el parámetro y su método. La edición conserva esa ruta como una relación explícita. Los enlaces a diario y catálogo siguen disponibles en las fichas y cada copia identifica su original.

El mapa de correspondencias `.tools/documentacion/migracion/origen.json` registra de dónde se incorporó cada copia. Las áreas reorganizadas y sus fuentes de trabajo se consultan dentro de la edición. Los temas que aún no tienen contenido útil en esta edición se marcan como enlaces pendientes.

## Criterios para ampliar la documentación

1. Partir de las consultas reales y usar el grafo anterior para localizar documentos que se citan entre sí.
2. Elegir la ficha que gobierna cada hecho y mantener su evidencia, límites y enlaces al moverla.
3. Crear un índice breve con las rutas principales. Conservar accesos transversales cuando respondan a una consulta distinta.
4. Regenerar el grafo y recorrer ejemplos concretos. En Química, probar un método, una referencia de maduración y una medición fechada.

El grafo se construye con el extractor Markdown de Graphify. Las relaciones editoriales se extraen de los índices y se distinguen de los enlaces generales. Cada incorporación se redacta o adapta para su carpeta temática. Los destinos que aún no están listos constan en `.tools/documentacion/migracion/referencias-pendientes.json`.

## Regenerar el grafo

Desde la raíz del repositorio, ejecuta `"$(cat .tools/graphify-out/.graphify_python)" .tools/documentacion/herramientas/generar-grafo.py` y después `(cd .tools && graphify export html)`. La extracción se limita a los Markdown de la edición local.

## Organizar por tema

Cada tema reúne en su carpeta los fundamentos, su aplicación en Veril, los métodos, los productos, las unidades y los procedimientos propios. El índice del tema ofrece las entradas según la consulta. Los registros fechados permanecen en Operaciones y los casos se consultan en sus fichas temáticas o desde el [índice de casos](../../README.md#casos-por-tema).

## Grafo de Biología

Desde la raíz, regenera primero el grafo general como se indica arriba. Ejecuta a continuación `"$(cat .tools/graphify-out/.graphify_python)" .tools/documentacion/herramientas/generar-grafo-biologia.py`. La salida queda en `.tools/graphify-out/biologia/` y contiene el grafo HTML, el JSON para consultar con Graphify y la comparación reproducible en `comparacion.json`.

El grafo incorpora todos los Markdown de Biología, los adjuntos visuales que aparecen en las fichas y las páginas de contexto enlazadas directamente. Las imágenes se indexan como archivos citados. Las ventanas de incorporación y las zonas salen del [calendario común](../../biologia/incorporaciones/README.md#calendario-de-2027). Las relaciones de ubicación distinguen las propuestas del jardín ya registrado. Para hacer una consulta, usa `graphify query "zoa pox Corona" --graph .tools/graphify-out/biologia/graph.json`.

Las fichas de peces enlazan con su dieta aplicada, su alimento previsto, su guía sanitaria y la cuarentena mediante relaciones propias. Las imágenes de catálogo están identificadas en el grafo. En el grafo general, cada nodo fechado incluye el comando para abrir el día en el [histórico SQLite](../../operaciones/historico/README.md).

Comprueba los enlaces y los destinos de procedencia con `python3 .tools/documentacion/herramientas/localizar-enlaces.py --comprobar`. El mapa de copias se comprueba por su ruta en la edición actual y el de integraciones por su documento y sección.

## Consultar el grafo y la navegación

El [grafo general](../graphify-out/graph.html) ofrece la vista por comunidades. Usa el JSON para consultar nodos concretos. Desde la raíz del repositorio puedes buscar páginas y encabezados con `python3 .tools/documentacion/herramientas/navegar.py buscar "tema"` y ver los vínculos con `python3 .tools/documentacion/herramientas/navegar.py ver estado-del-sistema.md --referencias`.
