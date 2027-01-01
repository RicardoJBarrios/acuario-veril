# Operaciones de Veril

Si el propietario comunica un hecho sin hora, se registra como hora asumida la hora local de recepción del mensaje, tomada de los metadatos o, si no están disponibles, del reloj local al comenzar a procesarlo, según la regla de [AGENTS.md](../AGENTS.md#hora-de-los-registros).

Cada entrada incluye sus lecturas originales y los cálculos derivados pertinentes, con fórmula o tabla, unidades y aproximaciones.

[Inicio](../README.md) · [Casos prácticos](../README.md#casos-por-tema)

Cada mes reúne las actuaciones y observaciones por día. El selector de fechas de cada mes lleva directamente a la entrada diaria. Las evidencias enlazadas desde cada entrada se consultan en las fichas del tema correspondiente. Para seguir un proceso, compara las fechas de una misma fila antes de consultar el caso práctico.

[Consultar el histórico SQLite](historico/README.md) para filtrar días y lecturas por fecha, magnitud, muestra e instrumento.

## Diario de 2027

[Enero](2027/01.md)

## Diario de 2026

[Septiembre](2026/09.md) · [Octubre](2026/10.md) · [Noviembre](2026/11.md) · [Diciembre](2026/12.md)

## Seguir un proceso

| Pregunta | Fechas que conviene comparar | Para aprender |
| --- | --- | --- |
| ¿Qué cambió al recuperar el nivel del retorno? | [Bomba parcialmente descubierta](2026/09.md#dia-05) → [Reposición y observación](2026/09.md#dia-06) | [Interpretar las microburbujas](../sistema/supervision/README.md#qué-mirar-ante-una-incidencia) |
| ¿Qué pasa al reponer con agua salada? | [Reposiciones](2026/09.md#dia-13) → [Refractómetro](2026/09.md#dia-20) → [Sustitución con agua desionizada](2026/10.md#dia-03) | [Evaporación y reposición](../sistema/circulacion/README.md) |
| ¿Por qué arrancó la refrigeración? | [Lectura antigua](2026/09.md#dia-22) → [Sensor ambiental](2026/09.md#dia-23) → [Estado corregido](2026/09.md#dia-24) | [Reconstruir la orden](../quimica/condiciones-del-agua/temperatura/control-termico.md) |
| ¿Qué confirmó la revisión de la toma? | [Función temporizada y límites de protección](2026/09.md#dia-29) | [Comparar pantalla y salida](../sistema/supervision/README.md#qué-mirar-ante-una-incidencia) |
| ¿Qué se probó tras romperse la tapa del soporte? | [Rotura](2026/10.md#dia-11) → [Probetas](2026/10.md#dia-13) → [Columnas](2026/10.md#dia-15) → [Colocación](2026/11.md#dia-30) | [Distinguir la pieza y el conjunto](../sistema/README.md#piezas-impresas) |
| ¿Qué acredita un mensaje de la sonda? | [Dos mensajes con el mismo valor](2026/09.md#dia-24) → [Comprobación del climatizador](2026/09.md#dia-27) | [Automatización](../quimica/condiciones-del-agua/temperatura/control-termico.md) |
| ¿Mejoró el caudal al cambiar de bomba? | [Limpieza y recogidas](2026/10.md#dia-19) → [Sustitución](2026/10.md#dia-31) → [Ajuste 4 de 8](2026/12.md#dia-29) | [Identificar la bomba medida](../sistema/circulacion/README.md) |
| ¿Cómo seguir un test fuera de escala? | [Primera dilución](2026/10.md#dia-25) → [Dos diluciones](2026/11.md#dia-01) → [Sin diluir](2026/11.md#dia-03) | [Contrastar lecturas](2026/11.md) |
| ¿Qué permitió cerrar el ciclado? | [Primera carga](2026/10.md#dia-12) → [Segunda carga](2026/11.md#dia-07) → [Intervalo](2026/11.md#dia-10) → [Cierre](2026/11.md#dia-18) | [Respuesta del sistema](2026/11.md) |
| ¿Qué ha cambiado desde el cierre del ciclado? | [Cierre](2026/11.md#dia-18) → [Medios y calefacción](2026/11.md#dia-30) → [Entrada de zoas](2026/12.md#dia-16) → [Respuesta a la luz](2026/12.md#dia-20) | [Valorar otra incorporación](../biologia/seleccion-y-recepcion.md) |
| ¿Qué organismos llegaron con la roca y cuáles se añadieron? | [Roca viva](2026/11.md#dia-19) → [Inoculación](2026/11.md#dia-20) → [Actividad observada](2026/11.md#dia-22) | [Microfauna](../biologia/microfauna/README.md#incorporar-y-observar-microfauna) |
| ¿Qué explica que el cristal estuviera más despejado? | [Pastoreo](2026/11.md#dia-19) → [Inicio de aportes](2026/11.md#dia-20) → [Actividad y película](2026/11.md#dia-28) → [Limpieza](2026/12.md#dia-02) | [Reconstruir ocho días de alimentación](../biologia/microfauna/README.md#incorporar-y-observar-microfauna) |
| ¿Qué cambió en la roca con esponjas? | [Entrada de la roca](2026/11.md#dia-19) → [Filamentos blancos](2026/12.md#dia-20) | [Seguir el borde del manto](../biologia/microfauna/esponjas/unidad-liv-0008-esponjas.md) |
| ¿Cómo distinguir el efecto de la mezcla del estado del acuario? | [Prueba de sal](2026/12.md#dia-06) → [Cambio con otra sal](2026/12.md#dia-11) → [Nueva mezcla](2026/12.md#dia-15) → [Comparación de muestras](2026/12.md#dia-16) → [Antes del siguiente cambio](2026/12.md#dia-23) | [Comparar predicción y resultado](2026/12.md) |
| ¿Qué luz recibieron los zoas? | [Mapa previo](2026/11.md#dia-21) → [Incorporación](2026/12.md#dia-16) → [Programa](2026/12.md#dia-17) → [Respuesta observada](2026/12.md#dia-20) → [Extensión de los zoas](2026/12.md#dia-22) → [Azul 55](2026/12.md#azul-55) → [Revisión del 27](2026/12.md#dia-27) | [Cruzar fotos y mapa](../biologia/coraliformes/zoanthus/README.md#llegadas-y-referencia-visual) |
| ¿Cuándo conviene volver a revisar la entrada? | [Limpieza del filtro](2026/12.md#dia-05) → [Limpieza junto con otras tareas](2026/12.md#dia-16) → [Limpieza de la entrada del sump](2026/12.md#dia-23) | [Comparar el paso del agua](../sistema/mantenimiento.md#vuelta-diaria-y-revisión-semanal) |
| ¿Cuánta agua salió del depósito del ATO? | [Llenado a 15 L](2026/11.md#dia-05) → [Recarga](2026/11.md#dia-21) → [Llenado a 13,5 L](2026/12.md#dia-04) | [Reconstruir el balance](../sistema/circulacion/README.md) |
| ¿Cómo influyen las pausas del espumador? | [Parada tras el cambio](2026/12.md#dia-11) → [Encendido](2026/12.md#dia-12) | [Calcular cuánto recoge por hora](../sistema/procesamiento/README.md) |
| ¿Cuándo empezó a producir agua el RO/DI? | [Recepción del RO6CB](2026/09.md#dia-24) → [Instalación y primera lectura](2026/12.md#dia-29) | [Configuración del RO/DI](../quimica/condiciones-del-agua/tds/sistema-ro-di/sistema-ro-di.md#circuito-previsto) |
| ¿Qué dosis se administraron realmente? | [Día 16](2026/12.md#dia-16) · [17](2026/12.md#dia-17) · [18](2026/12.md#dia-18) · [19](2026/12.md#dia-19) · [20](2026/12.md#dia-20) · [21](2026/12.md#dia-21) · [22](2026/12.md#dia-22) · [23](2026/12.md#dia-23) · [24](2026/12.md#dia-24) · [25](2026/12.md#dia-25) · [26](2026/12.md#dia-26) · [27](2026/12.md#dia-27) · [28](2026/12.md#dia-28) · [29](2026/12.md#dia-29) | [Evaluar aportes](../biologia/dimension-biologica.md) |

## Cómo leer los datos

- Las actuaciones, observaciones y lecturas proceden del relato del propietario salvo indicación de otra fuente. Las horas son de Canarias salvo mención expresa de UTC.
- **HA** indica telemetría de Home Assistant. La sonda de agua es `off-sns-05` y la toma asignada actualmente al retorno es `off-act-04`, según la correspondencia comunicada por el propietario el 26/12/2026. La hora de consulta puede ser posterior a la última actualización.
- **≈** indica aproximación. Un intervalo conserva los límites comunicados. Una raya en una tabla indica que esa casilla carece de dato. Cuando la observación omite la unidad, se indica la escala de referencia por separado.
- La posición final del émbolo y el resultado del test ocupan campos distintos. El [Hanna HI736](../quimica/nutrientes-y-ciclo-del-nitrogeno/fosfato/fosfato.md) mide fósforo en ppb. El fosfato en ppm se calcula aparte.
- Una compra, una instalación y una comprobación pueden tener fechas diferentes. Las observaciones de cada fecha conservan el conocimiento de ese momento. Para consultar las identificaciones y recuentos revisados, abre el [inventario de habitantes](../biologia/README.md#unidades-registradas).

## Unidades de los tests Salifert

| Test y tabla del kit | Unidad en el diario | Cómo interpretar la lectura |
| --- | --- | --- |
| [Amoníaco total](../quimica/nutrientes-y-ciclo-del-nitrogeno/amonio/salifert-ammonia-profi-test/salifert-ammonia-profi-test.md#tabla-de-lectura) | mg/L de NH₃ + NH₄⁺ | La carta mide el total. La abreviatura «NH₃» de algunos registros no demuestra que se midiera la fracción libre. |
| [Nitrito](../quimica/nutrientes-y-ciclo-del-nitrogeno/nitrito/salifert-nitrite-profi-test/salifert-nitrite-profi-test.md#tabla-de-lectura) y [nitrato](../quimica/nutrientes-y-ciclo-del-nitrogeno/nitrato/salifert-nitrate-profi-test/salifert-nitrate-profi-test.md#tabla-de-lectura) | mg/L de NO₂⁻ o NO₃⁻ | Las cartas indican «ppm (mg/L)». Se conserva la cifra. En una dilución se distinguen la lectura de la mezcla y la estimación del acuario. |
| [Alcalinidad](../quimica/sistema-carbonato/alcalinidad/salifert-carbonate-hardness-alcalinity-profi-test/salifert-carbonate-hardness-alcalinity-profi-test.md#tabla-de-lectura) | dKH | La jeringa se lee en mL. La tabla también expresa la alcalinidad en meq/L. |
| [Calcio](../quimica/sistema-carbonato/calcio/salifert-calcium-profi-test/salifert-calcium-profi-test.md#tabla-de-lectura) y [magnesio](../quimica/sistema-carbonato/magnesio/salifert-magnesium-profi-test/salifert-magnesium-profi-test.md#tabla-de-lectura) | ppm | La equivalencia en mg/L se calcula multiplicando por 1,023 con la densidad de referencia del fabricante de 1,023 kg/L. |
| [pH](../quimica/sistema-carbonato/ph/salifert-ph-profi-test/salifert-ph-profi-test.md#tabla-de-lectura) | Sin unidad | Se conserva el valor o intervalo leído en la carta. |

Por ejemplo, el [16 de diciembre](2026/12.md#dia-16) la jeringa de calcio de Veril marcó **0,18 mL**. La tabla da **410 ppm**, equivalentes a **419,43 mg/L** con la densidad de referencia. El nitrato de la noche, **16 ppm** en la escala Salifert, se expresa directamente como **16 mg/L**.

Las unidades de las [series de ciclado](../quimica/nutrientes-y-ciclo-del-nitrogeno/ciclado/seguimiento-del-ciclado.md#seguimiento-y-resumen-de-mediciones) permiten completar las observaciones abreviadas. El propietario confirmó que midió el nitrato con Salifert el 10, el 18 y el 28 de noviembre y el 5 de diciembre. En otras rondas sin método identificado, la unidad editorial se señala junto a la lectura. Las tiras Tetra y el medidor de TDS conservan sus propias escalas.
