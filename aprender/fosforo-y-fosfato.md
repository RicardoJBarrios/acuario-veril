# ¿Qué significa un 27 en la pantalla del Hanna?

[Aprender con Veril · Nivel 2](README.md#medir-e-interpretar) · [Manual del HI736](../quimica/fosfato/hanna-hi736.md) · [Interpretar el fosfato](../quimica/fosfato/fosfato.md)

En la [ronda del 16 de diciembre a las 21:45](../operaciones/2026/12.md#dia-16) se registró **27** con el **HI736**. El primer paso es escribir la unidad y qué sustancia expresa. Si solo guardas los dígitos, después será difícil distinguir el resultado original de una conversión.

| Instrumento | Magnitud en pantalla | Para expresar fosfato en ppm |
| --- | --- | --- |
| [HI736](../quimica/fosfato/hanna-hi736.md#cómo-convertir-a-fosfato) | Fósforo (P) en ppb | Convertir la masa de P en su equivalente de PO₄ y pasar de ppb a ppm |
| [HI774](../conocimiento/05_productos/21_hanna-hi774/hanna-hi774.md) | Fosfato (PO₄) en ppm | Conservar el valor mostrado |

## Dos operaciones con motivos distintos

El factor **3,066** expresa la relación entre la masa del fosfato y la del fósforo que contiene. La división entre **1.000** cambia la escala de partes por mil millones a partes por millón.

**Calcula antes de abrir la respuesta.** ¿Qué expresa 27 ÷ 1.000? ¿Por qué aún queda otra operación?

<details>
<summary>Reconstruir el resultado</summary>

1. La lectura original es **27 ppb de P**.
2. Cambiar solo la escala da **0,027 ppm de P**. Seguimos expresando fósforo.
3. Al multiplicar por 3,066 obtenemos **0,082782 ppm de PO₄**, aproximadamente **0,083 ppm de PO₄**.

En la anotación conserva la lectura original y el equivalente redondeado. Los decimales intermedios permiten revisar el cálculo. La pantalla sigue teniendo una resolución de 1 ppb de P.

</details>

## ¿Una unidad más significa que el acuario ha cambiado?

Imagina una segunda lectura de 28 ppb de P. Calcula la diferencia y compárala con las [especificaciones del HI736](../quimica/fosfato/hanna-hi736.md#especificaciones).

<details>
<summary>Distinguir resolución y exactitud</summary>

Un paso equivale a unos **0,0031 ppm de PO₄**. La exactitud declarada a 25 °C es de ±5 ppb de P más el 5 % de la lectura. Con 27 ppb, esos términos suman 6,35 ppb. Es una especificación del fabricante y no describe por sí sola la dispersión de mediciones repetidas.

Para estudiar una tendencia, compara el procedimiento, la preparación de la cubeta, el momento del muestreo y la repetibilidad. Estas dos lecturas aisladas dejan abierta la causa de la diferencia.

</details>

**Prueba de transferencia.** Si un HI774 muestra 0,08 ppm de PO₄, el resultado que se conserva es 0,08 ppm de PO₄. Volver a multiplicar por 3,066 contaría dos veces el cambio de magnitud.

[Volver a las cartas de color](leer-colores.md) · [Comparar muestras después de un cambio de agua](../cambios-de-agua.md#comparar-las-muestras)
