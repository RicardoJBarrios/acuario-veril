# ¿Cuánta luz se acumula entre las once y las cinco?

[Aprender con Veril · Nivel 2](README.md#luz-circulación-y-crecimiento-de-los-corales) · [Leer el mapa](zoas-y-luz.md) · [Programa ZOAS 1](../sistema/01_dimensiones/04_iluminacion.md#serie-zoas)

Una lectura al mediodía describe un instante. La **integral diaria de luz (DLI)** suma los fotones que llegan a una superficie a lo largo del día. Para estimar el aporte de la pantalla en la roca baja necesitamos el pico y el tiempo que pasa la luz a cada intensidad.

## Reconstruir el horario

El programa ZOAS 1 creado el 17 de diciembre abarca seis horas, con dos rampas de media hora. Si la intensidad cambia linealmente en cada rampa, su media durante ese tramo es la mitad del pico.

| Tramo en horario de Canarias | Duración | Fracción media del pico | Tiempo equivalente al pico |
| --- | ---: | ---: | ---: |
| Subida de 11:00 a 11:30 | 30 min | ½ | 15 min |
| Meseta de 11:30 a 16:30 | 5 h | 1 | 5 h |
| Bajada de 16:30 a 17:00 | 30 min | ½ | 15 min |
| Total | 6 h | | **5,5 h** |

El cálculo usa Moonlight al 0 % tras el ajuste comunicado. Deja fuera la luz ambiente y cualquier desviación de las rampas respecto a una línea recta.

## De los canales a los fotones

El [modelo de la roca baja](../planes-y-procedimientos/maduracion/05_plan-iluminacion.md#modelo-de-ppfd-por-zona) aproxima ZOAS 1 al 60 % del perfil alto. El extremo inferior medido ya corresponde a un tercio del alto. Por eso el 60 % queda al 40 % del camino entre los dos extremos.

1. Posición entre perfiles → (0,60 − ⅓) ÷ (1 − ⅓) = 0,40.
2. Lectura prevista entre 25 y 70 → 25 + 0,40 × (70 − 25) = 43.
3. Estimación de referencia → 43 × 1,25 = 53,75 µmol·m⁻²·s⁻¹. El plan la comunica como ≈55.

El modelo supone las mismas proporciones entre canales. Por ejemplo, el blanco teórico sería 14,4 % y la [tabla del programa](../planes-y-procedimientos/maduracion/05_plan-iluminacion.md#serie-zoas-hasta-el-perfil-b) recoge 15 %. El resultado aproxima la exposición de la zona. La medición a la altura de los pólipos permitiría contrastarlo.

## Separar duración e intensidad

Cada hora contiene 3.600 segundos y un mol contiene un millón de micromoles. De ahí sale el factor 0,0036 para calcular **DLI = PPFD de pico × horas equivalentes × 0,0036**.

| Escenario | Pico estimado en µmol·m⁻²·s⁻¹ | Horas equivalentes | DLI estimado en mol·m⁻²·día⁻¹ |
| --- | ---: | ---: | ---: |
| Perfil bajo de cinco horas | 31,25 | 4,5 | 0,51 |
| Solo alargar el horario, caso hipotético | 31,25 | 5,5 | 0,62 |
| ZOAS 1 según el modelo | 53,75 | 5,5 | 1,06 |

Al mismo pico, la duración añade un 22 % aproximadamente. Al combinar duración e intensidad, el modelo estima unas **2,10 veces** la dosis inicial. Para calcular la razón se usan los valores anteriores al redondeo.

## Práctica

El [plan de iluminación](../planes-y-procedimientos/maduracion/05_plan-iluminacion.md#fotoperiodo-y-dosis-diaria) muestra un DLI de 1,73 para seis horas y dos rampas de media hora. ¿Por qué difiere de 1,06 si el reloj marca lo mismo?

<details>
<summary>Buscar el dato que cambia</summary>

La tabla del plan compara horarios al pico de referencia de B. El cálculo usa 87,5 × 5,5 × 0,0036 = 1,7325. En ZOAS 1 el pico modelado es 53,75. La diferencia está en la intensidad de la meseta. Ninguno de los dos resultados certifica la dosis recibida por un pólipo concreto.

</details>

[¿Qué hacen los simbiontes con esa luz?](fotosintesis.md)
