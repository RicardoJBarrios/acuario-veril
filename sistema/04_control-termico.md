# Control térmico de Veril

[Ejercicio de interpretación de telemetría](../aprender/temperatura.md) · [Instrumentos de contraste](../quimica/temperatura/README.md)

[Reconstruir una sesión](../aprender/automatizacion.md) · [Practicar con los umbrales](../aprender/control-termico.md) · [Evaluar un cambio de lógica](../aprender/decisiones.md)

## Alcance y objetivo

Esta ficha describe el plan térmico vigente y su implementación piloto en Home Assistant. La temperatura que se intenta proteger es la del agua, medida por `off-sns-05`, cuya sonda está sumergida en la cámara del skimmer. El Rowenta climatiza el despacho; sus 24 o 25 °C son consignas del aire acondicionado, no objetivos directos del agua.

El objetivo normal del agua es **24,5–26,5 °C**, con zona preferida **25–26 °C**. Las bandas completas y sus consecuencias están en [Régimen térmico adoptado](README.md#régimen-térmico-adoptado).

## Diseño del controlador

El control combina la temperatura real del agua con señales del entorno para adelantarse a la acumulación de calor. Los sensores `off-sns-01`, `off-sns-06` y `off-sns-08` describen tres ubicaciones del despacho y se evalúan por separado; la previsión horaria de Home Assistant aporta una señal anticipativa exterior. Ninguna de estas señales sustituye a una lectura válida del agua.

La instalación actual usa un único evaluador de estados. Desde el 28 de octubre de 2026 utiliza también, como prueba, las derivadas de temperatura del agua de 30 y 60 minutos para anticipar la refrigeración. Son señales exploratorias: su utilidad para controlar el equipo todavía no está validada. El respaldo por temperatura funciona sin ellas. El estado térmico del agua y el estado de la telemetría son cuestiones distintas.

## Lógica piloto instalada

| Condición de entrada o salida | Estado/acción del Rowenta |
| --- | --- |
| Agua ≥26,5 °C durante 10 min y, además, 2 de 3 sensores ambientales frescos ≥29,0 °C o previsión horaria ≥30,0 °C dentro de las próximas 6 h | Preventivo: frío, consigna 25 °C, ventilador alto |
| Agua ≥26,5 °C y tendencia anticipativa válida durante 5 min, o agua ≥26,8 °C durante 5 min | Refrigeración: frío, consigna 25 °C, ventilador alto |
| Agua ≥28,0 °C | Protección: frío, consigna 24 °C, ventilador alto |
| Desde Protección, agua <27,5 °C durante 15 min | Reducir a refrigeración: frío, consigna 25 °C, ventilador alto |
| En una sesión bajo control de la automatización, agua ≤26,2 °C durante 15 min | Enviar apagado y volver a Normal |

La tendencia anticipativa requiere que ambas derivadas sean numéricas, se hayan actualizado en los últimos 20 min y sean al menos +0,05 °C/h. Proyecta dos horas con la menor de las dos pendientes y actúa cuando esa proyección alcanza 27,0 °C. Esta proyección es una aproximación lineal, no una predicción validada. Si falta o envejece una derivada, esa rama no actúa; el respaldo de 26,8 °C sigue disponible mientras la telemetría del agua sea válida.

La temperatura exterior prevista puede anticipar carga térmica, pero no enciende el Rowenta por sí sola: la condición de agua ≥26,5 °C durante 10 min también debe cumplirse. El umbral preventivo interior requiere dos sensores frescos; la rama de respaldo por temperatura del agua no depende de ellos. Las condiciones candidatas se reevalúan y su tiempo de persistencia se conserva en un helper; la rama de refrigeración tiene prioridad sobre la preventiva.

En esta tabla, **ventilador `high` se refiere al ventilador interno del Rowenta**. El piloto no incluye un ventilador adicional dirigido a la superficie del acuario. Ese sería otro mecanismo —refrigeración evaporativa— y no forma parte de las reglas actuales; aumentaría la pérdida de agua y dependería de reposición con RO/DI. Véanse los límites generales de [temperatura y evaporación](../quimica/temperatura/temperatura.md).

## Extremo frío y preparación de calefacción

El propietario comunicó que colocó el [ICA Temperamatic Pro de 100 W](../conocimiento/04_hardware/ica-temperamatic-pro-100w/ica-temperamatic-pro-100w.md#aplicación-comunicada-en-veril) junto a las biobolas. La regulación propia del calentador y la automatización del Rowenta son funciones distintas. La ficha del ICA conserva los límites de lo comprobado sobre el equipo.

Las [bandas térmicas de Veril](README.md#régimen-térmico-adoptado) explican cómo interpretar las temperaturas bajas. Los criterios de diseño que siguen sirven para revisar una futura coordinación de la calefacción y la refrigeración.

Si se observa menos de 24,0 °C se valorarán estabilidad, duración y tendencia; en 23,0–24,0 °C se investigará especialmente si la excursión persiste. Por debajo de 23,0 °C se validarán la antigüedad de la telemetría de `off-sns-05` (máximo operativo actual: 20 min) y, si es posible, una medición independiente. Por debajo de 22,0 °C la comprobación será prioritaria. Después se valorarán temperatura ambiente y los mínimos propios de la fauna presente. **El piloto de Home Assistant descrito aquí no incluye alarma de frío ni órdenes de calefacción.**

Las fuentes no definen una frontera biológica universal a 23 °C. La guía histórica de corales difundida por Tropical Marine Centre indicaba 23–26 °C. La guía de OATA para corales blandos indica 24–26 °C. Tropical Marine Centre, en su guía general, indica 24–26 °C como óptimo marino y aconseja evitar <24 °C para peces tropicales; se conserva como recomendación comercial general, no como umbral experimental. En *Acropora millepora*, 23 °C durante 10 semanas se asoció a mayor pigmentación y densidad de Symbiodiniaceae bajo un protocolo concreto. En cambio, un estudio de diez especies de peces damisela encontró que entre 29 y 23 °C disminuyó el rendimiento de natación y el margen para actividad, con magnitud dependiente de la especie. Estas pruebas no demuestran daño agudo en Veril, pero apoyan separar excursiones tolerables de un régimen normal para una comunidad mixta ([corales blandos de OATA](https://ornamentalfish.org/what-we-do/advice-information/care-sheets/corals/how-to-look-after-soft-corals/), [guía general TMC](https://tropicalmarinecentre.com/uk/fan-and-temperature-control), [Nielsen et al. 2020](https://doi.org/10.1007/s00338-019-01881-x), [Johansen et al. 2015](https://doi.org/10.1093/conphys/cov039), [Helgoe et al. 2024](https://doi.org/10.1111/brv.13042)).

### Criterios de diseño y comprobaciones previstas

Estos puntos describen el plan original de calefacción. La colocación comunicada del ICA no acredita que se hayan realizado todas las pruebas.

1. Revisar el límite inferior de temperatura de cada especie finalmente elegida y conservar como requisito del sistema el más restrictivo compatible con la comunidad.
2. Registrar el mínimo estacional del despacho y del agua, distinguiendo lecturas frescas de valores retenidos y contrastando `off-sns-05` con un termómetro independiente.
3. Elegir un calentador marino adecuado al volumen nominal adoptado de **75 L**, al diferencial entre el ambiente frío previsto y el objetivo, y a las condiciones de circulación y montaje. La potencia no se resolverá únicamente a partir de los litros.
4. Mantener el termostato integrado del calentador como regulación local y prever una protección independiente contra sobrecalentamiento. HA podrá supervisar y alarmar, pero no se considerará el único corte de seguridad.
5. Definir y probar la coordinación calefacción–Rowenta con una zona muerta que impida órdenes opuestas, junto con consignas, persistencias de alarma, estado ante sensor obsoleto y recuperación tras un reinicio.
6. Probar la lectura y el ciclo del termostato con un instrumento independiente antes de confiarle el mantenimiento del agua; validar la ubicación del calentador en circulación y su separación de la sonda.

El diseño inicial planteaba anticiparse a una bajada por debajo de 23 °C. El calentador debería ayudar a mantener el mínimo habitual aproximadamente en **24,5–25 °C**. Ese es un objetivo de diseño, no una consigna ni un umbral ON/OFF adoptado. La histéresis, tiempos, alarmas, acción al perder telemetría y coordinación con el Rowenta se definirán con la fauna elegida, el calentador concreto y datos reales de inercia. La lógica de refrigeración se documenta por separado en la [tabla del piloto](#lógica-piloto-instalada).

## Protección, autoridad y límites

- `off-sns-05` se considera utilizable si Zigbee2MQTT comunicó en los últimos 20 min. Si la telemetría supera esa edad, no está disponible o la sincronización IR se pierde, el controlador inhibe nuevas órdenes y notifica la incidencia; no inventa una temperatura ni apaga a ciegas una sesión en curso.
- Hay un mínimo de 3 min entre un comando de apagado y un nuevo encendido. La marca del último apagado se conserva en `input_datetime.veril_thermal_last_ac_power_off`.
- La automatización está configurada para iniciar habilitada tras reiniciar Home Assistant. La marca de 3 min se persiste, pero su comportamiento después de un reinicio aún no se ha probado en un ciclo físico.
- Las alarmas son 28,5 °C (`warning`), 29 °C (`critical`) y 30 °C (`emergency`).
- El Rowenta recibe órdenes por infrarrojos unidireccionales. Los *shadows* de HA describen órdenes/valores estimados y no verifican el estado físico. La verificación física depende de observación directa.
- El piloto mantiene los valores medidos del despacho y la previsión como contexto de carga. Aún no se ha aislado cuánto del calentamiento del agua corresponde al clima exterior, fuentes internas o su retardo.
- El piloto regula la refrigeración del despacho. El control del calentador y la separación entre las consignas de calefacción y refrigeración quedan fuera de esta lógica.

## Estado de validación

El piloto se instaló el 27 de septiembre de 2026 y la comprobación de configuración de Home Assistant no devolvió errores. A las **17:11 WEST**, HA mostró **28,8 °C**, comunicación de **0 min** de antigüedad y estado `protection`. A las **17:28 WEST**, HA seguía mostrando 28,8 °C para el agua, el controlador en `protection` y la alarma en `warning`; el último valor numérico de agua se había actualizado a las 17:11 WEST. Después, el propietario confirmó que el Rowenta estaba en frío, a 24 °C y con ventilador alto. La integración no proporciona confirmación física de retorno.

El 28 de octubre se cambió el piloto a los umbrales y a la proyección descritos arriba. En el histórico disponible desde el 18 de octubre, dos sesiones iniciadas por la automatización los días 26 y 27 comenzaron con agua a 27,5 °C; el sensor indicó 27,4 °C a los 30 min, 27,3 °C a los 60 min y 27,0 °C a las dos horas en ambos casos. Los estados lógicos y las lecturas son telemetría, no confirmación física del aparato ni prueba causal. La configuración nueva y su capacidad de evitar 27 °C necesitan observación en ciclos reales. Las series anteriores y los límites de interpretación están en el [registro de puesta en servicio y mediciones](../operaciones/2026/09.md#dia-27).

## Seguimiento necesario

Registrar episodios físicos con hora de inicio y fin, modo, consigna y ventilador confirmados por observación; temperatura del agua y edad de su mensaje; los tres sensores ambientales y su humedad; previsión horaria y temperatura exterior observada de Santa Cruz cuando esté disponible; y cambios concurrentes conocidos. Mantener las marcas horarias y no interpolar mediciones asíncronas. Un episodio antes/después es una observación contextual, no una prueba causal por sí solo.

Revisar el piloto tras varios episodios para comprobar la respuesta del aire y del agua, el retardo, la frescura y el comportamiento de las derivadas, las ramas ambientales y meteorológicas, los falsos arranques, la telemetría y las salidas automáticas. Ajustar umbrales y pendientes solo después de contrastar la evidencia de esos ciclos.
