# Mantenimiento del sistema

Las herramientas para limpieza manual se reúnen en [Limpieza manual](limpieza-manual/README.md).

La revisión de Veril relaciona cada tarea con una función visible. Anota qué se observó antes, qué se hizo y con qué evidencia se comprobó la recuperación. Si coinciden varias intervenciones, conserva el orden para poder interpretar el resultado.

## Calendario de mantenimiento

| Frecuencia prevista | Qué revisar |
| --- | --- |
| Diaria | Temperatura, nivel de S03 y del depósito, salida del retorno, movimiento en el display, copa y habitantes. |
| Semanal | Preparar y comprobar el agua de cambio. Revisar entrada del AIO, copa, bombas, depósitos visibles y sensores en la misma visita. |
| A mitad de semana | Contrastar el KH con la muestra anterior y situar los aportes documentados entre ambas. |
| Mensual | Contrastar el refractómetro con la referencia de 35 ppt. Limpiar el sensor del ATO, inspeccionar depósito, impulsores, conexiones y tuberías, y anotar el TDS de la salida RO/DI al producir agua. |
| Cada seis semanas | Revisar [Life Bio Fil](procesamiento/README.md#biofiltro-y-medios) según el volumen colocado. |
| Trimestral | Escalonar la limpieza de barril, bombas y espumador. Revisar la autonomía del SAI con la carga registrada. |
| Semestral | Revisar [plan ICP](../quimica/medicion/icp/README.md), series, objetivos químicos, aportes, respuesta de los habitantes e intervalos efectivos de mantenimiento. |

El calendario original sitúa el cambio semanal tras el apagado. La hora de cada cambio realizado queda en Operaciones, junto con las acciones y comprobaciones de ese día. [Cambio de agua y ciclo del barril](../quimica/condiciones-del-agua/preparacion-y-cambios/preparacion-y-control-del-agua-salada.md) · [Plan de medición](../quimica/medicion/procedimiento.md) · [Preparación y mantenimiento de RO/DI](../quimica/condiciones-del-agua/tds/sistema-ro-di/sistema-ro-di.md).

### Vuelta diaria y revisión semanal

- **Observación diaria.** Anota hora, sitio y origen manual o remoto. Compara los niveles de las cámaras con el mismo estado del retorno. Para los habitantes, compara con el mismo momento del fotoperiodo y registra acceso a la comida. [Prioridad ante un cambio biológico](../biologia/diagnostico-y-bioseguridad.md#prioridad-diagnóstica).
- **Antes de intervenir.** Toma las muestras previas y revisa suciedad del peine, entradas de bombas, copa y sensores. Conserva una vista inicial donde interese valorar la película. Las superficies aprovechadas por los pastadores pueden mantenerse.
- **Después de la reposición.** Anota volumen retirado y repuesto, niveles estabilizados, circulación, fugas, respuesta de los habitantes y equipos aún en pausa. En la pauta semanal la muestra posterior se prevé entre 30 y 60 min. Registra el intervalo real y compárala con la [predicción por mezcla](../quimica/medicion/interpretar-una-serie.md).
- **Entre visitas.** El estado de la película, la evolución del caudal y el paso por el filtro se comparan con una referencia equivalente. Una recarga del ATO, una caída de comunicación o un cambio de ajuste alteran la comparación.

### Revisiones de equipo

El contraste de refractómetro conserva el valor antes de cualquier ajuste y el posterior si se ajustó. Para el ATO observa el sensor y el nivel, y registra las recargas. En RO/DI, identifica la muestra de salida y la operación que la produjo. En el barril importa el volumen que entrega la manguera y el remanente con un montaje equivalente. Para el SAI, registra carga, tiempo y qué funciones se mantuvieron. [Supervisión y recuperación](supervision/README.md).

## Cuando cambia una función

| Hallazgo | Comprobación |
| --- | --- |
| La bomba consume pero sale menos agua | Revisar nivel, aspiración, tubo y boquilla. Si se mide caudal, anotar volumen, tiempo y ajuste con el mismo punto de recogida. [Caso de la Micra](circulacion/retorno.md#retorno-y-caudal-medido). |
| Cambia el nivel de una cámara | Comparar simultáneamente el display y las tres cámaras, el estado del retorno y los rellenos o retiradas. [Niveles y reposición](circulacion/nivel-y-reposicion.md#nivel-reposición-y-reinicio). |
| Cambia lo que recoge la copa | Comparar horas efectivas de marcha, volumen retirado, ajuste de aire y profundidad de inmersión. [Espumado en S02](procesamiento/README.md#espumado-en-s02). |
| Hay una alerta sin cambios visibles | Registrar hora y origen de la señal, marcar la última lectura válida y comprobar físicamente la función afectada. [Control térmico](../quimica/condiciones-del-agua/temperatura/control-termico.md) y [supervisión eléctrica](circulacion/supervision-de-equipos.md#alimentación-y-supervisión). |

La comprobación general de circulación se cerró con las observaciones de diciembre. Las observaciones de flujo local se utilizan cuando cambian la posición, el montaje o la respuesta de los organismos.

[Supervisión e incidencias](supervision/README.md) relaciona cada señal con la comprobación correspondiente.

## Comparar intervenciones e intervalos

El **05/12/2026** se limpió el filtro de entrada. El **16/12** se repitió, se cepilló la Mantis, se pasó el imán Tunze por manchas asociadas a Life Bio Fil y se hizo un cambio de **7,5 L** con parada y arranque de equipos. Los once días entre limpiezas indican el intervalo entre actuaciones. Para determinar si se restringió la entrada, sirven niveles simultáneos a ambos lados con el retorno en el mismo régimen y una observación del material retenido. Un cristal más claro puede facilitar la observación sin demostrar un cambio de caudal.

En un ejemplo simulado, unas cotas de 36 y 40 mm bajo el borde dan **4 mm** de desnivel. Con 33 y 47 mm el desnivel sube a **14 mm**. Si vuelve a 4 mm después de intervenir solo en la entrada, la recuperación apoya una restricción local. El desnivel se expresa en mm; para cuantificar caudal se usa volumen y tiempo.

Para ajustar una revisión, registra **última observación habitual → primera desviación → actuación → recuperación → visita posterior**. En tres ciclos ficticios con referencia de **300 L/h**, un descenso del 10 % se detectó a los días 60, 60 y 45. En los tres la visita anterior fue al día 30. El tercer ciclo tuvo una inspección adicional al día 45. La fecha de detección depende de la frecuencia de visita. Esa cifra del 10 % es la referencia del ejercicio. Si un ciclo recupera de 237 a 297 L/h, ha recuperado **60 de 63 L/h**, cerca del **95 % de la pérdida**, y ha vuelto al **99 % del inicial**.

Para interpretar una vuelta diaria, anota la hora y ubicación de lo observado y separa una lectura remota de la vista física. Si se hacen varias tareas, relaciona cada una con su resultado: entrada libre y niveles comparables, aspiración despejada y agua visible en la salida o cuello limpio y recogida por hora. La evaluación de un cambio de lógica o de equipo conserva también la versión, el objetivo y las alternativas que las observaciones permiten distinguir.

## Antes y después de una intervención

Fija una referencia repetible antes de actuar, comprueba el efecto inmediato y repite la observación en otra visita tras un intervalo conocido. Una limpieza puede dejar un filtro limpio sin demostrar por sí sola la recuperación del caudal. Si coinciden varias tareas, conserva el orden: por ejemplo, una limpieza del espumador y un cambio de agua pueden coincidir con una bajada de nitrato sin que se pueda atribuir el resultado a una sola acción.

El 19/10/2026 la Micra pasó de 120 a 306 L/h tras lavar el filtro y reinstalar la bomba: una recuperación inmediata de 186 L/h. El cambio a la Jebao el 31/10 inicia otra serie; los 9,74 W registrados en la toma son potencia, no una medida de caudal. El tiempo entre esas fechas no demuestra cuánto duró la mejoría. Los detalles están en [circulación](circulacion/retorno.md#retorno-y-caudal-medido).

## Ficha para comparar una intervención

Formula una pregunta concreta y qué decisión depende de ella. Por ejemplo, si reaparece un depósito, compara cuánto material se ve justo después de limpiar y 24 horas más tarde. Plantea dos explicaciones y qué resultado permitiría distinguirlas. Elige como referencia otra zona comparable, una sesión anterior del mismo equipo o un cálculo. Identifica como retrospectiva una explicación formulada después de ver los datos.

### Ficha para copiar

| Antes de comparar | Anotación |
| --- | --- |
| Pregunta y decisión que depende de ella | |
| Explicación A y resultado esperado | |
| Explicación B y resultado esperado | |
| Qué medir, con qué método, dónde y cuándo | |
| Referencia y condiciones comparables | |
| Qué resultado distingue las explicaciones y cuál queda abierto por resolución o visibilidad | |

| Fecha y hora | Zona o equipo | Método y fuente | Lectura original, unidad o imagen | Tiempo desde la tarea | Otros cambios observados |
| --- | --- | --- | --- | --- | --- |
| | | | | | |

Al cerrar la comparación, conserva el cálculo junto a los valores originales. Indica qué explicación gana apoyo, qué alternativas siguen abiertas, qué se decidió o propuso y qué dato posterior podría cambiar la conclusión. Las lecturas y acciones quedan en su registro fechado.

### Ejemplos resueltos y referencias

| Caso | Qué comparar |
| --- | --- |
| [Cambio de agua del 16 de diciembre](../quimica/medicion/interpretar-una-serie.md#caso-cambio-del-16-de-diciembre) | Distingue la predicción tras mezclar y la lectura tomada horas después. |
| [Aportes de Easybooster](../quimica/medicion/interpretar-una-serie.md#caso-evaluar-aportes) | Ordena la luz, la apertura, el aporte y la observación antes de atribuir un efecto. |
| [Historial de la sonda y el Rowenta](../quimica/condiciones-del-agua/temperatura/control-termico.md#leer-el-historial-del-controlador) | Conserva la última actualización numérica y el último mensaje. |
| [Detrito y apertura de los zoas](../biologia/coraliformes/zoanthus/README.md#medir-apertura-y-crecimiento) | Compara la misma base y la vecina. Revisa encuadre y fase de luz al contar. |
| [Material que vuelve a acumularse](circulacion/movimiento-del-display.md#interpretar-un-depósito-nuevo) | Contrasta la imagen nada más limpiar con la posterior y con una zona vecina. |
| [Repetir una medida de luz](iluminacion/mapa-de-luz.md#caso-de-repetición-por-puntos) | Usa el mismo punto y perfil y distingue la lectura original del valor redondeado. |
| [Cambio de rendimiento del retorno](circulacion/retorno.md#interpretar-un-cambio-de-caudal) | Mantén equivalentes la bomba, salida, ajuste y altura para comparar caudales. |
