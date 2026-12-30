# Resinex MX-2 de Jacobi

Investigación iniciada el **21/09/2026** para seleccionar la resina DI de Veril. La [ficha de XEPTA RODI Resin](resina-xepta-rodi.md) describe el producto instalado. Resinex MX-2 se estudió como referencia técnica por la coincidencia de las capacidades de intercambio y el uso de ambas resinas después de ósmosis inversa.

## Pregunta y alcance

La comparación explica qué especificaciones coinciden y qué se puede trasladar al diseño del DI de Veril.

## Magnitudes y mecanismos

### Composición y propiedades de Resinex MX-2

Jacobi fabrica MX-2 como lecho mixto regenerable, listo para usar y destinado a producir agua desmineralizada. Combina **Resinex K-8 H** y **Resinex A-4 OH** en una relación volumétrica **1:1,5**, equivalente a **40 % de resina catiónica y 60 % de aniónica**. El componente catiónico tiene grupos de ácido sulfónico, y el aniónico es de base fuerte, con amonio cuaternario de tipo I. Jacobi atribuye a este último la capacidad de retirar sílice. Sus aplicaciones incluyen cartuchos de lecho mixto, desmineralización de laboratorio y pulido tras una desmineralización previa.

| Propiedad de MX-2 | Ficha Jacobi C0923 |
| --- | --- |
| Matriz y aspecto | Poliestireno reticulado con divinilbenceno, perlas esféricas de gel de color ámbar |
| Forma iónica de suministro | H⁺/OH⁻ |
| Capacidad total catiónica | 0,68 eq/L de resina |
| Capacidad total aniónica | 0,48 eq/L de resina |
| Tamaño de perla | 0,42–1,25 mm |
| Perlas enteras | ≥95 % |
| Coeficiente de uniformidad | ≤1,60 |
| Densidad aparente | 740 kg/m³, equivalentes a 740 g/L |
| Retención de agua | 45–55 % |
| Cambio de volumen al pasar de regenerada a agotada | ≤15 % |
| Intervalo de estabilidad de pH | 0–14 |
| Condiciones estándar de servicio | 8–40 BV/h y profundidad de lecho >600 mm |

La edición A0814 de Jacobi publica **0,85 eq/L para catión y 0,65 eq/L para anión** bajo el rótulo de capacidad operativa. La investigación de Veril usa los valores de capacidad total de la edición C0923. Los datos se conservan con sus rótulos y revisiones porque las fichas no explican la diferencia de ensayo o de especificación. La edición A0814 también indica una conductividad residual inferior a **0,1 µS/cm** como dato de catálogo de MX-2.

### Evidencia de la comparación con Xepta

| Aspecto | Evidencia para XEPTA RODI Resin |
| --- | --- |
| Tipo y aplicación | Lecho mixto listo para usar en el tratamiento del permeado de ósmosis. Coincide con una de las aplicaciones de MX-2. |
| Capacidades publicadas | 0,68 eq/L para catión y 0,48 eq/L para anión, iguales a las cifras de la ficha Jacobi C0923. |
| Composición y comportamiento físico | Xepta no publica los componentes, la proporción, la forma iónica, la granulometría, la densidad ni el caudal de servicio. |
| Identificación del bote | El EAN 0748322576604 identifica la presentación Xepta de 1.000 mL. El bote carece de número de lote y la documentación consultada no lo vincula con Jacobi. |

La investigación de septiembre consideró muy probable que se tratara de MX-2 reenvasada o de una mezcla funcionalmente equivalente. Las coincidencias justifican usar MX-2 como **referencia de diseño**. Para acreditar el reenvasado haría falta una ficha técnica o de seguridad de Xepta, una declaración del fabricante o documentación de trazabilidad que identifique a Jacobi o a sus resinas K-8 H y A-4 OH. Medir una densidad aparente cercana a **740 g/L** en la resina húmeda sería un indicio físico adicional.

## Ejemplo aplicado a Veril

### Cálculo del diseño de septiembre

**T33** suele designar un formato exterior de unas **10 × 2 pulgadas**. La investigación encontró un cartucho rellenable anunciado con **0,2 L** y una revisión comercial de septiembre recogió variantes de **0,3 L**. La capacidad real de la carcasa instalada quedó sin medir y el diseño de entonces usó **0,3 L por carcasa** como supuesto. El anuncio de Frefgikty corresponde a la investigación previa, sin identificación confirmada del ejemplar instalado.

El RO6-CB se anunciaba como **50 GPD** y alrededor de **180 L/día**. El cálculo de septiembre usó la cifra anunciada en litros, equivalente a **7,5 L/h**, y dividió el caudal entre el volumen útil supuesto por carcasa. Resultado: **7,5 L/h ÷ 0,3 L = 25 BV/h**. BV/h significa volúmenes de lecho por hora. En serie, las dos carcasas reciben el mismo caudal, por lo que corresponde calcular la cifra por carcasa. La suma de los **0,6 L** describe el volumen de resina del conjunto y no el caudal específico de cada lecho.

Los **25 BV/h** coinciden con el intervalo de servicio de **8–40 BV/h** publicado por Jacobi, que en esa ficha figura junto a una profundidad de lecho superior a **600 mm**. La comparación era orientativa. Faltaban el caudal real del RO, el volumen cargado y la comprobación hidráulica del cartucho para trasladar el cálculo a la instalación.

## Qué comprobar y límites

### Aplicación y comprobaciones en Veril

El plan de septiembre preveía dos carcasas DI en serie y tres lecturas de TDS para seguir el agotamiento de la primera carga. Se prefería medir la salida con un instrumento frente a basarse en un indicador de color. La [instalación del 29/12/2026](../sistema-ro-di/sistema-ro-di.md) quedó con **un cartucho DI de tipo T33** y un **ARKA en la salida**. Una segunda carcasa queda como ampliación futura condicionada. La primera lectura fue **0 TDS** y la cantidad de la carga inicial quedó por medir en la próxima recarga. El TDS de salida sirve para seguir el conjunto de sustancias iónicas que afectan a la conductividad. La comprobación de sílice requiere una medición específica.

Para interpretar el rendimiento quedan como datos relevantes el volumen cargado, el caudal real y el volumen de agua producido entre cambios. El procedimiento local recoge la orientación, la retención de las perlas, el asentamiento del lecho y la estanqueidad. La ficha de seguridad de la familia Resinex MX indica recoger la resina usada en un recipiente cerrado y gestionarla conforme a las disposiciones locales, evitando su vertido a desagües o cursos de agua.

## Fuentes

- [Ficha técnica de Resinex MX-2 de Jacobi, revisión C0923](https://depuracionagua.com/web/content/14675?download=true).
- [Ficha técnica de Jacobi, revisión A0814](https://urbansaqua.com/wp-content/uploads/2017/08/JACOBI-TDS-RESINEX-MX2-A4-ENG-A0814.pdf).
- [Jacobi Resins, tratamiento de agua industrial](https://resins.jacobi.net/industrial-water-treatment/), para el uso combinado de K-8 H y A-4 OH.
- [Ficha de datos de seguridad de la familia Resinex MX](https://media.miele.com/downloads/98/bf/00_C7F13838FC0D1FE181CC0BB71B9998BF.pdf), para manipulación, contención y gestión de residuos.
- [Ficha comercial de Xepta](https://shop.xepta-reef.com/es/resinas/86-xepta-po4-out-resin.html) y [descripción de Todozoas](https://todozoas.es/products/xepta-rodi-resin), para las características publicadas de XEPTA RODI Resin.
- [Formato exterior de cartucho T33](https://twdcindustrial.com/product_d.php?id=428&lang=en&tb=1) y [ejemplo comercial de cartucho rellenable de 0,2 L](https://de.made-in-china.com/co_hellopurewater/product_Empty-10-Refillable-Inline-Filter-Cartridge-DIY-Filter-Housing-for-Di-Resin-Reverse-Osmosis-Systems-Units_ysuihehnhg.html). La revisión de Veril del 21/09/2026 registró ejemplos de 0,3 L sin conservar sus enlaces.
