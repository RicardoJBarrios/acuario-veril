# Hardware de Veril

[Localizar los equipos en la urna](../../aprender/urna.md) · [Entender el procesamiento](../../aprender/filtracion.md) · [Comprobar el efecto de una limpieza](../../aprender/mantenimiento.md)

## Del equipo a la comprobación

Para elegir una ficha, empieza por la función que quieres comprobar. El modelo identifica las prestaciones publicadas. La [configuración de Veril](../../sistema/README.md) sitúa la unidad en el circuito. Las [pruebas y el mantenimiento](../../planes-y-procedimientos/README.md) permiten seguir lo que sucedió en una intervención concreta.

| Función | Cómo funciona en Veril | Qué permite comprobarla |
| --- | --- | --- |
| Devolver agua al display | La [Jebao DC-650](jebao-dc-650/jebao-dc-650.md) impulsa agua desde la cámara de retorno. Se buscaba poder regular el flujo. | [Volumen recogido y tiempo](../../aprender/retorno.md) con la misma salida y ajuste. Los 306 L/h del historial corresponden a la Micra. |
| Mover agua entre rocas | La [Mantis](mantis-tourbon-60/mantis-tourbon-60.md) mueve agua dentro del display. | [Comparar zonas](../../aprender/circulacion.md) con el retorno y la orientación de la bomba identificados. |
| Reponer agua | El [DDATO2 instalado](dd-h2ocean-compact-ato-gen-2/dd-h2ocean-compact-ato-gen-2.md#aplicación-en-veril) responde al nivel de la cámara de retorno. | [Relacionar el nivel con la salinidad](../../aprender/reposicion.md) y el descenso del depósito con el tiempo transcurrido. |
| Separar material del agua | El [espumador Sicce](sicce-shark-skimmer-300/sicce-shark-skimmer-300.md) concentra material en la copa. | [Comparar la recogida](../../aprender/filtracion.md) durante intervalos equivalentes. El efecto sobre el oxígeno requiere su propia medición. |
| Iluminar las colonias | La [Prime](ai-prime-16hd-reef/ai-prime-16hd-reef.md) aplica un perfil. La altura, el relieve y la posición influyen en la luz que recibe cada base. | [Repetir el mapa](../../aprender/repeticiones.md) con el DP-414 en puntos reconocibles. |
| Seguir la temperatura | La sonda mide en la cámara del espumador. El [piloto térmico](../../sistema/04_control-termico.md) actúa sobre el clima del despacho. | [Contrastar con el termómetro](../../aprender/temperatura.md) y seguir la evolución del agua tras una orden. |
| Preparar agua de partida | El [diseño RO/DI](ro6cb/aplicacion-veril.md) deriva el permeado antes de la remineralización. | [Localizar cada lectura de TDS](../../aprender/osmosis.md). El esquema describe el montaje previsto. |

[Resolver una discrepancia entre consumo eléctrico y caudal](../../aprender/rendimiento-del-retorno.md) · [Investigar una alerta de agua](../../aprender/incidencias.md)

## Qué equipo corresponde a cada etapa

- **Retorno.** El 19 de octubre de 2026 se corrigió la identificación de la bomba a Sicce Micra. El 31 de octubre se instaló la Jebao. La [historia de la sustitución](../../aprender/historial-retorno.md) distingue las mediciones de ambas unidades.
- **Reposición.** La ficha general del Compact ATO conserva el diseño inicial. Para identificar la variante y la comprobación comunicada, usa la ficha Gen 2. La capacidad del barril y la cantidad de agua que contenía al instalarlo son datos distintos.
- **Iluminación.** La [colocación de octubre, los mapas de noviembre y el perfil de diciembre](../../sistema/01_dimensiones/04_iluminacion.md#estado-de-la-decisión) representan etapas sucesivas.
- **Ósmosis.** La recepción de una caja, el montaje de las etapas y la aceptación del agua son comprobaciones separadas. [Qué se documentó para el RO6CB](ro6cb/aplicacion-veril.md#estado-documental).

Estas fichas reúnen manuales, referencias comerciales y observaciones del proyecto. Consulta la fuente de cada cifra antes de aplicarla a otra variante.

## Identificadores físicos y tomas asignadas

Los códigos `ver-…` identifican el equipo de Veril. Los códigos `off-act-…`
identifican cada enchufe SONOFF de forma independiente. La correspondencia
siguiente fue comunicada por el propietario el 26/12/2026; no implica una
lectura de verificación en Home Assistant.

| Equipo de Veril | Código del equipo | Enchufe SONOFF |
| --- | --- | --- |
| AI Prime 16HD Reef | `ver-lgt-01` | `off-act-01` |
| Bomba del ATO D-D Gen 2 | `ver-pmp-03` | `off-act-02` |
| Mantis Tourbon 60 | `ver-pmp-02` | `off-act-03` |
| Bomba de retorno Jebao DC-650 | `ver-pmp-01` | `off-act-04` |
| Sicce Shark Skimmer 300 | `ver-skm-01` | `off-act-05` |
| Calentador ICA Temperamatic Pro 100 W | `ver-htg-01` | `off-act-06` |

## Urna

- [Urna de Veril](urna/README.md): fabricación, display y compartimento técnico

## Equipos principales

### Reposición y preparación del agua

- [D-D H2Ocean Compact ATO](dd-h2ocean-compact-ato/dd-h2ocean-compact-ato.md)
- [D-D H2Ocean Compact ATO Gen 2 (DDATO2)](dd-h2ocean-compact-ato-gen-2/dd-h2ocean-compact-ato-gen-2.md): variante identificada en la compra comunicada el 19/10/2026
- [Equipo de ósmosis inversa RO6CB](ro6cb/ro6cb.md): equipo RO con bomba de refuerzo, depósito y filtros
- [Sistema DI del RO/DI](di-ro/sistema-di.md): carcasas T33, monitor TDS, tubería y manómetro para completar el tratamiento
- [Resina DI](di-ro/resina-xepta-rodi.md): XEPTA RODI RESIN; compra de presentación de 1 kg comunicada el 19/10/2026
- [ARKA myAQUA In-Line TDS Meter (TDSIL)](arka-myaqua-in-line-tds/arka-myaqua-in-line-tds.md): medidor en línea para circuitos RO
- [Depósito GRAF de 15 L](dd-h2ocean-compact-ato/graf-barril-agroalimentario-15l.md). Referencia de diseño.
- [Monitor de tres puntos HM Digital TRM-1](di-ro/monitor-tds-hm-digital-trm-1.md) · [Manómetro](di-ro/manometro-the-water-filter-men.md) · [Carcasas](di-ro/carcasas-t33.md) · [Conexiones](di-ro/tubo-conexiones-huaziz.md)

### Circulación y procesamiento

- [Sicce Shark Skimmer 300](sicce-shark-skimmer-300/sicce-shark-skimmer-300.md)
- [Sicce Micra](sicce-micra/sicce-micra.md). Bomba de retorno anterior, utilizada también para [mezclar agua](../../cambios-de-agua.md#referencias-para-cambios-de-agua)
- [Jebao DC-650](jebao-dc-650/jebao-dc-650.md). Retorno instalado desde el 31/10/2026. [Transcripción del manual y el embalaje](jebao-dc-650/manual-transcripcion.md)
- [Sicce Micra Plus 600](sicce-micra-plus-600/sicce-micra-plus-600.md). Referencia anterior corregida el 19/10/2026.
- [Mantis Tourbon 60](mantis-tourbon-60/mantis-tourbon-60.md)
- [D-D Universal Media Bags — RMB001](dd-universal-media-bags-rmb001/dd-universal-media-bags-rmb001.md): bolsas para medios filtrantes

### Luz y temperatura

- [AI Prime 16HD Reef](ai-prime-16hd-reef/ai-prime-16hd-reef.md)
- [AI Prime Hanging Kit](ai-prime-hanging-kit/ai-prime-hanging-kit.md): accesorio de suspensión de la familia Prime
- [ICA Temperamatic Pro 100 W](ica-temperamatic-pro-100w/ica-temperamatic-pro-100w.md): termocalentador para agua dulce y salada

## Limpieza y mantenimiento manual

- [Cepillo de dientes de cerdas suaves](cepillo-dientes-cerdas-suaves/cepillo-dientes-cerdas-suaves.md)
- [Seachem Algae Scraper 31 cm](seachem-algae-scraper-31cm/seachem-algae-scraper-31cm.md)
- [TUNZE Care Magnet nano](tunze-care-magnet-nano/tunze-care-magnet-nano.md)
- [XGB-830](xgb-830/xgb-830.md). Limpieza y trasvases puntuales.

## Sensores y monitorización

- [DanoPlus DP-414](danoplus-dp-414/danoplus-dp-414.md)
- [SONOFF S60ZBTPF](sonoff-s60zbtpf/sonoff-s60zbtpf.md)
- [SONOFF SNZB-02LD](sonoff-snzb-02ld/sonoff-snzb-02ld.md) · [Integración y pruebas de la sonda](sonoff-snzb-02ld/home-assistant-zigbee2mqtt.md)
- [SONOFF SNZB-05P](sonoff-snzb-05p/sonoff-snzb-05p.md)
- [Excellux ZG-109TDS](zigbee-7-en-1-monitor-calidad-agua/excellux-zg-109tds.md)
- [Termómetro de cristal ICA KA21](termometro-cristal-ica-ka21/termometro-cristal-ica-ka21.md)

Para interpretar la salinidad y el fosfato, consulta también el [refractómetro D-D](../../quimica/salinidad/dd-atc-natural-sea-water-refractometer.md) y el [fotómetro HI736](../../quimica/fosfato/hanna-hi736.md). Los métodos están reunidos en [Química del agua](../../quimica/README.md#consultar-un-parámetro).

## Integraciones

Las integraciones de Home Assistant y Zigbee2MQTT se encuentran junto a la ficha del equipo correspondiente. La compatibilidad y las entidades disponibles dependen del modelo y del soporte vigente de Zigbee2MQTT.

| Qué se quiere seguir | Documentación de la integración | Qué comprobar por separado |
| --- | --- | --- |
| Alimentación eléctrica | [S60ZBTPF](sonoff-s60zbtpf/home-assistant-zigbee2mqtt.md) y [ficha ampliada del mismo modelo](sonoff-s60zbtpf/sonoff-iplug-s60zbtpf.md) | Qué aparato estaba conectado en la fecha de la lectura. |
| Agua en movimiento | [Mantis](mantis-tourbon-60/home-assistant-zigbee2mqtt.md) · [Espumador](sicce-shark-skimmer-300/home-assistant-zigbee2mqtt.md) · [ATO previsto](dd-h2ocean-compact-ato/home-assistant-zigbee2mqtt.md) | Movimiento local, recogida en copa o aporte de agua, según la función. |
| Luz | [Prime](ai-prime-16hd-reef/home-assistant-zigbee2mqtt.md) | Perfil activo y luz medida a la altura de la colonia. |
| Avisos y medición | [Detector de agua](sonoff-snzb-05p/home-assistant-zigbee2mqtt.md) · [Monitor Excellux](zigbee-7-en-1-monitor-calidad-agua/home-assistant-zigbee2mqtt.md) | Punto sensible, magnitud disponible y hora de la última comunicación. |
