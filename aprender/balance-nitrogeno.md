# ¿Dónde acaba el nitrógeno cuando baja el amonio?

[Aprender con Veril · Nivel 2](README.md#relacionar-biología-y-química) · [Segunda carga de Veril](ciclado.md) · [Balance teórico de la nitrificación](../quimica/nutrientes-y-ciclo-del-nitrogeno.md#el-coste-de-la-nitrificación-en-oxígeno-y-alcalinidad)

El 18 de noviembre de 2026, la [ronda de cierre](../planes-y-procedimientos/ciclado/README.md#seguimiento-y-resumen-de-mediciones) recogió ceros de amonio y nitrito junto a **25 mg/L de nitrato**. ¿Cómo puede quedar nitrógeno en el agua después de superar la prueba?

## Seguir el elemento a través de sus formas

En la nitrificación cambia la molécula que contiene el nitrógeno. El átomo de N que estaba en el amonio puede terminar en el nitrato. Cada test ve una parte de ese recorrido. Si el nitrógeno se incorpora a un organismo, también puede dejar de aparecer en esos tests y seguir dentro de la urna.

```mermaid
flowchart TD
    A["Nitrógeno del alimento"] --> B["Biomasa y restos orgánicos"]
    B -->|Descomposición y excreción| C["Amoníaco y amonio"]
    C -->|Oxidación| D["Nitrito"]
    D -->|Oxidación| E["Nitrato"]
    E -->|Asimilación| B
    B -->|Retirada de material| F["Fuera del acuario"]
    E -->|Agua retirada| F
```

El esquema recoge algunas rutas posibles. Una flecha representa un proceso. Su grosor no indica cuánto pasó por esa ruta en Veril.

## Por qué un miligramo puede convertirse en 4,43

Un mol de nitrato contiene un mol de nitrógeno y tres de oxígeno. Usando masas molares redondeadas, 14 g de N forman parte de 14 + 3 × 16 = 62 g de NO₃⁻. Por eso **62 ÷ 14 ≈ 4,43**. El oxígeno incorporado explica la masa adicional.

Antes de usar ese factor, busca si la cifra de partida está expresada como masa de N o del compuesto completo. Una lectura de [amoníaco total](../quimica/amonio/amonio.md#terminología-y-escalas) requiere comprobar la escala del método. Además, una lectura puntual mide lo que queda en la muestra y puede omitir lo que ya se transformó.

## Práctica hipotética

En un modelo se oxidan por completo **0,50 mg/L expresados como N amoniacal**. Todo el nitrato formado permanece disuelto. ¿Qué aumento esperas? ¿Qué costes teóricos tendría en oxígeno y alcalinidad? Usa los factores del [balance teórico](../quimica/nutrientes-y-ciclo-del-nitrogeno.md#el-coste-de-la-nitrificación-en-oxígeno-y-alcalinidad).

<details>
<summary>Resolver y comparar con una medición puntual</summary>

| Magnitud | Cálculo | Interpretación |
| --- | --- | --- |
| NO₃⁻ formado | 0,50 × 4,43 ≈ 2,22 mg/L | Se suma al nitrato que ya había. |
| O₂ consumido | 0,50 × 4,57 ≈ 2,29 mg/L | Es el consumo acumulado durante el proceso. El intercambio con el aire puede reponer oxígeno mientras tanto. |
| Alcalinidad consumida | 0,50 × 0,40 ≈ 0,20 dKH | Otros procesos y el agua de reposición de un cambio pueden alterar la diferencia observada. |

Si al terminar mides la misma concentración de oxígeno que al principio, el consumo y la reposición podrían haberse compensado. Para reconstruir el balance de Veril haría falta conocer las cantidades transformadas y las demás entradas y salidas. Los 25 mg/L del cierre incluyen cualquier nitrato previo que permaneciera en el agua.

</details>

Continúa con [el cambio del 6 de noviembre](nitrato-y-cambio.md), [el oxígeno disuelto](oxigeno.md) o [las causas de un descenso de KH](consumo-kh.md).
