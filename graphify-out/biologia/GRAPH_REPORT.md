# Biología de Veril · grafo y comparación

[Vista interactiva](graph.html) · [Grafo consultable](graph.json) · [Comparación reproducible](comparacion.json)

## Alcance

| Indicador | Grafo antiguo, recorte biológico | Grafo actual de Biología |
| --- | ---: | ---: |
| Markdown del ámbito | 297 | 109 |
| Nodos | 3.198 | 807 |
| Aristas | 4.345 internas del recorte | 1.112 |
| Contexto de otras áreas | Incluido cuando forma parte del recorte | 18 documentos enlazados |
| Imágenes como nodos | — | 41 |
| Fichas generales y de unidad con imagen | — | 39 de 39 |

El grafo antiguo es el snapshot de Graphify en la raíz, construido sobre `d7c6c49`. El recorte incluye la antigua Verilpedia de Biología, inventario, planes de proliferación y los orígenes editoriales registrados de las fichas actuales. El grafo nuevo contiene todo el Markdown de Biología, las páginas externas al área enlazadas directamente y las imágenes que se muestran en los documentos. Las cifras de nodos y aristas describen estructura. La diferencia de tamaño refleja un catálogo histórico más amplio frente a la selección de Veril y no mide calidad ni porcentaje de migración.

La extracción es estructural. Una arista de imagen acredita el enlace al archivo, no una identificación a partir de sus píxeles. Las ubicaciones propuestas proceden de una tabla fechada para 2027; el jardín de zoas en Z01 está marcado como registrado. El índice llega a los 108 documentos de contenido. El archivo de instrucciones `AGENTS.md` se aplica al entrar en el área.

## Rutas comparadas

Cada salto cruza de un documento a otro siguiendo una relación dirigida. En el grafo antiguo, una referencia entre encabezados se proyecta a sus documentos. Se eligieron seis recorridos para comparar tareas concretas.

| Consulta | Grafo antiguo | Grafo actual |
| --- | ---: | ---: |
| Índice de Biología → pez payaso | 3 | 2 |
| Ficha de zoas → unidad Corona | 2 | 1 |
| Seguimiento de zoas → mapa de luz | 2 | 1 |
| Producto Lunaqua Tisbe → grupo inoculado | 1 | 1 |
| Equipo de limpieza → ficha de Cerithium | 3 | 1 |
| Life Bio Fil → ciclado | 1 | 1 |

Cuatro rutas se acortaron y dos recuperaron el salto directo que tenían antes. Al empezar, el nuevo grafo general daba dos saltos a Tisbe y seis de Life Bio Fil al ciclado. En el recorte de Biología, el segundo recorrido ni siquiera quedaba conectado con el documento de destino. Las fichas ya incluyen los enlaces sustentados por el registro.

Consultas de ejemplo:

- **«zoa pox Corona».** Devuelve el apartado de diagnóstico y la ficha de Corona, con conexión a la ficha general y a su recorte. La proximidad en la consulta no atribuye zoa pox al individuo.
- **«gorgonia septiembre Z03».** Devuelve propuesta de septiembre, ficha y El Lomo. La propuesta conserva el requisito de confirmar que la pieza es fotosintética.
- **«Lunaqua Copépodos vivos Tisbe sp.» → «liv-0006».** Un salto explícito `inoculado_como`. El envase es una unidad de producto y el grupo del acuario una unidad biológica.

## Qué completaría a continuación

1. **Salud y bioseguridad.** La ficha de zoas ya reúne el caso de zoa pox y existe una guía de recepción. Del atlas aún merece integrarse el material de plagas de zoántidos, SPS y LPS y una consulta común para Aiptasia y evolución del tejido. Priorizar signos que se distinguen en fotos, qué observar y cuándo aislar.
2. **Películas y proliferaciones.** Ya hay un método de seguimiento de la cobertura. Falta una guía práctica que contraste diatomeas, cianobacterias y dinoflagelados junto a ese método. Mantener el nivel de identificación que permita la evidencia.
3. **Zonas con detalle.** El grafo ya conecta los candidatos con mes, zona y criterio. Las 13 fichas originales de zona conservan detalle de relieve, ocupación, flujo, accesos y vistas. El siguiente paso es incorporar el detalle útil por zona a la edición nueva y enlazarlo con la propuesta y el mapa de luz. Empezaría por Z01, Z03 y Z04.
4. **Bacteriana.** Los productos y su uso ya están documentados. Conviene sintetizar el conocimiento del atlas sobre oxidación de amonio y nitrito, heterótrofos y desnitrificación. El valor está en relacionar mecanismo y lectura medible, conservando el ciclado y las magnitudes químicas como referencias.
5. **Registro temporal y red trófica.** El grafo lleva a fichas, fotos y criterios, pero las observaciones todavía se consultan principalmente en prosa. Estructurar hechos fechados y recursos compartidos con relaciones que distingan consumo observado de dieta esperada facilitaría consultas como el último avistamiento de Stroll o quién comparte biofilm.
6. **Catálogo de alternativas.** Los 209 documentos antiguos sin correspondencia registrada incluyen alternativas, conocimientos amplios y fichas de zona. No son 209 huecos en la documentación de animales de Veril. Conviene decidir qué extractos aportan a una consulta real y conservar el resto como atlas histórico.

La lista completa de orígenes sin correspondencia está en [comparacion.json](comparacion.json). El alcance de este informe se limita a fuentes locales y al grafo histórico existente.
