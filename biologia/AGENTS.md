# Biología en la edición de trabajo

- Lee primero el README del grupo afectado y consulta inventario, criterios, escenarios y plan vigente antes de cambiar estados.
- Distingue presencia observada, inoculación comunicada, propuesta, alternativa y decisión cerrada.
- Registra directamente la ubicación, los recuentos y los rasgos observados. Cita la fuente cuando procedan de una foto, un catálogo u otra referencia.
- Mantén en el README del grupo la composición, criterios, alternativas y condiciones transversales. Crea una carpeta de taxón solo para habitantes incorporados o selecciones futuras explícitas.
- En cada carpeta de taxón conserva una sola ficha biológica compilada en `ficha-general.md`. Integra en ella la Verilpedia, los estudios pertinentes y la aplicación a Veril. Sitúa junto a la ficha las fotos y las fichas de unidades reales. El README sirve de entrada y reúne el estado y la navegación.
- Si Verilpedia solo tiene una ficha de género o grupo, indica ese alcance en la ficha nueva y conserva como provisional cualquier identificación más específica. Si falta una ficha de origen, redacta la ficha compilada con las fuentes disponibles. Indica qué parte de los cuidados procede de datos de género o grupo.
- Cada ficha biológica lleva una imagen. Para las incorporaciones previstas, elige una referencia que se parezca al ejemplar de proliferación en especie, forma y, cuando se haya elegido, color. En habitantes registrados, da prioridad a las fotos de Veril. Identifica el origen de la imagen y distingue fotografía de catálogo, comparación y evidencia de la unidad.
- Copia a la carpeta solo imágenes locales pertinentes y conserva su crédito/licencia. Una imagen de otra especie se marca como comparación; una foto editada no se usa como prueba de color o identificación.
- Usa las mismas secciones en las fichas de unidad: Identificación y procedencia; Hábitat y alimentación; Observaciones y seguimiento; Evidencia y pendientes. No rellenes con datos desconocidos.
- Los enlaces locales deben resolver dentro de la edición de Veril. Si falta una página, texto «(enlace pendiente)» y registro en `.tools/documentacion/migracion/referencias-pendientes.json`. No enlaces a documentos externos del repositorio.
- Conserva nombres comerciales como nombres comerciales, identificación taxonómica con su grado de certeza y recuentos tal como se comunicaron.
- Registra cada copia en `.tools/documentacion/migracion/origen.json`; para integrar un documento dentro de otro, registra documento y ancla en `.tools/documentacion/migracion/origenes-integrados.json`. Archiva originales en `privado/archivo-raiz-veril/old/` solo después de comprobar que su contenido necesario está incorporado.

- Aplica la [plantilla avanzada de ficha biológica](../.tools/documentacion/biologia/plantillas/ficha-biologica.md) en todas las fichas generales.

- Actualiza el [calendario común](incorporaciones/README.md#calendario-de-2027) cuando cambie el mes, la zona o la selección de una incorporación. Las fichas de especie desarrollan la selección y sus condiciones. Las de zona describen el emplazamiento y sus límites. Usa el enlace al calendario para evitar repetir la tabla completa.

- En cada ficha, documenta o enlaza la razón de selección, la función en Veril, la red trófica, la comparación con alternativas y el procedimiento de aclimatación aplicable. Mantén las decisiones en su fuente común y enlaza directamente.

- Conserva las alternativas en la comparativa del grupo, con vínculo a Conocimiento, motivo de reserva y criterio para reconsiderarlas. Desde cada ficha elegida enlaza su comparación concreta. Las sustituciones entre zonas explican qué otra plaza cambia.

- En los README de Biología, resume la composición vigente y el plan previsto pertinente para ese grupo o taxón; enlaza el calendario común como autoridad de fechas, condiciones y secuencia. Distingue lo incorporado, lo previsto y lo opcional. Al cambiar una selección, sincroniza los README afectados y evita reproducir tablas completas del calendario sin necesidad.

- Aplica la ficha técnica de la plantilla a cada taxón. Usa las referencias de mantenimiento más específicas disponibles, evalúa qué rasgos influyen en elección y cuidados, y documenta procedencia, talla medida y peculiaridades del ejemplar en su unidad.
