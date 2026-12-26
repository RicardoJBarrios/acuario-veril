# Veril: hidráulica

[Seguir el agua y calcular el caudal de la bomba anterior](../../aprender/retorno.md) · [Comparar las dos bombas](../../planes-y-procedimientos/01_sustitucion-bomba-retorno-jebao-dc-650.md)

> La [dimensión hidráulica](../../conocimiento/01_dimensiones/03_hidraulica.md) define el régimen de movimiento, renovación y transporte del agua. La [dimensión de procesamiento](../../conocimiento/01_dimensiones/07_procesamiento.md) utiliza las condiciones hidráulicas para conectar las superficies activas y los mecanismos de exportación. La [dimensión de infraestructura](../../conocimiento/01_dimensiones/01_infraestructura.md) establece los límites del retorno, los niveles y la seguridad. Esta ficha registra la implementación hidráulica de Veril.

## Objetivo de diseño

La circulación prevista deberá rodear, atravesar y pasar por debajo de la estructura, manteniendo renovadas las distintas zonas del display sin generar chorros concentrados ni áreas permanentemente estancadas.

La superficie deberá presentar un movimiento amplio y continuo, con ondulaciones moderadas y sin aspiración persistente de aire.

## Estado de la decisión

**Adoptado:** La circulación de Veril combina la Mantis Tourbon 60 instalada para movimiento y la Jebao DC-650 instalada para retorno. El nivel de la cámara de retorno se estabiliza mediante el [D-D H2Ocean Compact ATO Gen 2 (DDATO2)](../../conocimiento/04_hardware/dd-h2ocean-compact-ato-gen-2/dd-h2ocean-compact-ato-gen-2.md).

**Previsto:** El campo de flujo deberá rodear, atravesar y pasar por debajo de la composición espacial, manteniendo renovadas las zonas funcionales sin desplazar el sustrato.

**Observado:** La [prueba dinámica del 17 de septiembre](../../operaciones/2026/09.md#dia-17), con la Tourbon entonces al 40 %, mostró partículas finas en superficie recorriendo un circuito circular alrededor de la roca.

### Circulación comprobada

Con la configuración actual, el propietario ha observado repetidamente que las partículas dan **varias vueltas alrededor de la masa central** antes de caer en puntos aleatorios. **No se observan zonas de acumulación.** Esta [confirmación del 23 de diciembre](../../operaciones/2026/12.md#dia-23) es la referencia para todo el display. La comprobación está cerrada. La intensidad local puede variar entre zonas.

La seguridad del reinicio y el volumen de retrosifonado se tratan por separado.

### Identificación y caudal del retorno

El **19 de octubre de 2026** el propietario identificó la bomba instalada entonces como **Sicce Micra** y corrigió la referencia anterior a la Micra Plus. Encontró su filtro bastante obstruido, lo lavó y reinstaló la bomba. Las recogidas manuales en el pico de pato dieron **500 ml en 15 s antes (120 L/h)** y **850 ml en 10 s después (306 L/h)**. Sobre los 60 L nominales del display son **2 y 5,1 veces/h**; sobre los 75 L nominales del sistema completo, **1,6 y 4,08 veces/h**. Son referencias de caudal medidas en esa intervención, sin demostrar renovación uniforme ni estabilidad a largo plazo.

El propietario consideró insuficiente el caudal inicial y comunicó la compra de una **Jebao DC Pump Marine Aqua DC-650** el 19/10/2026. El 31/10/2026 comunicó que instaló la DC-650, retiró, limpió y guardó la Sicce Micra, y comprobó y validó el funcionamiento de la nueva bomba. No se comunicaron ajustes ni mediciones de caudal de esta instalación. La [operación del 19 de octubre](../../operaciones/2026/10.md#dia-19) conserva la evidencia del equipo anterior; la [operación del 31 de octubre](../../operaciones/2026/10.md#dia-31) registra la sustitución. Las especificaciones de la Micra Plus documentada anteriormente no se atribuyen a la Micra.

### Disposición y ajuste vigente de la Mantis

La Mantis Tourbon 60 está instalada con esta disposición y ajuste vigente:

- A unos **12 cm** del borde del acuario, interpretados junto con un nivel de agua situado aproximadamente 37 mm por debajo de dicho borde.
- A unos **53 mm** de la parte trasera, menos el grosor del cristal trasero.
- Orientada hacia el frente.
- `Constant mode`, `Flow percent: 50 %`, `Cycle: 0,4 s` y `Master` configurado.

El 17 de septiembre se documentó el ajuste anterior de 40 % y el 18 de septiembre se cambió el porcentaje al 50 %. Los demás valores de esta lista son los últimos comunicados y no se han vuelto a comprobar durante ese cambio.

La salida del retorno se describe como situada en la parte superior derecha del display, en continuidad con la cámara Retorno.

Para describir la escala del display se adopta la referencia redondeada de **unos 60 L con arena** (cálculo geométrico detallado: aproximadamente 59,86 L bajo la hipótesis de 3 cm de arena y 2 cm de margen libre). El volumen nominal del sistema completo se estima en **unos 75 L**, incluidas las cámaras técnicas. Son referencias aproximadas, no mediciones exactas. Esta cifra del display sirve para interpretar la escala del movimiento interno, pero no convierte el caudal nominal en una renovación uniforme de todo el volumen. El cálculo y sus límites constan en la [operación del 23 de septiembre](../../operaciones/2026/09.md#dia-23).

El circuito observado rodea la masa central. Las [separaciones entre rocas y cristales](02_espacial.md) permiten interpretar el recorrido junto a las islas.

### Antecedentes del diseño

El esquema inicial proponía este recorrido aproximado.

```text
retorno superior derecho → zona superior y abierta → lateral izquierdo
      → descenso y zona frontal → lateral derecho → retorno técnico
```

El diseño contemplaba orientar el retorno a lo largo de la superficie y, como alternativa, la Tourbon hacia la derecha con ligera inclinación frontal o descendente. El objetivo era mantener libres el paso bajo la terraza y el corredor trasero y evitar chorros directos sobre la roca y la arena. La orientación instalada figura arriba.

### Escenarios de caudal para el display de 60 L

La Tourbon 60 declara hasta **4.000 L/h**. Como referencia de ajuste, los porcentajes siguientes equivalen aproximadamente a estas relaciones sobre los 60 L del display:

| Ajuste Tourbon | Caudal nominal aproximado | Relación nominal sobre el display |
| ---: | ---: | ---: |
| 40 % | 1.600 L/h | 27 veces por hora |
| 50 % | 2.000 L/h | 33 veces por hora |
| 60 % | 2.400 L/h | 40 veces por hora |
| 80 % | 3.200 L/h | 53 veces por hora |
| 100 % | 4.000 L/h | 67 veces por hora |

La bomba de retorno aporta un caudal real inferior a su máximo nominal cuando se consideran altura, tubo, curvas y restricciones. La cifra final no se sumará como si todo el caudal atravesara cada punto del display: la Tourbon produce movimiento interno y la bomba de retorno aporta renovación desde el compartimento técnico.

El diseño partía del 40–50 % de la Tourbon y contemplaba un 50–60 % como alternativa. Desaconsejaba empezar al 80–100 %.

### Corriente en las islas

En [La Baja](../../planes-y-procedimientos/proliferacion/zonas/z01-la-baja.md#corriente), el [23 de diciembre](../../operaciones/2026/12.md#dia-23) el propietario observó corriente baja por el movimiento de los tentáculos de los zoas. La Tourbon queda detrás y por encima de la isla. El propietario plantea que su corriente podría atravesar La Baja transversalmente.

[El Islote](../../planes-y-procedimientos/proliferacion/zonas/z02-el-islote.md#corriente) queda debajo de la Tourbon. El [23 de diciembre](../../operaciones/2026/12.md#dia-23) el propietario estimó un flujo bajo o moderado con una contribución atenuada del retorno desde el frontal.

### Corriente en la masa izquierda

El [24 de diciembre](../../operaciones/2026/12.md#dia-24) el propietario estimó un flujo medio a alto en [El Lomo](../../planes-y-procedimientos/proliferacion/zonas/z03-el-lomo.md#corriente), creciente hacia la derecha. Es una apreciación cualitativa por la posición relativa de las bombas.

### Corriente en El Puente

El propietario describe corriente alta en Z04 · El Puente, con influencia de ambas bombas. La zona queda algo a la derecha del centro del display y el retorno apunta ligeramente hacia el frontal. [Observación del 24 de diciembre](../../operaciones/2026/12.md#dia-24) · [Ficha de Z04](../../planes-y-procedimientos/proliferacion/zonas/z04-el-puente.md#corriente).

### Corriente en La Cornisa

El propietario describe corriente media a baja en Z06 · La Cornisa. La repisa está en el mismo plano horizontal que la salida del sump y recibe corriente de la Mantis tras su rebote en el cristal derecho. [Observaciones del 24 de diciembre](../../operaciones/2026/12.md#dia-24).

## Nivel, retorno y seguridad

### Alimentación y protección eléctrica del retorno

El propietario asignó el 26/12/2026 la bomba de retorno Jebao DC-650 (`ver-pmp-01`) al SONOFF S60ZBTPF `off-act-04`. La correspondencia fue comunicada por el propietario; no se ha verificado mediante una lectura en Home Assistant. El registro del 31/10/2026 había asociado la Jebao a `off-act-02` y anotado 9,74 W. Se conserva como observación histórica de esa toma y no se atribuye al `off-act-04`.

La configuración que sigue se leyó en Zigbee2MQTT el 29/09/2026 en `off-act-02`. Ese enchufe está asignado actualmente a la bomba del ATO (`ver-pmp-03`), así que la lectura antigua no acredita la configuración vigente de la toma del retorno (`off-act-04`):

- `inching_control`: `DISABLE`; `inching_mode`: `OFF`.
- Protección de la toma (`outlet_control_protect`): activada.
- Protección por máximo de potencia: activada, **20 W**.
- Protección por máximo de corriente: activada, **0,3 A**.
- Límites mínimos de potencia/corriente y límites de tensión mínimo/máximo: desactivados.

Estos máximos se eligieron a partir del histórico de la bomba anterior en Veril, no son especificaciones del fabricante ni umbrales universalmente seguros: se observaron 6,50 W de potencia mediana, 7,27 W de máximo y 0,05–0,06 A en las muestras positivas de corriente. La asociación documentada en octubre con la DC-650 fue sustituida por la asignación comunicada el 26/12/2026. No consta si los límites se trasladaron o configuraron en `off-act-04`, por lo que su estado actual en la toma del retorno queda sin confirmar. No se ha probado deliberadamente el disparo de la protección. La protección eléctrica tampoco confirma caudal, nivel, cebado o funcionamiento hidráulico.

La configuración fue aplicada y leída de vuelta en Zigbee2MQTT el 29/09/2026; en esa lectura `off-act-02` aparecía `OFF`, 0 W y 0 A. El registro describe el momento, la telemetría y sus límites: [ajuste de protección del enchufe](../../operaciones/2026/09.md#dia-29). La correspondencia actual de las seis tomas y los equipos consta en el [inventario de hardware](../../conocimiento/04_hardware/README.md#identificadores-físicos-y-tomas-asignadas).

El display tendrá un margen libre suficiente para admitir el movimiento del agua sin salpicaduras ni desbordamientos. La evaporación se compensará en la cámara de retorno mediante el ATO.

Cuando la bomba de retorno se detenga, el agua ocupará parcialmente el compartimento técnico. La instalación deberá conservar un margen seguro para el volumen de retrosifonado y permitir el reinicio de la bomba sin aspiración de aire persistente.

La aceptación de estos niveles y del volumen de parada pertenece a la [dimensión de infraestructura](../../conocimiento/01_dimensiones/01_infraestructura.md).

## Reposición automática y consecuencias hidráulicas

El 31 de octubre de 2026 se instaló el [D-D H2Ocean Compact ATO Gen 2 (DDATO2)](../../conocimiento/04_hardware/dd-h2ocean-compact-ato-gen-2/dd-h2ocean-compact-ato-gen-2.md), con un [depósito GRAF de 15 litros](../../conocimiento/04_hardware/dd-h2ocean-compact-ato/graf-barril-agroalimentario-15l.md) reservado para [agua de reposición sin sal](05_quimica.md#aplicación-adoptada). La posición prevista para el sensor es la cámara de retorno, donde la evaporación modifica directamente el nivel que condiciona la bomba de retorno.

La función del ATO es mantener el nivel operativo de la cámara de retorno dentro del rango del que dependen la aspiración de la bomba y la continuidad del retorno. Las funciones y especificaciones de la unidad DDATO2 se documentan en su [ficha Gen 2](../../conocimiento/04_hardware/dd-h2ocean-compact-ato-gen-2/dd-h2ocean-compact-ato-gen-2.md); la ficha del Compact ATO anterior conserva los datos de esa generación. La [infraestructura de Veril](01_infraestructura.md#estado-de-la-decisión) recoge la comprobación comunicada y el volumen aproximado del primer llenado descrito.

El ATO no aumenta la circulación, no sustituye la prueba de parada ni corrige por sí mismo la salinidad. La autonomía real del depósito y la respuesta del nivel durante el funcionamiento y los cortes quedan pendientes de validación en la instalación final.

[Distinguir evaporación, retirada de mezcla y redistribución del agua](../../aprender/reposicion.md)

## Corredor trasero

Existirá una ruta continua detrás de la estructura, con entrada y salida, que forme parte de la circulación general y permita renovar el agua y evacuar detritos.

La continuidad del corredor se comprobará después de colocar la roca y antes de fijar la composición definitiva.

## Equipos y configuración

La [Mantis Tourbon 60](../../conocimiento/04_hardware/mantis-tourbon-60/mantis-tourbon-60.md) es la bomba principal de movimiento. La [Jebao DC-650](../../conocimiento/04_hardware/jebao-dc-650/jebao-dc-650.md) es la bomba de retorno instalada; el propietario informó que comprobó y validó su funcionamiento. El ATO DDATO2 está instalado y su bomba se encuentra en un barril de 15 L con unos 10 L de agua RODI, según la operación del 31/10/2026. Los niveles y la respuesta durante ciclos siguen formando parte de la aceptación hidráulica.

La bomba de retorno ya dispone de su tubo instalado. El [tubo Eheim adquirido](../../conocimiento/05_productos/07_eheim-4005843/eheim-4005843.md), de **3 m y 16/22 mm**, referencia **4005843**, es material auxiliar para llenar el display, trasvasar agua y mover agua entre recipientes o cámaras durante el montaje y el mantenimiento. No forma parte del recorrido hidráulico permanente del retorno.

La bomba principal generará circulación global y turbulencias distribuidas. El retorno constituirá un segundo vector de flujo integrado con ella.

La Jebao DC-650 tiene instalada la [rejilla de aspiración impresa](../../planes-y-procedimientos/disenos-3d/rejilla-dc650/README.md). La salida utilizará una boquilla plana y ensanchada, formada por varias secciones orientables, cuya función será distribuir el flujo sin crear una corriente dominante.

El caudal nominal de las bombas y el recorrido observado de las partículas describen aspectos distintos del movimiento del agua.

## Rutas que deben mantenerse funcionales

La circulación deberá alcanzar de forma conectada:

- La superficie
- Las caras expuestas
- Los pasos y espacios inferiores
- El corredor trasero
- Las zonas situadas alrededor de las islas

La estructura deberá conservar rutas potenciales de renovación alrededor y, cuando proceda, a través de las masas. La existencia de un hueco no se considerará suficiente si el agua no se renueva en él.

## Gradiente hidráulico de referencia

| Zona | Flujo relativo deseado |
| --- | --- |
| Superficie | Medio-alto |
| Zonas altas y expuestas | Medio-alto y turbulento |
| Terrazas y caras abiertas | Medio |
| Interior de pasos | Bajo-medio |
| Refugios profundos | Bajo |
| Espacios inferiores | Bajo-medio, pero renovado |
| Corredor trasero | Medio y continuo |

Una zona protegida puede tener flujo bajo, pero no deberá convertirse en un depósito permanente de agua estancada o detritos.

La tabla recoge objetivos de diseño. La [observación del conjunto](#circulación-comprobada) es cualitativa.

## Adaptación al crecimiento

La circulación deberá conservar capacidad de adaptación a los cambios de rugosidad y ocupación que produzca el crecimiento biológico. La relación entre crecimiento, población y carga se documenta en [biología](06_biologia.md).

La posición de la roca y la forma de la playa y el canal se documentan en la [dimensión espacial de Veril](02_espacial.md). La distribución de luz sobre las superficies se documenta en [iluminación](04_iluminacion.md).

## Criterios de aceptación

La lista recoge los criterios de diseño del montaje. El resultado actual figura en [Circulación comprobada](#circulación-comprobada).

- Movimiento superficial continuo sin aspiración persistente de aire
- Renovación alrededor y debajo de las masas
- Continuidad del corredor trasero
- Ausencia de chorros localizados que desplacen el sustrato o alteren la composición
- Ausencia de bolsas de agua sin renovación observable
- Ausencia de acumulaciones permanentes en pasos, refugios y espacios inferiores
- Funcionamiento coordinado de la bomba principal y el retorno
- Reinicio seguro después de una parada
- Niveles compatibles con la [dimensión de infraestructura](../../conocimiento/01_dimensiones/01_infraestructura.md)

## Fuentes de diseño

- [Técnica de la urna](../../conocimiento/04_hardware/urna/tecnica.md)
- [Ficha de la Mantis Tourbon 60](../../conocimiento/04_hardware/mantis-tourbon-60/mantis-tourbon-60.md)
- [Ficha de la Sicce Micra](../../conocimiento/04_hardware/sicce-micra/sicce-micra.md)
- [Ficha de la Jebao DC-650](../../conocimiento/04_hardware/jebao-dc-650/jebao-dc-650.md): instalada como bomba de retorno
- [Ficha de la Sicce Micra Plus 600](../../conocimiento/04_hardware/sicce-micra-plus-600/sicce-micra-plus-600.md): referencia anterior; sus especificaciones no corresponden a la Sicce Micra retirada ni a la Jebao DC-650 instalada

[Comparar la superficie, el retorno y las zonas entre rocas](../../aprender/circulacion.md)
