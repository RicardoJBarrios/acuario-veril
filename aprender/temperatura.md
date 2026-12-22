# ¿Qué demuestra una temperatura en pantalla?

[Aprender con Veril · Nivel 1](README.md#primeras-lecturas) · [Instrumentos de temperatura](../quimica/temperatura/README.md) · [Control térmico de Veril](../sistema/04_control-termico.md)

La [configuración de Veril](../sistema/README.md#régimen-térmico-adoptado) sitúa la sonda de agua en la cámara del espumador. El sistema también recibe temperaturas del despacho. Para averiguar qué ocurre en el agua hacen falta tanto el lugar como el momento de la lectura.

## Investiga una discrepancia

Los siguientes datos son **simulados**. No describen el estado actual de Veril.

| Hora | Dato disponible |
| --- | --- |
| 14:00 | La sonda de agua comunica 25,1 °C en la cámara del espumador. |
| 14:15 | El controlador registra una orden de refrigeración. |
| 14:30 | La pantalla sigue mostrando 25,1 °C. La última muestra recibida es la de las 14:00. |
| 14:30 | Una lectura manual en el display se estima en 26 °C. |

**Antes de abrir la solución**, decide si puedes afirmar que la sonda tiene un error de 0,9 °C, que el agua ha permanecido estable o que la refrigeración ha fallado.

<details>
<summary>Separar lo observado de lo que queda por comprobar</summary>

La resta da 0,9 °C entre dos cifras de momentos y lugares distintos. No permite estimar por sí sola el error de la sonda. La pantalla repite una muestra de media hora antes, así que tampoco demuestra estabilidad.

La orden acredita lo que pidió el controlador. Para evaluar el funcionamiento del equipo haría falta una comprobación de su respuesta. Para estudiar el efecto térmico se necesita además una serie posterior de lecturas válidas.

</details>

## Diseña una comparación mejor

Compara una lectura reciente de la sonda con otra manual en condiciones equivalentes de ubicación y tiempo. Registra ambos instrumentos, hora, lugar y resolución de lectura. Repite la comparación para comprobar si la diferencia se mantiene. El [termómetro ICA KA21](../quimica/temperatura/termometro-cristal-ica-ka21.md#lectura-y-límites) aporta un contraste independiente, aunque su tolerancia concreta no está determinada en la ficha.

**¿Y si Home Assistant muestra más decimales?** La [integración de la sonda](../quimica/temperatura/sonoff-snzb-02ld-HA.md) distingue entre presentación y precisión. Mostrar 25,100 en lugar de 25,1 no aporta una muestra nueva.

[Relacionar temperatura y oxígeno](../quimica/condiciones-del-agua.md) · [Volver a los casos](README.md)

[Reconstruir el episodio térmico del 27 de septiembre](automatizacion.md)
