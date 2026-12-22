# Análisis ICP de agua marina

[Procesos](README.md) · [Comparar el laboratorio con un test doméstico](../../aprender/informe-icp.md)

## Qué es

Un análisis ICP es un servicio de laboratorio para conocer la composición de
una muestra de agua. En acuariofilia marina se emplea sobre todo para contrastar
elementos mayoritarios, oligoelementos y posibles contaminantes que no forman
parte de la rutina doméstica.

El nombre comercial no identifica por sí solo un método ni una lista universal
de parámetros. Antes de comparar dos informes hay que conservar el laboratorio,
la versión del análisis, la fecha, las unidades, los límites de cuantificación y
si se analizó también agua de ósmosis.

## Cómo funciona

En la variante habitual, **ICP-OES** (*inductively coupled plasma optical
emission spectrometry*), el laboratorio introduce una alícuota preparada de la
muestra en un plasma de argón. Los átomos e iones emiten luz en longitudes de
onda características; el espectrómetro compara esa emisión con calibraciones
para estimar concentraciones elementales. La técnica permite medir varios
elementos en una misma muestra, pero el resultado depende de la preparación,
la matriz salina, la calibración y el límite de cuantificación aplicable a cada
elemento.

Algunos laboratorios combinan ICP-OES con **ICP-MS**. La segunda técnica detecta
iones por su relación masa/carga y puede aportar sensibilidad para determinados
elementos traza a concentraciones muy bajas. No es automáticamente “mejor” para
toda decisión: importa qué analito se busca, el intervalo informado y cómo el
laboratorio controla las interferencias de agua marina.

## Qué aporta y qué no demuestra

Un ICP puede ayudar a:

- Construir una línea base de elementos mayoritarios y traza.
- Detectar una desviación elemental o un contaminante potencial que justifique
  investigar equipos, agua de aporte, sal, aditivos o fuentes externas.
- Contrastar una titulación doméstica de calcio o magnesio cuando la diferencia
  se repite y la decisión tiene consecuencias.
- Comparar la evolución de una misma muestra de Veril cuando se conserva el
  mismo laboratorio, variante y contexto de toma.

No demuestra por sí solo:

- Que el biofiltro procese una carga de amonio o que el ciclado haya terminado.
- Que el sistema esté ecológicamente maduro o preparado para una población
  concreta.
- El pH, la actividad biológica, el oxígeno, la estabilidad diaria ni la
  especiación química completa de cada elemento.
- Una causa única ni una dosis segura de corrección. Un valor anómalo requiere
  confirmar la muestra, revisar el método y localizar una causa plausible antes
  de añadir o retirar productos.

Los nutrientes y las especies químicas que un proveedor informe fuera de la
técnica ICP deben leerse según el método complementario declarado. No deben
equipararse sin más con un resultado elemental de fósforo o nitrógeno.

## Toma de muestra y trazabilidad

El kit y las instrucciones del laboratorio prevalecen sobre cualquier pauta
general. El procedimiento mínimo trazable es:

1. Elegir una muestra representativa del estado estable que se quiere conocer,
   sin tomarla de un recipiente de dosificación, del agua nueva ni de una zona
   estancada.
2. Usar exclusivamente los viales, etiquetas y embalaje indicados por el
   proveedor; evitar contacto con grifos, detergentes, metales, dedos, polvo o
   recipientes no indicados.
3. Registrar fecha y hora, salinidad, temperatura, pH, KH, NO3, PO4 y cualquier
   cambio de agua, aditivo, limpieza, alimento o incidencia reciente que pueda
   contextualizar el informe.
4. Si el servicio incluye muestra RO/DI, tomarla siguiendo la instrucción del
   kit y registrar los TDS de las posiciones disponibles; un TDS bajo no es por
   sí solo una caracterización elemental completa.
5. Activar el código, etiquetar y enviar según el plazo y la dirección del
   laboratorio. Conservar la confirmación de envío y el informe original.

## Interpretación responsable

La comparación útil es longitudinal: mismo laboratorio, misma variante,
salinidad comparable y una intervención conocida entre dos muestras. Ante una
desviación aislada, primero se comprobarán la identidad y representatividad de
la muestra, las unidades, los límites de cuantificación y la coherencia con los
tests domésticos. Después se investigarán fuentes plausibles. Solo entonces se
decidirá si procede una corrección gradual y, si tiene relevancia, una muestra
de confirmación.

Las recomendaciones automáticas del portal del laboratorio son información del
proveedor, no una orden de dosificación para Veril. Se registrarán como tales y
se contrastarán con la configuración, la biología y el historial local.

## ¿De qué agua habla el informe?

El [informe del lote 4502148 de Aquaforest Reef Salt](../05_productos/02_aquaforest-reef-salt/aquaforest-reef-salt.md#análisis-icp-oes-del-lote-4502148) recoge **7.8 dKH** y **35 ppt**. El [resumen de Veril del 16 de diciembre](../../estado-del-sistema.md#mediciones-fechadas) recoge **7,3 dKH** y **35,5 ppt**. ¿Se consumieron 0,5 dKH?

<details>
<summary>Reconstruir el origen de cada muestra</summary>

La resta 7,8 − 7,3 = 0,5 dKH compara dos aguas distintas. El informe caracteriza una muestra del lote. La segunda cifra procede del acuario. También cambia la salinidad. Que el informe incluya el KH junto a resultados elementales tampoco indica qué técnica se utilizó para esa determinación.

Para estudiar la preparación de una tanda interesa medir esa mezcla concreta. Para estimar [cómo evolucionó la alcalinidad de la urna](../../aprender/consumo-kh.md), compara muestras de la urna en dos momentos y revisa qué entró y salió entre ambos. Para contrastar laboratorio y test doméstico, el [ejercicio de la muestra dividida](../../aprender/informe-icp.md) mantiene común el origen del agua.

</details>

## Aplicación en Veril

La cadencia por fases, los kits candidatos y el procedimiento de registro de
Veril se definen en el [plan transversal de medición y
tests](../../planes-y-procedimientos/operacion-recurrente/02_medicion-y-tests.md#análisis-icp-de-laboratorio).
Esta ficha no decide una frecuencia universal ni una marca concreta.

## Fuentes

- [ATI Laboratory Analysis Pro](https://shop.atiaquaristik.com/en/icp-lab-analysis-pro-eu-non-eu/3000011EU/): variantes, parámetros declarados y procedimiento de activación y envío.
- [Fauna Marin Reef ICP](https://www.faunamarin.de/reef-icp/): alcance declarado de su análisis ICP de agua marina.
- [Aquaforest ICP Tests](https://aquaforest.eu/en/products_/lab/icp-tests/): variantes de muestra marina y de agua RO.
- Modern Reef comercializaba el análisis Pro Duo. La [ficha de ICP Flex Duo](https://www.modernreefusa.com/shop/icp-ic-reef-lab-water-analysis/icp-flex-duo-1-set-1-icp-reef-water-icp-flex-1-ro-di-water-analysis-pro/) permite comparar el análisis de agua de arrecife y de ósmosis en otra presentación. Los paneles pueden diferir.
- [Thermo Fisher, ICP-OES en muestras de agua](https://documents.thermofisher.com/TFS-Assets/CMD/Application-Notes/an-44480-icp-oes-multielements-water-din11885-an44480-en.pdf): aplicación técnica y condiciones de introducción de muestra en ICP-OES.
