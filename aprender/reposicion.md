# Si falta un litro, ¿qué ha salido con él?

[Aprender con Veril · Nivel 1](README.md#filtración-y-mantenimiento) · [Reposición automática en Veril](../sistema/01_dimensiones/03_hidraulica.md#reposición-automática-y-consecuencias-hidráulicas)

Una marca en el cristal indica hasta dónde llegaba el agua. Si el nivel baja, la marca por sí sola no explica si se evaporó agua, se retiró mezcla salada o cambió el reparto entre cámaras.

## Haz el balance con diez fichas

Imagina un recipiente con 10 L de agua homogénea. Usa diez fichas para representar toda la sal disuelta. Este modelo sirve para contar la sal que permanece. No pretende convertir litros en una lectura del refractómetro.

| Qué ocurre | Agua que queda | Sal que queda |
| --- | ---: | ---: |
| Se evapora 1 L | 9 L | 10 fichas |
| Se retira 1 L de mezcla homogénea del recipiente inicial | 9 L | 9 fichas |

**Predice el resultado.** Si en los dos casos añades un litro de agua sin sal, ¿en cuál recuperas también la concentración inicial?

<details>
<summary>Contar las fichas después de reponer</summary>

Después de la evaporación vuelven a quedar 10 fichas en 10 L. Tras retirar mezcla y añadir agua sin sal quedan 9 fichas en 10 L. En este modelo, esa segunda concentración es el 90 % de la inicial.

La [configuración química](../sistema/01_dimensiones/05_quimica.md#aplicación-adoptada) indica que se repone la evaporación con agua desionizada UNEX-NEUTREX sin sal mientras se termina el sistema RO/DI. El [procedimiento de cambio de agua](../cambios-de-agua.md#retirada-y-reposición) distingue la retirada deliberada de agua salada y su reposición con mezcla preparada.

</details>

## El sensor observa un nivel

El sistema de reposición automática se conoce como ATO, de *automatic top-off*. En el diseño de Veril la referencia de nivel corresponde a la cámara de retorno. Si se detiene la circulación, parte del agua puede redistribuirse entre el display y la zona técnica aunque la cantidad total siga igual. Por eso interesa comparar niveles con el mismo régimen de funcionamiento.

La [ficha del DDATO2](../conocimiento/04_hardware/dd-h2ocean-compact-ato-gen-2/dd-h2ocean-compact-ato-gen-2.md#aplicación-en-veril) documenta la instalación del 31 de octubre de 2026. La [infraestructura](../sistema/01_dimensiones/01_infraestructura.md#estado-de-la-decisión) distingue la capacidad de 15 L del barril de los aproximadamente 10 L comunicados en ese momento.

**¿Cuántos días durará el depósito?**

<details>
<summary>Identificar los datos que faltan para calcular la autonomía</summary>

Hay que conocer el volumen utilizable por la bomba y cuánto se repone al día en condiciones comparables. Por ejemplo, con 8 L utilizables y 0,8 L diarios constantes, la estimación sería 8 ÷ 0,8 = 10 días. Son datos ficticios. El llenado inicial y la capacidad del barril, por sí solos, no establecen la autonomía real de Veril.

</details>

## ¿Se pueden restar dos llenados?

El [5 de noviembre](../operaciones/2026/11.md#dia-05) se rellenó el depósito del ATO hasta 15 L. El [21 de noviembre](../operaciones/2026/11.md#dia-21) se volvió a rellenar. El [4 de diciembre](../operaciones/2026/12.md#dia-04) se rellenó hasta 13,5 L. ¿Qué representan los 1,5 L de diferencia entre las dos cifras?

<details>
<summary>Reconstruir lo que salió del depósito</summary>

Son dos niveles finales de llenado. Para estimar cuánto salió entre dos visitas, parte del volumen inicial, suma las recargas intermedias y resta el volumen restante **antes** del siguiente llenado. Si hubo otras retiradas, sepáralas para estimar la parte transferida por el ATO.

**Ejemplo simulado.** Al inicio hay 10 L. Durante cuatro días se añaden 3 L y al terminar quedan 9 L. Salieron 10 + 3 − 9 = **4 L**, una media de **1 L/día**. Ignorar la recarga daría 0,25 L/día. Para atribuir toda la salida a reposición automática habría que descartar otras salidas del depósito.

Si se revisa el sensor, compara también el [nivel de la cámara de retorno](niveles.md) con la bomba en el mismo régimen. El volumen que falta en el barril y la respuesta del sensor son comprobaciones distintas.

</details>

[De dónde viene el agua RO/DI](osmosis.md) · [Comparar niveles entre cámaras](../conocimiento/04_hardware/urna/tecnica.md#niveles-de-agua)

[Comparar los niveles de las cuatro zonas](niveles.md)
