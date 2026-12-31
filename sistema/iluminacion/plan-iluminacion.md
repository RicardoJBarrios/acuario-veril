# Plan de iluminación de Veril

El **31/12/2026** el propietario confirma que ha aplicado **Arrecife 75**, con ciclo completo y **aclimatación automática de myAI al 65 %. Ese día ajusta la duración de 30 a **20 días****. El programa anterior era Azul 55 de 09:00 a 17:00 con rampas de 1 h.

[Programa y canales](#programa-y-canales) · [Aclimatación automática](#aclimatación-automática) · [Dosis diaria](#fotoperiodo-y-dosis-diaria) · [Seguimiento](#seguimiento) · [Mapa de luz](mapa-de-luz.md).

## Capturas de la configuración

El **31/12/2026 a las 16:59**, las capturas de myAI muestran Arrecife 75 con Sunrise a las **09:00**, Sunset a las **19:00**, Ramp Time de **2 h** y los canales de la tabla. La pantalla de aclimatación indica **ON**, **20 Days Remaining** y **Start Intensity 65 %**. La hora corresponde a las capturas.

[Captura del programa](fotos/myai-2026-12-31-arrecife-75.jpg) · [Captura de aclimatación](fotos/myai-2026-12-31-aclimatacion.jpg).

## Programa y canales

Horario de Canarias. Encendido a las **09:00**, ascenso hasta las **11:00**, meseta hasta las **17:00** y descenso hasta las **19:00**. Cada rampa dura **2 h**. La jornada total es de **10 h**, con **6 h** de meseta y **8 h equivalentes al pico**, bajo el modelo de rampas lineales.

| Canal | Arrecife 75 al final | Inicio al 65 % |
| --- | ---: | ---: |
| UV | 45 % | 29,25 % |
| Violet | 45 % | 29,25 % |
| Royal Blue | 75 % | 48,75 % |
| Blue | 75 % | 48,75 % |
| Green | 5 % | 3,25 % |
| Deep Red | 3 % | 1,95 % |
| Cool White | 24 % | 15,6 % |
| Moonlight | 0 % | 0 % |

Los mínimos quedan a cero. La columna inicial es el producto aritmético por 0,65 de los máximos programados. La aplicación puede mostrar valores redondeados. Los porcentajes son consignas del controlador y se contrastan con el PPFD medido.

## Aclimatación automática

Se configura el programa completo y se aplica sobre él el efecto de aclimatación. La intensidad inicial deseada es **65 % de la programada**, equivalente a una **reducción del 35 %**. La función vuelve progresivamente al 100 % a lo largo de los 20 días. Afecta a toda la pantalla y a todos los habitantes.

1. Guarda los ajustes anteriores como referencia. Programa Arrecife 75 con el horario y los canales de esta ficha.
2. En myAI abre **Dashboard → Effects → Acclimation**. Indica el periodo de 20 días y el ajuste que conserve inicialmente el 65 % de intensidad. La captura del 31/12 muestra el campo **Start Intensity** al 65 %.
3. Revisa las fechas de inicio y final, la curva, los máximos efectivos y Moonlight a cero. Registra el ajuste realmente aplicado y la hora en Operaciones.
4. Con inicio el 31/12/2026, 20 días después corresponde al **20/01/2027**. Confirma la fecha que muestre myAI, especialmente si cuenta fechas inclusivas.

AquaIllumination permite elegir intensidad inicial y periodo, y propone como referencia general 50 % durante 30 días. El 65 % de este plan procede de la comparación de dosis de Veril. [Instrucciones del fabricante](https://support.aquaillumination.com/hc/en-us/articles/360046180734-AI-Light-Using-the-Effects).

## Fotoperiodo y dosis diaria

En La Baja, el modelo de Azul 55 estima un pico de **52** en la escala directa del DP-414. Con 8 h totales y rampas de 1 h, son 7 h equivalentes al pico. Arrecife 75 dio **70** en la lectura directa de esa zona. Con 10 h totales y rampas de 2 h, son 8 h equivalentes al pico.

La dosis se calcula como **DLI = PPFD × horas equivalentes × 0,0036**.

| Situación en La Baja | Pico en escala DP-414 | Horas equivalentes | DLI sin factor | DLI con ×1,25 |
| --- | ---: | ---: | ---: | ---: |
| Azul 55 anterior | 52, estimado | 7 | 1,3104 | 1,638 |
| Arrecife 75 al 65 % | 45,5, estimado | 8 | 1,3104 | 1,638 |
| Arrecife 75 al 100 % | 70, medido en el mapa | 8 | 2,016 | 2,52 |

PPFD en µmol·m⁻²·s⁻¹ y DLI en mol·m⁻²·día⁻¹. La equivalencia inicial resulta de **(52 × 7) ÷ (70 × 8) = 0,65**. Reparte una dosis diaria modelada similar durante una jornada mayor, con un pico menor. El cálculo supone respuesta proporcional al ajuste de intensidad. El cambio de espectro, la geometría y la respuesta del sensor limitan la equivalencia física. El factor ×1,25 es orientativo y conserva su alcance en el [mapa de luz](mapa-de-luz.md).

### Caso de dosis diaria en La Baja

La fórmula anterior permite comparar el inicio y el final. Para otro punto, toma su lectura del mapa a Arrecife 75 y multiplica por la fracción de aclimatación y por ocho horas equivalentes. Es una estimación mientras no se mida el ajuste efectivo en ese emplazamiento.

## Fundamento y límites del régimen

La ventana de diez horas, con dos rampas de dos horas y seis horas de meseta, constituye un ciclo de mantenimiento razonable para este arrecife de blandos y LPS. Las rampas distribuyen la luz y facilitan la observación. BRS sitúa las ventanas habituales en 8–12 h y presenta un ejemplo de diez horas con otro reparto de rampas y meseta. [Guía de horarios](https://www.bulkreefsupply.com/content/post/best-reef-tank-lighting-schedule).

El espectro conserva predominio azul, con blanco, verde y rojo contenidos. Es una combinación local medida en Veril. Los porcentajes de cada canal representan consignas y su reparto admite ajustes estéticos. El modo HD de la Prime permite redistribuir capacidad entre canales. [Características de la Prime 16HD](https://www.aquaillumination.com/products/prime).

El 65 % es un punto de partida calculado con el pico estimado de Azul 55 y el punto de Arrecife 75 medido en La Baja. La igualdad aritmética de DLI tiene alcance aproximado por el cambio de espectro, el pico menor, la jornada mayor y la respuesta del sensor. El factor ×1,25 procede de otras unidades y conserva su carácter orientativo. La observación de los zoas y las lecturas repetibles del DP-414 permiten valorar el ajuste local.

Entre el inicio al 65 % y el final al 100 %, la dosis modelada aumenta **53,8 %**. El periodo aplicado de 20 días reparte ese aumento. La duración inicial de 30 días se modificó el 31/12. El final se mantiene sujeto a la respuesta del acuario. En La Baja se parte de ≈45,5 y se llega a 70 en la escala directa del instrumento, equivalentes de forma orientativa a ≈56,9 y 87,5 al aplicar ×1,25. La referencia final encaja con el extremo bajo de las bandas de mantenimiento publicadas para muchos zoántidos, con diferencias entre variedades. [Guía de zoántidos](https://www.bulkreefsupply.com/content/post/coral-care-guide-zoanthids).

Para los futuros corales, cada emplazamiento tiene su propia luz y sombreo. El régimen general se contrasta con especie, procedencia y posición, especialmente para la Stylophora opcional. La configuración de la pantalla y el mapa general permiten planificar esas comprobaciones.

## Seguimiento

Durante la subida observa todas las colonias, con fotos comparables y en la misma fase del ciclo. El seguimiento contempla apertura, extensión, color, tejido, sombras y respuesta al flujo. El estiramiento aislado tiene varias explicaciones y se interpreta con el conjunto.

Si aparece cierre persistente, pérdida de color o deterioro del tejido, pausa el aumento y revisa también agua, corriente, contactos y equipo. Revisar a los 5–7 días, aproximadamente entre el 5 y el 7 de enero, y volver a comparar alrededor del 10 y del 15 de enero. El final aritmético es el 20 de enero, sujeto a la fecha que muestre myAI. Registra cualquier ajuste del efecto y sus fechas.

Mide el PPFD del ajuste inicial y en los cambios relevantes cuando sea posible, con la [misma posición y orientación del sensor](procedimiento-de-medicion.md). Conserva las condiciones de montaje documentadas, incluidos los emisores a 26 cm sobre el agua, para interpretar la comparación.

<a id="nuevas-incorporaciones-tras-la-transición"></a>
## Aclimatación de nuevas incorporaciones

Arrecife 75 es el programa de mantenimiento elegido. La adaptación se decide para cada pieza según especie, condiciones de cultivo, duración del transporte, estado y posición de destino. Solicita al proveedor el PPFD aproximado en su emplazamiento, el fotoperiodo y el tiempo que lleva allí. Compara esos datos con el mapa de Veril y la fracción de aclimatación activa en la fecha de recepción.

La ubicación inicial, el sombreo local y la observación permiten adaptar una incorporación manteniendo una exposición adecuada para las colonias existentes. Una nueva aclimatación global se valora ante una diferencia importante de exposición difícil de resolver por colocación o para varias incorporaciones simultáneas. Afecta a toda la pantalla. Su porcentaje y duración se eligen según el caso.

| Incorporación | Criterio de adaptación en Veril |
| --- | --- |
| Zoas de enero | Comparar su procedencia con La Baja en la fecha de llegada. Considerar que la subida automática del conjunto seguirá aumentando la exposición. |
| Xenia | Relacionar luz de origen y posición en El Islote. Seguir apertura y expansión. |
| Caulastraea y Duncan | Exposición inicial moderada respecto al cultivo y seguimiento del tejido y extensión. Dar tiempo a recuperarse del transporte antes de repetir cambios de posición. |
| Blastomussa y Bugatti | Priorizar un punto resguardado y comprobar el sombreo sobre el tejido. La lectura del centro de la zona puede diferir de la de la pieza. |
| Leptastrea | Valorar la exposición y orientación concretas del canto de El Puente. |
| Martillo y torch | Interpretar conjuntamente luz, corriente, apertura y estado del tejido. |
| Gorgonia fotosintética y Stylophora opcional | Concretar la adaptación con la especie, la pieza y las condiciones de cultivo y emplazamiento. |

La recepción con iluminación reducida y una posición inicial adecuada permite limitar la exposición tras el transporte. [Guía de aclimatación de Tidal Gardens](https://tidalgardens.com/articles/tutorials/proper-coral-acclimation-guide.html).

[Recepción y aclimatación de corales](../../biologia/aclimatacion.md#corales-y-coraliformes) · [Calendario de incorporaciones](../../biologia/incorporaciones/README.md).

## Moonlight y efecto lunar

**Decisión del 31/12/2026. Moonlight permanece al 0 % durante la transición actual a Arrecife 75.** La revisión de una posible iluminación lunar se hará después de estabilizar el régimen diurno. El final de la aclimatación deja este canal al 0 %.

El cero procede del ajuste comunicado en diciembre y facilita valorar la respuesta al programa diurno. La función lunar queda como opción futura para observación nocturna y estudio de señales ambientales.

En myAI, el efecto Lunar modula los puntos nocturnos configurados según la fase lunar. Para usarlo hay que definir el comienzo, el final y la intensidad correspondiente a luna llena. El porcentaje del canal es una consigna cuya equivalencia con luz lunar natural requiere comprobar intensidad y condiciones. [Instrucciones de AquaIllumination](https://support.aquaillumination.com/hc/en-us/articles/360052448194-AI-Light-Using-Lunar).

La luz lunar interviene en la sincronización reproductiva de determinados corales. Su aplicación a Veril depende de las especies y otras condiciones, incluido el horario de oscuridad. Una iluminación nocturna artificial puede alterar esas señales. Si se decide ensayar el efecto más adelante, se establecerán intensidad muy tenue, horario y objetivo de observación propios. [Estudio sobre señales lunares](https://pmc.ncbi.nlm.nih.gov/articles/PMC8403928/) · [Iluminación artificial nocturna y desove](https://pmc.ncbi.nlm.nih.gov/articles/PMC10185496/).

## Historial de aplicación

Los perfiles probados permanecen en el [mapa](mapa-de-luz.md#perfiles-probados-en-myai). Operaciones conserva la creación de Azul 45 del 17/12, el cambio a Azul 55 del 22/12 y el horario de 09:00–17:00 confirmado el 27/12. El programa actual se consulta junto con las fechas y ajustes de la aclimatación.
