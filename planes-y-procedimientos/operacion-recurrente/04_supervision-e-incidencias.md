# Supervisión e incidencias de Veril

[Inicio](../../README.md) · [Rutinas y mantenimiento](README.md) · [Principios de supervisión](../../conocimiento/08_practicas/03_supervision-y-automatizacion.md)

Esta guía ayuda a interpretar lo que ya está documentado y a reconstruir un episodio. Para conocer el estado de un equipo en un momento concreto hace falta una observación de ese momento.

## Elegir el punto de partida

| Qué ha llamado la atención | Dónde mirar | Qué distinguir |
| --- | --- | --- |
| Dos resultados distintos de un test | [Cómo registrar la medición](../../quimica/README.md#cómo-registrar-una-medición) | Método, muestra, fecha, unidad, escala y lectura original |
| Temperatura inesperada | [Sonda y contraste manual](../../quimica/temperatura/README.md) | Hora de la consulta, hora del último mensaje y hora de la última muestra numérica |
| Orden de climatización | [Control térmico](../../sistema/04_control-termico.md#lógica-piloto-instalada) | Condición, persistencia, orden emitida y respuesta física |
| Toma disponible, caudal en duda | [Alimentación del retorno](../../sistema/01_dimensiones/03_hidraulica.md#alimentación-y-protección-eléctrica-del-retorno) | Comunicación, estado eléctrico, movimiento visible y caudal medido |
| Aviso de agua | [Funciones del detector](../../conocimiento/04_hardware/sonoff-snzb-05p/home-assistant-zigbee2mqtt.md) | Detección binaria, origen del agua y continuidad de la comunicación |
| Nivel distinto del habitual | [Niveles de la urna](../../conocimiento/04_hardware/urna/tecnica.md#niveles-de-agua) · [Comparar las cámaras](../../aprender/niveles.md) | Cámara observada, régimen de retorno y reposiciones |
| Cambio en una colonia | [Plan de observación](../maduracion/04_plan-indicadores-visuales-corales.md) | Patrón previo, condiciones de comparación y velocidad del cambio |
| Película u organismo nuevo | [Identificación rápida](../../conocimiento/08_practicas/04_diagnostico-y-bioseguridad/identificacion-rapida.md) | Descripción visible, posibles identidades y observación que las separaría |

## Qué está documentado para cada equipo

- El **piloto de refrigeración** utiliza la sonda de agua y envía órdenes al Rowenta. La [comprobación física disponible](../../sistema/04_control-termico.md#estado-de-validación) corresponde a un episodio concreto.
- El **calentador ICA** tiene una [ubicación comunicada](../../conocimiento/04_hardware/ica-temperamatic-pro-100w/ica-temperamatic-pro-100w.md#aplicación-comunicada-en-veril). La lógica del piloto descrita para el Rowenta no dirige su termostato.
- La **toma del retorno** tiene una asociación documentada con la Jebao. La medida eléctrica y la [prueba de caudal](../../aprender/retorno.md) describen magnitudes distintas.
- La **ficha del detector de agua** recoge funciones, ejemplos de avisos y pruebas propuestas. Los ejemplos no acreditan una automatización activa en Veril.

## Qué enseñan los episodios de Veril

| Episodio | Conclusión respaldada | Pregunta que requiere otra evidencia |
| --- | --- | --- |
| [Microburbujas, 5 y 6 de septiembre](../../aprender/incidencias-del-retorno.md#1-la-bomba-queda-parcialmente-descubierta) | Tras añadir agua y reactivar el retorno, la bomba permaneció sumergida sin microburbujas anómalas durante la observación. | Si vuelve a bajar el nivel, ¿qué ocurre simultáneamente en las demás cámaras? |
| [Regla térmica, 22 a 24 de septiembre](../../aprender/automatizacion.md#por-qué-se-envió-la-orden) | Una regla intermedia se activó por una señal del despacho. Se validó la regla basada en el agua. | ¿Qué señal inició la siguiente sesión bajo la versión corregida? |
| [Piloto térmico, 27 de septiembre](../../aprender/automatizacion.md) | El propietario confirmó el modo y la consigna del Rowenta. | ¿Cómo evolucionó la temperatura del agua entre actualizaciones de la sonda? |
| [Toma del retorno, 29 de septiembre](../../aprender/incidencias-del-retorno.md#2-la-salida-vuelve-a-encenderse-y-la-pantalla-indica-apagado) | La función temporizada ya estaba desactivada al revisar los límites eléctricos. | ¿Coincidieron el estado comunicado y la respuesta física a lo largo de otra maniobra? |
| [Soporte de biobolas, octubre y noviembre](../../aprender/piezas-3d.md#de-la-tapa-rota-al-soporte-instalado) | Se probó la rosca, se verificaron cuatro columnas y después se documentó la colocación de las biobolas. | ¿Cómo quedó la tapa tras retirar sus propios apoyos? |
| [Retorno, 19 y 31 de octubre](../../aprender/historial-retorno.md) | El caudal medido aumentó tras limpiar y reinstalar la Sicce. La sustitución por la Jebao fue posterior. | ¿Qué caudal entrega la Jebao en el mismo punto? |
| [Método de KH, 25 de octubre](../../aprender/cambio-de-metodo.md) | El propietario identificó un problema en la serie anterior y comunicó una lectura con el método correcto. | ¿Qué datos originales permitirían revisar cada resultado anterior? |
| [Nitrato, 6 de noviembre](../../aprender/tests-discrepantes.md) | Los dos métodos dieron cifras distintas antes del cambio. | ¿Qué explica la diferencia entre métodos? |

## Del aviso a la siguiente revisión

| Señal inicial | Comprobación inmediata que responde a la señal | Pregunta para la siguiente visita |
| --- | --- | --- |
| La toma vuelve a comunicar | Separar hora del último mensaje, potencia indicada y agua visible en la salida. | ¿Se mantiene el [caudal medido con ese ajuste](../../aprender/rendimiento-del-retorno.md)? |
| El nivel vuelve a la marca | Identificar cámara, estado del retorno y reposiciones que coincidieron. | ¿Cómo evoluciona el nivel con el mismo régimen y cuánto ha variado el depósito? |
| El aviso de agua desaparece | Distinguir una lectura nueva del detector de una interrupción de mensajes. | ¿Qué se observó en el punto sensible y en el posible origen del agua? |

Una incidencia puede orientar el [mantenimiento preventivo](05_mantenimiento-preventivo.md#al-revisar-instrumentos-y-equipos). Para revisar una frecuencia, compara episodios de la misma unidad y conserva las diferencias de ajuste o montaje.

## Reconstruir un episodio

1. **Situar la señal.** Anotar el equipo, su ubicación, qué se observó y la hora disponible. Si hay una lectura remota, identificar a qué momento corresponde.
2. **Ordenar los hechos.** Separar mensajes automáticos, observaciones directas, actuaciones y resultados. Conservar las horas de cada fuente, aunque no coincidan.
3. **Delimitar la recuperación.** Identificar qué volvió a funcionar y qué evidencia lo demuestra. Una conexión recuperada puede coexistir con una función física todavía sin comprobar.
4. **Revisar la decisión.** Si el episodio cambia la interpretación de una regla, conservar la versión que se aplicaba entonces y comparar los resultados antes de atribuir una causa.

Para registrar una actuación, incluir solo hechos y lecturas disponibles. Las hipótesis y los ejercicios de interpretación se pueden estudiar aparte.

[Practicar con un aviso y una interrupción de suministro](../../aprender/incidencias.md) · [Comparar decisiones](../../aprender/decisiones.md) · [Diario por procesos](../../operaciones/README.md#seguir-un-proceso)
