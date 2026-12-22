# ¿Cuánta luz recibe cada zoa?

[Aprender con Veril · Nivel 2](README.md#luz-circulación-y-crecimiento-de-los-corales) · [Fichas de los cuatro grupos](../sistema/03_biologia/04_unidades-incorporadas/zoas-2026-12-16.md)

El 16 de diciembre de 2026 se incorporaron cuatro pequeñas colonias de *Zoanthus* sobre una misma roca baja. ¿Basta con saber dónde está la roca para asignar la misma luz a todos sus pólipos?

![Cuatro grupos de zoas sobre la roca baja](../multimedia/2026-12-16-zoas-abiertos/vista-de-conjunto.jpg)

## Reconocer la misma colonia en dos imágenes

Busca primero la posición de cada base. En el centro hay dos, una detrás de otra. Usa la [vista frontal](../multimedia/2026-12-16-zoas-vista-frontal.jpg) y la [vista con luz azul](../multimedia/2026-12-16-zoas-luz-azul.jpg). El color aparente puede variar con la iluminación.

| Posición | Ficha y recuento documentado |
| --- | --- |
| Izquierda | [liv-0010 · 2 pólipos](../sistema/03_biologia/04_unidades-incorporadas/liv-0010-zoa-izquierdo.md) |
| Centro posterior | [liv-0011 · 4 pólipos](../sistema/03_biologia/04_unidades-incorporadas/liv-0011-zoa-centro-posterior.md) |
| Centro delantero | [liv-0012 · 4 pólipos](../sistema/03_biologia/04_unidades-incorporadas/liv-0012-zoa-centro-delantero.md) |
| Derecha | [liv-0013 · 6 pólipos](../sistema/03_biologia/04_unidades-incorporadas/liv-0013-zoa-derecho.md) |

## Leer el mapa

La densidad de flujo de fotones fotosintéticos (PPFD) expresa cuántos fotones del intervalo considerado llegan por unidad de superficie y tiempo. Localiza la roca baja izquierda frontal en las vistas [frontal](../multimedia/frontal-par.png) y [superior](../multimedia/superior-par.png). El [mapa de PPFD](../planes-y-procedimientos/maduracion/05_plan-iluminacion.md#mapa-de-ppfd) conserva cuatro pruebas en ese punto. Compara los perfiles dentro de una misma columna. Todas las cifras de luz de la tabla están en µmol de fotones·m⁻²·s⁻¹.

| Perfil probado | Lectura directa del DanoPlus | Estimación al multiplicar por 1,25 |
| --- | ---: | ---: |
| Bajo | 25 | 31,25 |
| Alto | 70 | 87,5 |
| A | 65 | 81,25 |
| B | 70 | 87,5 |

El perfil B se probó para elaborar el mapa y después se propuso como destino de la serie ZOAS. Su referencia **≈90** procede de redondear 87,5 al múltiplo de cinco superior en el empate. Comparar el 70 directo del perfil alto con el 90 del mapa daría la impresión de que B iluminó más ese punto. Los dos perfiles dieron la misma lectura directa.

El factor 1,25 procede de comparaciones de otras unidades con equipos de referencia. Para conocer el sesgo del instrumento de Veril habría que contrastarlo bajo el mismo espectro. Durante las tomas el propietario observó [oscilaciones de aproximadamente ±10](../planes-y-procedimientos/maduracion/05_plan-iluminacion.md#cómo-se-eligió-la-lectura-de-cada-punto). Ese dato describe lo que variaba la pantalla durante la observación.

## Reconstruye otro punto del mapa

En la cima de la roca, el perfil B dio 130 y después 105 al repetir. ¿Cómo se obtuvo la referencia de 145? ¿Qué perderías al conservar solo ese número?

<details>
<summary>Rehacer el cálculo de la cima</summary>

La media de las dos lecturas es (130 + 105) ÷ 2 = 117,5. Al multiplicar por 1,25 se obtienen 146,875. El múltiplo de cinco más próximo es **145**. La diferencia de 25 entre pasadas queda oculta en el resumen.

Para investigar la diferencia, revisa [cómo comparar futuras series](../planes-y-procedimientos/maduracion/05_plan-iluminacion.md#cómo-comparar-futuras-series). Importan la posición y orientación del sensor, el nivel del agua, las bombas y el momento de la meseta. Con dos pasadas todavía queda abierta la causa de la variación.

</details>

## Vuelve a los zoas

**Prueba.** ¿Podrías apuntar que el grupo derecho recibió 90 el día de su incorporación? ¿Y que creció porque se ve más brillante en azul?

<details>
<summary>Ver la respuesta razonada</summary>

El 90 corresponde a una estimación de zona bajo un perfil propuesto. Para atribuir una exposición a ese grupo habría que conocer el perfil utilizado y la luz en su posición. La orientación y las sombras pueden variar incluso dentro de la roca. La creación del [preset ZOAS 1](../sistema/01_dimensiones/04_iluminacion.md#serie-zoas) el 17 de diciembre tampoco determina la luz del día anterior.

Para estudiar crecimiento, compara la misma base en fechas distintas con encuadre e iluminación equivalentes. Distingue los pólipos que se ven abiertos del recuento total. El brillo por sí solo no demuestra crecimiento.

</details>

[Volver al seguimiento de la maduración](../planes-y-procedimientos/maduracion/README.md) · [Ver la serie de perfiles](../planes-y-procedimientos/maduracion/05_plan-iluminacion.md#serie-zoas-hasta-el-perfil-b)

[Comparar la apertura de los pólipos](diagnostico.md)

[Comparar la terraza con la roca baja](ubicacion-corales.md)

[Del mapa a la dosis diaria](dosis-de-luz.md) · [Distinguir apertura y crecimiento](crecimiento-zoas.md)

[Comparar la diferencia entre perfiles en dos sesiones](repeticiones.md)
