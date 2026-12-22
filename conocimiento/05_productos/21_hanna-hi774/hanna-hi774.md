# Hanna HI774 Marine Phosphate ULR Checker

[Medición y análisis](../README.md#medición-y-análisis) · [¿Qué significa un 27 en la pantalla del Hanna?](../../../aprender/fosforo-y-fosfato.md)

## Identificación y estado

| Campo | Dato |
| --- | --- |
| Fabricante / modelo | Hanna Instruments HI774 Checker HC |
| Magnitud | Fosfato marino, PO₄ |
| Método | Fotometría colorimétrica con reactivo en polvo HI774-0 |
| Estado en Veril | Alternativa al [HI736, referencia prioritaria para PO₄ bajo](../32_hanna-hi736/hanna-hi736.md) |
| Reactivos | El equipo nuevo incluye iniciador para 10 pruebas; recambio HI774-25 para 25 pruebas |

## Rango, resolución y exactitud declarada

Hanna declara intervalo **0,00–0,90 ppm (mg/L) PO₄**, resolución **0,01 ppm** y exactitud a 25 °C de **±0,02 ppm ±5 % de la lectura**. La cifra es la especificación del fabricante bajo sus condiciones, no la incertidumbre garantizada en cada muestra de Veril. El método adapta el método de ácido ascórbico de *Standard Methods*. No confundir este modelo HI774 que informa PO₄ con el [HI736](../32_hanna-hi736/hanna-hi736.md), que mide fósforo en ppb y requiere conversión.

## Procedimiento resumido del fabricante

1. Añadir 10 ml de muestra sin reaccionar a una cubeta limpia, tapar, secar el exterior y hacer cero.
2. Añadir un sobre HI774-0. Cerrar y agitar suavemente unos 2 minutos hasta disolver completamente.
3. Limpiar huellas/gotas y volver a colocar la cubeta en la orientación correcta. Iniciar la lectura y esperar el temporizador de reacción de **3 minutos** que indica el manual; no saltarlo para una serie comparable.
4. Usar el manual vigente para selección de método, temporización y avisos; no sustituir el sobre por otra referencia.

El manual advierte interferencias por iones antimonioso, áurico, bismuto, cloroplatinato, cobre, hierro férrico/ferroso, plomo, mercurioso, plata y agentes fuertemente oxidantes/reductores. **Nitrato superior a 100 ppm puede producir lecturas falsamente altas.**

## Encaje previsto en Veril

La referencia prioritaria para el seguimiento de fosfato bajo en Veril
es el [HI736](../32_hanna-hi736/hanna-hi736.md). El HI774 queda como
alternativa por su lectura directa en ppm de PO₄ y su rango de hasta
0,90 ppm. Es un medidor puntual que requiere preparación de muestra y
reactivos. Véase el [plan de medición](../../../planes-y-procedimientos/operacion-recurrente/02_medicion-y-tests.md).

## Buenas prácticas, límites y debilidades

- Evitar partículas/sedimento en la muestra. Cubeta sin huellas, aceite, gotas exteriores o rayas importantes; limpiar con paño sin pelusa.
- Usar cubetas limpias y emparejadas, respetar marca de 10 ml, tapa y orientación. Una burbuja, una huella o una diferencia de cubeta afecta el paso óptico.
- Disolver por completo el polvo y respetar los dos minutos de mezcla suave. La temporización de reacción influye en el resultado.
- Mantener reactivos secos y dentro de caducidad; un sobre es de un solo uso. El reactivo no hace al instrumento inmune a contaminación o técnica deficiente.
- La resolución de pantalla (0,01) es menor que la incertidumbre declarada (±0,02 ppm más 5 %); lecturas cercanas no deben tratarse como diferencias significativas automáticamente.
- El rango termina en 0,90 ppm. Una lectura sobre rango requiere dilución solo si el manual permite y define el procedimiento; no extrapolar el número.
- El resultado mide respuesta a fosfato según método, no fósforo particulado/total ni la reserva adsorbida del sustrato. No equivale a ICP.
- Interferencias declaradas incluyen varias especies metálicas/oxidantes y NO₃ >100 ppm. Ante combinación plausible o lectura discordante, contrastar por otro método.
- Hanna recomienda patrones certificados HI774-11 para comprobar respuesta del instrumento; no son calibración de una muestra ni reemplazan el control de reactivos.

## Enlaces de trabajo

- Parámetro: [Fosfato](../../../quimica/fosfato/fosfato.md).
- Método visual comparado: [Salifert Phosphate Profi Test](../16_salifert-phosphate/salifert-phosphate.md).
- Aplicación: [plan de medición y selección](../../../planes-y-procedimientos/operacion-recurrente/02_medicion-y-tests.md) y [criterios de calidad de medida](../../../planes-y-procedimientos/operacion-recurrente/02_medicion-y-tests.md#criterios-de-calidad-de-medida).

## Fuentes

- [Hanna HI774: especificaciones y paquete](https://hannainst.com/phosphate-ultra-low-range-colorimeter-checkerr-hc-hi774.html) — rango, resolución, exactitud, método, reactivos y accesorios.
- [Manual web Hanna, sección Marine Phosphate ULR](https://www.documentation.hannainst.com/manuals/download/7173) — procedimiento, temporizador de 3 min e interferencias declaradas.
- [Ficha del parámetro fosfato](../../../quimica/fosfato/fosfato.md).
