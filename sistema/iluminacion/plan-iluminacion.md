# Plan de iluminación de Veril

La [progresión de seis etapas](#progresión-de-azul-45-a-arrecife-75) parte de
[Azul 45, creado el 17 de diciembre](../../operaciones/2026/12.md#dia-17).
El [22 de diciembre a las 10:23](../../operaciones/2026/12.md#azul-55) el propietario cambió a **Azul 55** (etapa 2). El objetivo
es **Arrecife 75 con diez horas**. La [respuesta de los cuatro grupos](#cuándo-avanzar)
orienta cada revisión del [calendario](#duración-prevista).

El [mapa de noviembre](mapa-de-luz.md#mapa-de-ppfd) se levantó antes de incorporar los
zoas. Sus valores sirven para estimar la luz en la roca. El seguimiento de
cada base empieza con la [incorporación del 16 de diciembre](#aclimatación-lumínica-de-los-zoas-incorporados-el-16-de-diciembre).

[Ajustes en myAI](#canales-de-cada-perfil) · [Respuesta del acuario](#qué-observar-en-el-conjunto-de-veril) · [Por qué este espectro](#arrecife-75-como-objetivo-final-propuesto) · [Comparar horarios](#fotoperiodo-y-dosis-diaria) · [Medir la luz](procedimiento-de-medicion.md)

## Aclimatación lumínica de los zoas incorporados el 16 de diciembre

Los [cuatro frags `liv-0010` a `liv-0013`](../../biologia/coraliformes/zoanthus/README.md#llegadas-y-referencia-visual)
comparten una roca baja junto al cristal frontal. En las fotos de la
incorporación se ven pólipos retraídos. El [17 de diciembre](../../operaciones/2026/12.md#dia-17)
el propietario comunicó buena apertura y una exposición previa de
90 µmol·m⁻²·s⁻¹.

En Z01 · La Baja, el [mapa](mapa-de-luz.md#mapa-de-ppfd) recoge lecturas
directas de 25 con Azul 25 y 70 con Azul 75 y Arrecife 75. Para Arrecife 75,
el factor orientativo de 1,25 da 87,5, redondeado a **≈90 µmol·m⁻²·s⁻¹**.
La coincidencia con la cifra de procedencia no permite igualar las dosis
diarias ni asignar ese valor a cada pólipo.

## Progresión de Azul 45 a Arrecife 75

El plan combina **seis etapas y cinco cambios**. La etapa 1 corresponde
al programa creado el 17 de diciembre. La etapa 2 corresponde al cambio a Azul 55. Las etapas 3–6 son propuestas. La tabla describe los horarios previstos y las dosis modeladas.

El [20 de diciembre](../../operaciones/2026/12.md#dia-20) el propietario observó
buena apertura, coloración y estiramiento hacia la luz, sobre todo en Fruit
Loops. En las [fotos del 22 a las 09:49](../../biologia/coraliformes/zoanthus/README.md#fotografías-antes-del-encendido-del-22-de-diciembre),
antes del encendido, los cuatro pólipos de Fruit Loops ya muestran los discos
abiertos y las columnas alargadas. Rasta presenta menor apertura en esa toma.

El propietario confirmó el 27 de diciembre que el horario actual de Azul 55
está configurado de **09:00 a 17:00**, con rampas de **1 h**. La etapa 3 de la
tabla siguiente conserva el horario propuesto anteriormente, de **10:00 a
18:00** con rampas de **1 h 20 min**; la fecha de aplicación del horario actual
no consta, así que las fechas de avance son referencias de planificación.

Para comparar **Azul 45 y Azul 55**, el plan mantiene el mismo horario.
Así se puede observar cómo cambia la extensión durante la meseta al aumentar
la intensidad. El estiramiento por sí solo no demuestra falta de luz. El fotoperiodo de procedencia es desconocido.

| Etapa | Perfil | Encendido–apagado | Total | Cada rampa | Meseta | Duración de la meseta | Tiempo equivalente al pico | DLI sin factor | DLI ×1,25 | Aumento |
| --- | --- | --- | ---: | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | Azul 45 | 11:00–17:00 | 6 h | 00:30 | 11:30–16:30 | 05:00 | 05:30 | 0,85 | 1,06 | — |
| 2 | Azul 55 | 11:00–17:00 | 6 h | 00:30 | 11:30–16:30 | 05:00 | 05:30 | 1,03 | 1,29 | +20,9 % |
| 3 | Azul 55 | 10:00–18:00 | 8 h | 01:20 | 11:20–16:40 | 05:20 | 06:40 | 1,25 | 1,56 | +21,2 % |
| 4 | Azul 65 | 10:00–18:00 | 8 h | 01:20 | 11:20–16:40 | 05:20 | 06:40 | 1,46 | 1,83 | +17,3 % |
| 5 | Arrecife 75 | 10:00–18:00 | 8 h | 01:20 | 11:20–16:40 | 05:20 | 06:40 | 1,68 | 2,10 | +14,8 % |
| 6 | Arrecife 75 | 09:00–19:00 | 10 h | 02:00 | 11:00–17:00 | 06:00 | 08:00 | 2,02 | 2,52 | +20,0 % |

Horarios de Canarias. En myAI, *Sunrise* y *Sunset* delimitan la ventana
de luz y *Ramp Time* indica la duración de **cada** rampa en horas y minutos.
Todos los mínimos y Moonlight quedan al 0 % en la propuesta.

El [DLI](#fotoperiodo-y-dosis-diaria) estima la dosis de la pantalla en la roca baja en mol·m⁻²·día⁻¹. Los picos del [modelo](mapa-de-luz.md#modelo-de-ppfd-por-zona) en la escala del DP-414 son **43, 52 y 61** para Azul 45, 55 y 65. Con Arrecife 75 se midió **70**. La segunda columna de dosis usa los mismos picos multiplicados por 1,25 (53,75, 65, 76,25 y 87,5). Los aumentos se calculan antes de redondear y coinciden en ambas columnas al aplicar un factor constante. Si el sensor responde de manera distinta al cambiar el espectro, la relación real también puede variar.

Las etapas 3 y 6 amplían la jornada dos horas sin cambiar los canales.
Las rampas intermedias de 1 h 20 min reparten el aumento de dosis entre
ambas ampliaciones (+21,2 % y +20,0 %). Con rampas de 1 h 30 min, el último
salto sería del 23,1 %. Estos porcentajes permiten comparar horarios y no
establecen un umbral biológico.

### Canales de cada perfil

El perfil Azul 45 creado el [17 de diciembre](../../operaciones/2026/12.md#dia-17)
adelanta el encendido a las **11:00** y mantiene el apagado a las **17:00**.
Con dos rampas de **30 min**, equivale a **5,5 horas a intensidad de pico**
con el modelo de rampas lineales. El perfil Azul 25 de cinco horas equivalía a
**4,5 horas**. El aumento de duración aporta cerca de un **22 %** más de luz
al mismo pico. Al combinarlo con el nuevo pico, el modelo de la roca baja
estima algo más del doble de luz diaria frente al perfil Azul 25, sin
cuantificar el aporte del canal Moonlight.

La captura inicial de Azul 45 muestra **Moonlight al 60 % de máximo**.
El propietario desactivó ese canal después de la captura. La tabla combina los máximos documentados de Azul 45 tras ese ajuste y las consignas del plan para los demás perfiles.

| Perfil | Etapas | UV | Violet | Royal Blue | Blue | Green | Deep Red | Cool White | Moonlight | PPFD ×1,25 en la roca baja |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Azul 45 | 1 | 27 % | 27 % | 45 % | 45 % | 0 % | 0 % | 15 % | 0 % | ≈55 |
| Azul 55 | 2–3 | 33 % | 33 % | 55 % | 55 % | 0 % | 0 % | 18 % | 0 % | ≈65 |
| Azul 65 | 4 | 39 % | 39 % | 65 % | 65 % | 0 % | 0 % | 21 % | 0 % | ≈75 |
| Arrecife 75 | 5–6 | 45 % | 45 % | 75 % | 75 % | 5 % | 3 % | 24 % | 0 % | ≈90 |

Las tres primeras filas usan aproximadamente **60 %, 73 % y 87 %** del
perfil Azul 75 con redondeo de los canales. Los PPFD están expresados en
µmol·m⁻²·s⁻¹. Las tres primeras referencias proceden de la interpolación
del mapa entre Azul 25 y Azul 75. La última procede de las lecturas existentes
del perfil Arrecife 75. Son referencias para la zona, con el factor orientativo
del mapa.

Al guardar cada ajuste, comprobar en la gráfica el horario, ambas rampas y los canales. Si la aplicación ofrece otra duración de rampa, registrar el tiempo aplicado y recalcular la meseta y la dosis. [Easy Setup](https://support.aquaillumination.com/hc/en-us/articles/13170358878231-Using-Easy-Setup) puede presentar valores predeterminados al volver a abrirlo. Revisar también si hay una [aclimatación automática](https://support.aquaillumination.com/hc/en-us/articles/360046180734-AI-Light-Using-the-Effects) que reduzca los máximos previstos. Registrar la aplicación efectiva en el [diario](../../operaciones/README.md).

### Cuándo avanzar

**Revisión de Azul 55 del 27 al 29 de diciembre.** Observar las cuatro bases durante la meseta, por ejemplo entre las 13:00 y las 15:00. Comparar con observaciones equivalentes de Azul 45 cuando las haya. Las fotos del 22 a las 09:49 son anteriores al cambio y al encendido. Una [lectura junto a la roca](procedimiento-de-medicion.md) con Azul 55 puede servir de referencia para el siguiente ajuste.

**Después de cada cambio.** Contar desde el día en que se aplica. Elegir una hora de la meseta y observar a esa hora al principio del ajuste y en dos días distintos hacia el final. En la revisión de los **5–7 días**, comparar cada grupo consigo mismo. Esta pauta organiza la observación y puede ampliarse.

| Decisión | Qué observar | Qué hacer |
| --- | --- | --- |
| Avanzar | Las cuatro bases conservan su apertura habitual y el color en las dos últimas observaciones comparables. La evolución del agua y de los demás habitantes es compatible con el cambio. | Aplicar solo el siguiente escalón si tiene una finalidad concreta. Anotar la fecha y el ajuste. |
| Mantener | Un grupo abre menos de forma puntual, las fotos corresponden a fases distintas o se ha movido una bomba, una base o la pantalla. | Conservar el ajuste y repetir la comparación. Revisar primero la causa local si solo cambia una base. |
| Pausar y revisar | Cierre persistente durante la meseta, pérdida de color, deterioro del tejido o cambios simultáneos en varias bases. | Suspender la subida en cuanto aparezca el problema. Revisar agua, flujo, contactos y equipo. Si el deterioro coincide con el último aumento, valorar volver al último ajuste bien tolerado. |

El estiramiento aislado no obliga a subir la luz y una columna más corta con el disco cerrado tampoco demuestra mejoría. Un [ensayo de sombreado en zoántidos](https://doi.org/10.1007/s00227-012-2158-4) encontró diferencias de tamaño tras 87 días en dos especies. La aplicación a los grupos de Veril durante la primera semana es limitada.

### Qué observar en el conjunto de Veril

- **Cuatro bases.** Seguir [Rasta, Fruit Loops, Smurf Blood y la base derecha](../../biologia/coraliformes/zoanthus/README.md#llegadas-y-referencia-visual) desde el mismo ángulo. Registrar apertura, extensión y color por separado. Dejar el recuento de nuevos pólipos para comparaciones a más largo plazo.
- **Circulación.** En las bases centrales, comprobar si los tentáculos se mueven y si hay inclinación constante, detrito o sombras. Conservar durante la comparación el ajuste habitual de la [Mantis y el retorno](../circulacion/README.md). Si se modifica el flujo, anotar cuándo.
- **Agua y maduración.** Aprovechar las [mediciones habituales](../../estado-del-sistema.md#mediciones-fechadas). Revisar máxima térmica, salinidad y tendencia de KH, nitrato y fosfato junto con cambios de agua, alimentación y evolución de algas o biopelículas. Si se estudia el pH, comparar antes del encendido y al final de la meseta en días similares. Una coincidencia con el cambio de luz no identifica la causa.
- **Nuevos habitantes.** Usar el [mapa de la etapa final](mapa-de-luz.md#exposición-por-zona-con-arrecife-75) para elegir ubicaciones candidatas. Comprobar la exposición del soporte con el perfil realmente aplicado, la corriente y el espacio adulto según el [plan de ubicación](../../biologia/incorporaciones/propuesta-para-el-distribuidor.md). Si se incorpora una pieza, establecer su propia referencia.

**Mantenimiento.** Al llegar a un horario que funcione, conservarlo durante 2–4 semanas como periodo de seguimiento propuesto. Revisar si la apertura y el color son estables, si aparecen problemas en otras zonas y si la rutina resulta sostenible. El crecimiento aporta información adicional. Mantener el horario que cumpla estos objetivos aunque sea anterior a la etapa 6.

### Duración prevista

| Etapa prevista | Con revisiones a los 5 días | Con revisiones a los 7 días |
| --- | --- | --- |
| 3 · Azul 55, 8 h | 27 dic 2026 | 29 dic 2026 |
| 4 · Azul 65, 8 h | 1 ene 2027 | 5 ene 2027 |
| 5 · Arrecife 75, 8 h | 6 ene 2027 | 12 ene 2027 |
| 6 · Arrecife 75, 10 h | 11 ene 2027 | 19 ene 2027 |
| Primera revisión de la etapa 6 | 16 ene 2027 | 26 ene 2027 |

Las fechas parten del [cambio a Azul 55 del 22 de diciembre](../../operaciones/2026/12.md#azul-55) y suponen que cada revisión permite avanzar. Entre ese cambio y el inicio de la etapa 6
transcurrirían cuatro intervalos, de **20 a 28 días** en total.
Cualquier pausa desplaza las fechas. Alcanzar las diez horas no demuestra
que la aclimatación biológica haya terminado.

[Easy Setup de AquaIllumination](https://support.aquaillumination.com/hc/en-us/articles/13170358878231-Using-Easy-Setup) · [Modo de aclimatación de AquaIllumination](https://support.aquaillumination.com/hc/en-us/articles/360046180734-AI-Light-Using-the-Effects)

## Arrecife 75 como objetivo final propuesto

El propietario eligió Arrecife 75 como candidato final. Los porcentajes de la [tabla de canales](#canales-de-cada-perfil) son ajustes locales de la Prime. Su sistema [HD redistribuye la potencia disponible](https://www.aquaillumination.com/products/prime), por lo que un porcentaje de myAI no equivale a la fracción de fotones de ese color.

| Canales en Arrecife 75 | Motivo de la elección |
| --- | --- |
| Royal Blue y Blue al 75 % | El azul coincide con una región de absorción de los pigmentos fotosintéticos de los simbiontes, incluida la clorofila a cerca de 440 nm. El 75 % procede de la prueba de Veril que llevó la lectura de la roca de 25 a 70 al triplicar los cinco canales activos. |
| UV y Violet al 45 % | Mantienen la proporción ensayada desde Azul 25 y la apariencia azul-violeta. Son nombres de los canales de la [Prime](ai-prime-16hd-reef.md#ficha-oficial-y-documentación-técnica). El DP-414 no permite aislar su contribución. |
| Cool White al 24 % | Aporta una base más amplia para observar tejidos, arena y roca. Al retirarlo, la lectura pasó de 70 a 65 en la roca y la media de los diez puntos bajó de 75,0 a 70,1. La diferencia local es pequeña frente a las oscilaciones observadas. |
| Green al 5 % y Deep Red al 3 % | Permiten ensayar un matiz visual distinto manteniendo los máximos de Azul 75. En la roca ambos perfiles dieron 70. El mapa no demuestra una ventaja biológica del verde y el rojo. |
| Moonlight al 0 % | Deja el descanso nocturno sin aporte programado de la Prime. La ventana y las luces del despacho pueden seguir iluminando la urna. |

La [evidencia sobre absorción en corales con simbiontes](https://pmc.ncbi.nlm.nih.gov/articles/PMC3928933/) respalda el énfasis en el azul, pero no determina la mezcla óptima para estos zoas. La [comparación local de cuatro perfiles](mapa-de-luz.md#perfiles-probados-en-myai) sustenta las intensidades elegidas.

En el paso de Azul 65 a Arrecife 75 se mantienen las ocho horas, pero cambian a la vez intensidad y composición espectral. Si interesa aislar el efecto de añadir verde y rojo, la comparación pertinente es [Azul 75 frente a Arrecife 75](mapa-de-luz.md#repetición-y-elección-del-espectro) con igual horario. Azul 75 sigue disponible como referencia de prueba.

## Fotoperiodo y dosis diaria

[Ejercicio · Reconstruir la dosis diaria de Azul 45](plan-iluminacion.md#caso-de-dosis-diaria-en-la-baja)

Para rampas lineales de PPFD, las horas equivalentes al pico son la meseta
más la mitad de la duración de ambas rampas. El DLI de la pantalla se
estima como **PPFD de pico × horas equivalentes × 0,0036**. La tabla
compara horarios hipotéticos al mismo pico de Arrecife 75 (87,5 antes de
redondear a ≈90). Para ver la dosis con el perfil de cada etapa, consulta
la [progresión](#progresión-de-azul-45-a-arrecife-75). La luz ambiental y
las desviaciones respecto a una rampa lineal quedan fuera del cálculo.

| Horario | Tiempo equivalente al pico | DLI ×1,25 (pico 87,5) |
| --- | ---: | ---: |
| 5 h, rampas de 30 min | 4 h 30 min | 1,42 |
| 6 h, rampas de 30 min | 5 h 30 min | 1,73 |
| 8 h, rampas de 1 h 20 min | 6 h 40 min | 2,10 |
| 9 h, rampas de 2 h | 7 h | 2,21 |
| 10 h, meseta de 5 h y rampas de 2,5 h (borrador) | 7 h 30 min | 2,36 |
| 10 h, meseta de 6 h y rampas de 2 h (propuesta) | 8 h | 2,52 |

DLI en mol·m⁻²·día⁻¹. Frente a las cinco horas iniciales al mismo pico,
el horario del borrador aumenta la dosis un 67 % y el propuesto un 78 %.
Con diez horas de luz en ambos casos, dedicar una hora más a la meseta
aumenta la dosis un 6,7 % respecto al borrador.

**Elección para Veril.** Mantendría como objetivo las diez horas de 09:00 a 19:00. Las dos rampas de dos horas dejan una meseta de 11:00 a 17:00 que facilita observar los cuatro grupos durante la jornada del despacho. Es una opción de mantenimiento compatible con la [orientación práctica de BRStv](https://www.bulkreefsupply.com/content/post/askbrs-tips-lighting).

Si los organismos se mantienen bien con ocho horas y la ventana de observación basta, **conservar la etapa 5** evita un aumento del 20 % de dosis sin una necesidad identificada. Si se desea más tiempo de observación con un salto menor, **09:30–18:30 con rampas de dos horas** aumenta la dosis un 5 % frente a la etapa 5. Es una alternativa, no una séptima etapa obligatoria. Pasar por ocho, nueve o diez horas no garantiza más crecimiento.

## Origen y finalidad de los perfiles

El diseño local **Veril Natural Reef Biológico** combinó dos referencias con
funciones distintas. Del enfoque **BRS AB+** tomó el predominio de violeta,
azul real y azul, con blanco como complemento para ampliar el espectro y
equilibrar la apariencia. Del perfil de **David Saxby** tomó la idea de una
intensidad que cambia a lo largo del día. Veril la tradujo en una subida
progresiva, una meseta y una bajada, con Moonlight al 0 % para conservar
un periodo nocturno oscuro. Los porcentajes y horarios de Veril fueron
elaborados para su propio montaje.
[Ensayo de BRStv con la Prime 16HD](https://www.bulkreefsupply.com/content/post/brstv-investigates-aqua-illumination-prime-hd) ·
[Perfil de David Saxby en AquaIllumination](https://www.aquaillumination.com/signature_series/david-saxby)

- **Diseño preliminar de septiembre (v0.1).** En el orden de la [tabla de pruebas](mapa-de-luz.md#perfiles-probados-en-myai), proponía máximos de **35 / 45 / 70 / 65 / 10 / 5 / 30 / 0 %**,
  con más blanco, verde y rojo que los perfiles Azul 25 y Azul 75. La propuesta
  del 18 de octubre preveía una ventana de **08:30 a 18:30**, con meseta de
  **11:30 a 16:30**. Eran hipótesis de diseño anteriores al mapa local.
  La meta de 150–200 en la cima reservaba margen para corales más exigentes.
- **Perfil Azul 25.** Se programó para iniciar la iluminación durante la
  maduración sin corales. Redujo los canales activos y utilizó una ventana
  de **12:00 a 17:00**, con rampas de **30 min**, para introducir luz con
  una exposición diaria contenida.
  [Azul 25 al inicio de la maduración](README.md#azul-25-al-inicio-de-la-maduración)
- **Perfil Azul 75.** Se obtuvo triplicando las consignas de los cinco canales
  activos del perfil Azul 25. El punto de partida fue la roca baja izquierda
  frontal: dio **25** con el perfil Azul 25 y se buscaba acercarse a **75**
  para los zoas manteniendo la proporción entre canales. La roca dio **70**
  en lectura directa. El mapa resultante permite orientar el uso de las
  rocas, la terraza y la arena sin perseguir el máximo preliminar de la
  cima. Es la referencia empírica para planificar la aclimatación.
  [Mediciones del 21 de noviembre](../../operaciones/2026/11.md#dia-21)
- **Pruebas Azul 75 sin blanco y Arrecife 75.** Partieron del perfil Azul 75 para responder dos preguntas
  diferentes: qué cambia al retirar el blanco y qué cambia al añadir
  verde y rojo. Sus resultados ayudan a comparar perfiles, y la repetición
  en tres puntos respalda conservar el perfil Azul 75 como referencia práctica.

Las lecturas anteriores están en µmol fotones·m⁻²·s⁻¹. El plan separa el pico del fotoperiodo, de forma que el horario
largo se pueda valorar por su dosis diaria y por la respuesta observada.

## Antecedentes de la propuesta de iluminación

Antes de incorporar corales, el informe proponía mantener Azul 25 de 12:00
a 17:00 y ensayar el 40 % relativo o seis horas si la observación lo
justificaba. Para los primeros zoas y GSP planteaba conservar cinco horas
al principio y probar seis con el mismo pico tras el asentamiento. También
consideraba escalones del 40, 60, 85 y 100 % y una ventana final de 09:00
a 19:00. La [progresión de diciembre](#progresión-de-azul-45-a-arrecife-75)
sustituye esa secuencia para los zoas de Veril.

Para el primer LPS se proponía comprobar la estabilidad de KH, salinidad,
temperatura y nutrientes, revisar el flujo y el espacio disponible y comparar
Z06 · La Cornisa con la arena de Z07 · La Cala en el [plan de proliferación](../../biologia/incorporaciones/propuesta-para-el-distribuidor.md).

El borrador anterior contemplaba una prueba al 60 % relativo de myAI y referencias iniciales de PPFD de ≈75–90 para zoas y ≈65–90 para GSP si se desconocía la luz de procedencia. Esas cifras eran opciones de trabajo del borrador.

El borrador planteaba medir a la altura de los pólipos durante la meseta, con posición de lámpara, nivel de agua y bombas comparables. Proponía comprobar las dos rocas y la terraza, confirmar el punto del soporte y comparar terraza y arena para el primer LPS. Distinguía ajustes menores, con lecturas puntuales, de cambios importantes de montaje o perfil, con repetición del mapa. Para modelar intensidades intermedias de Arrecife 75 preveía otra serie con las proporciones de canales de ese perfil. El dato directo, el factor ×1,25 y el PPFD de referencia se conservarían separados.

## Referencias y trazabilidad

- [Registro de las dos series originales](../../operaciones/2026/11.md#dia-21)
- [Configuración de iluminación de Veril](README.md)
- [Ficha del DanoPlus y fundamento del ×1,25](danoplus-dp-414.md#estimación-orientativa-del-mapa-de-veril)
- [Comparaciones de usuarios en Reef2Reef](https://www.reef2reef.com/threads/vbr-aqua-par-meter-for-aquarium-r-g-b-par-seperately.1011898/page-5)
- [Candidatos de coral y criterios de aplicación](../../biologia/coraliformes/alternativas.md)
- [Escenario unificado de Veril](../../biologia/seleccion-y-recepcion.md#componer-la-comunidad)
- [AquaIllumination, Prime 16HD y redistribución de potencia](https://www.aquaillumination.com/products/prime)
- [Experimento de irradiancia, fotoperiodo y crecimiento en Galaxea fascicularis](https://www.cambridge.org/core/journals/journal-of-the-marine-biological-association-of-the-united-kingdom/article/abs/light-intensity-photoperiod-duration-daily-light-flux-and-coral-growth-of-galaxea-fascicularis-in-an-aquarium-setting-a-matter-of-photons/CC641AF80B0994F8940155BDFC7EBC99). Informa el razonamiento sobre dosis diaria. Los objetivos por especie se valoran con sus propias fichas y el ejemplar concreto.

## Caso de dosis diaria en La Baja

El Azul 45 preparado el 17/12/2026 duraba de 11:00 a 17:00, con dos rampas lineales de media hora y cinco horas de meseta. Cada rampa equivale a 15 min al máximo y el total a **5,5 h** al pico. Con Moonlight a 0 %, el cálculo excluye luz ambiente. Para modelar el pico, Azul 45 queda al **40 %** del tramo entre Azul 25 y Azul 75: **(0,60 − ⅓) ÷ (1 − ⅓)**. Entre lecturas directas de 25 y 70, se estima **43 µmol·m⁻²·s⁻¹**; aplicando ×1,25 resulta **53,75**. La similitud entre los perfiles es aproximada, por ejemplo el blanco calculado sería 14,4 % y el programado quedó en 15 %.

La dosis diaria se calcula como **pico de PPFD × horas equivalentes × 0,0036**. Azul 25, con pico corregido 31,25 y 4,5 h equivalentes, daba ≈0,51 mol·m⁻²·día⁻¹. Solo ampliar el horario a 5,5 h daría ≈0,62. Azul 45, con 53,75 y 5,5 h, daba ≈1,06 (≈0,85 en escala directa del DP-414). Es una comparación histórica del plan. Para estimar lo que recibe un frag concreto se conserva su posición y el perfil correspondiente.
