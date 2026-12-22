# ¿Cuánta luz se acumula entre las once y las cinco?

[Aprender con Veril · Nivel 2](README.md#luz-circulación-y-crecimiento-de-los-corales) · [Leer el mapa](zoas-y-luz.md) · [Programa Azul 45](../sistema/01_dimensiones/04_iluminacion.md#progresión-de-luz)

Una lectura al mediodía describe un instante. La **integral diaria de luz (DLI)** suma los fotones que llegan a una superficie a lo largo del día. Para estimar el aporte de la pantalla en la roca baja necesitamos el pico y el tiempo que pasa la luz a cada intensidad.

Este ejercicio usa la columna **×1,25** del [plan](../planes-y-procedimientos/maduracion/05_plan-iluminacion.md#progresión-de-azul-45-a-arrecife-75). Con el pico modelado de 43 en la escala del DP-414, la misma jornada da 0,85 mol·m⁻²·día⁻¹. Aplicar el factor provisional permite explorar otra escala sin cambiar el horario.

## Reconstruir el horario

El programa Azul 45 creado el 17 de diciembre abarca seis horas, con dos rampas de media hora. Si la intensidad cambia linealmente en cada rampa, su media durante ese tramo es la mitad del pico.

| Tramo en horario de Canarias | Duración | Fracción media del pico | Tiempo equivalente al pico |
| --- | ---: | ---: | ---: |
| Subida de 11:00 a 11:30 | 30 min | ½ | 15 min |
| Meseta de 11:30 a 16:30 | 5 h | 1 | 5 h |
| Bajada de 16:30 a 17:00 | 30 min | ½ | 15 min |
| Total | 6 h | | **5,5 h** |

El cálculo usa Moonlight al 0 % tras el ajuste comunicado. Deja fuera la luz ambiente y cualquier desviación de las rampas respecto a una línea recta.

## De los canales a los fotones

El [modelo de la roca baja](../planes-y-procedimientos/maduracion/mapa-de-luz.md#modelo-de-ppfd-por-zona) aproxima Azul 45 al 60 % del perfil Azul 75. El extremo inferior medido ya corresponde a un tercio del pico de Azul 75. Por eso el 60 % queda al 40 % del camino entre los dos extremos.

1. Posición entre perfiles → (0,60 − ⅓) ÷ (1 − ⅓) = 0,40.
2. Lectura prevista entre 25 y 70 → 25 + 0,40 × (70 − 25) = 43.
3. Estimación de referencia → 43 × 1,25 = 53,75 µmol·m⁻²·s⁻¹. El plan la comunica como ≈55.

El modelo supone las mismas proporciones entre canales. Por ejemplo, el blanco teórico sería 14,4 % y la [tabla del programa](../planes-y-procedimientos/maduracion/05_plan-iluminacion.md#progresión-de-azul-45-a-arrecife-75) recoge 15 %. El resultado aproxima la exposición de la zona. La medición a la altura de los pólipos permitiría contrastarlo.

## Separar duración e intensidad

Cada hora contiene 3.600 segundos y un mol contiene un millón de micromoles. De ahí sale el factor 0,0036 para calcular **DLI = PPFD de pico × horas equivalentes × 0,0036**.

| Escenario | Pico estimado en µmol·m⁻²·s⁻¹ | Horas equivalentes | DLI estimado en mol·m⁻²·día⁻¹ |
| --- | ---: | ---: | ---: |
| Perfil Azul 25 de cinco horas | 31,25 | 4,5 | 0,51 |
| Solo alargar el horario, caso hipotético | 31,25 | 5,5 | 0,62 |
| Azul 45 según el modelo | 53,75 | 5,5 | 1,06 |

Al mismo pico, la duración añade un 22 % aproximadamente. Al combinar duración e intensidad, el modelo estima unas **2,10 veces** la dosis inicial. Para calcular la razón se usan los valores anteriores al redondeo.

## Práctica

En las [tres primeras etapas](../planes-y-procedimientos/maduracion/05_plan-iluminacion.md#progresión-de-azul-45-a-arrecife-75),
¿qué aporta más luz a la roca baja, pasar de Azul 45 a Azul 55 durante seis
horas o ampliar la jornada de Azul 55 a ocho horas?

<details>
<summary>Separar el efecto del perfil y el del horario</summary>

- **Etapas 1 y 2.** Con 5,5 horas equivalentes, el pico estimado sube de
  53,75 a 65. La dosis pasa de 1,06 a 1,29 mol·m⁻²·día⁻¹ (+20,9 %).
- **Etapas 2 y 3.** El pico se mantiene en 65. De las ocho horas, la meseta
  ocupa 5 h 20 min. Las dos rampas lineales juntas equivalen a 1 h 20 min
  al máximo. En total son 400 minutos, es decir, 400 ÷ 60 horas.
  La dosis pasa de 1,29 a 1,56 mol·m⁻²·día⁻¹ (+21,2 %).

La ampliación del horario aporta algo más de luz en el modelo. Los porcentajes
se calculan antes de redondear las dosis. La pequeña diferencia entre ellos
no permite predecir qué cambio tendrá más efecto en los pólipos.

</details>

### Un mismo horario con otro perfil

El [plan de iluminación](../planes-y-procedimientos/maduracion/05_plan-iluminacion.md#fotoperiodo-y-dosis-diaria) muestra un DLI de 1,73 para seis horas y dos rampas de media hora. ¿Por qué difiere de 1,06 si el reloj marca lo mismo?

<details>
<summary>Buscar el dato que cambia</summary>

La tabla compara horarios hipotéticos al pico de referencia de Arrecife 75. En la progresión se propone ese perfil solo con ocho y diez horas. El cálculo usa 87,5 × 5,5 × 0,0036 = 1,7325. En Azul 45 el pico modelado es 53,75. La diferencia está en la intensidad de la meseta. Ninguno de los dos resultados certifica la dosis recibida por un pólipo concreto.

</details>

[¿Qué hacen los simbiontes con esa luz?](fotosintesis.md)
