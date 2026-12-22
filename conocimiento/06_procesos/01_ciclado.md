# Ciclado biológico de un acuario marino

[Procesos](README.md) · [Leer el cierre de Veril](../../aprender/ciclado.md) · [Qué cambió después](03_maduracion.md)

## Qué es

El ciclado es el proceso mediante el que se establece y se comprueba una capacidad biológica para transformar compuestos nitrogenados reducidos, principalmente el nitrógeno amoniacal, en formas oxidadas como el nitrito y el nitrato.

En un acuario marino, esta capacidad se desarrolla sobre superficies colonizables y depende de la comunidad de microorganismos establecida, de la disponibilidad de oxígeno, de la circulación y de las condiciones químicas del agua.

El ciclado no es una fecha, una apariencia del agua ni la simple adición de un producto. Es una combinación de establecimiento biológico y comprobación funcional.

La variante sin peces utiliza una fuente controlada de nitrógeno amoniacal y se describe en la [ficha de ciclado sin peces](02_ciclado-sin-peces.md).

## Qué debe demostrar

Un ciclado correctamente interpretado debe permitir comprobar, con un método de medición definido:

- Que una carga conocida de nitrógeno amoniacal disminuye dentro de un plazo establecido
- Que el nitrito se procesa o permanece bajo el límite relevante para el objetivo de la prueba
- Que la capacidad observada se mantiene ante una carga de confirmación
- Que las condiciones de pH, alcalinidad, salinidad, temperatura y oxigenación permiten interpretar el resultado

La aparición de nitrato, el agua clara o la ausencia de olor pueden aportar contexto, pero no sustituyen la comprobación de la transformación de la carga.

## Qué se puede fechar en Veril

La [serie de noviembre de 2026](../../planes-y-procedimientos/ciclado/README.md#detalle-de-la-respuesta-a-la-segunda-carga) permite separar tres fechas.

| Fecha | Evidencia | Interpretación |
| --- | --- | --- |
| 7 de noviembre | Segunda carga documentada. | Punto de partida para leer el intervalo. |
| 10 de noviembre | Amonio 0 y nitrito **0,1–0 mg/L**. | El intervalo admite cero y también valores positivos. El 0,05 de la gráfica es una representación del intervalo. |
| 18 de noviembre | Amonio y nitrito 0 en la ronda final. | La fecha documenta las lecturas y la decisión de cierre. |

Si el nitrito hubiese llegado a cero el 11 o el 17, ambas historias podrían encajar en esas filas. Solo la primera situaría ese cambio dentro de los cinco días previstos desde la segunda carga. Para distinguirlas habría hecho falta una observación intermedia. [Resolver el caso completo](../../aprender/ciclado.md#reconstruye-la-segunda-carga).

## Relación con la arquitectura de procesamiento

El ciclado demuestra una capacidad biológica bajo las condiciones de una arquitectura concreta; no demuestra una capacidad abstracta independiente del sistema que la sostiene. Las superficies instaladas, la renovación del agua, la oxigenación y las condiciones químicas deben permanecer definidas y registradas durante la prueba.

El ciclado no es exclusivo del método Berlín ni constituye una variante del mismo. Cuando un sistema adopta Berlín como arquitectura de procesamiento, la prueba debe interpretarse dentro de esa implementación: evalúa la capacidad de las superficies colonizables y de las condiciones que las mantienen activas, sin sustituir la evaluación posterior de la transformación, la exportación y el mantenimiento propios de dicha arquitectura.

En Veril, esta relación se concreta en la [dimensión de procesamiento](../01_dimensiones/07_procesamiento.md) y en su [ficha de aplicación](../../sistema/01_dimensiones/07_procesamiento.md), donde se documenta el método Berlín adoptado. El plan específico y el [runbook de ciclado](../../planes-y-procedimientos/ciclado/02_runbook.md) definen la ejecución y los criterios locales.

## Superficies y comunidad biológica

La capacidad nitrificante se establece sobre las superficies que permanecerán instaladas y expuestas al agua. La roca, el sustrato, los materiales técnicos y otras superficies sumergidas pueden contribuir a esa colonización según su área, estructura, accesibilidad y condiciones de renovación.

La presencia de microorganismos no equivale por sí sola a una capacidad demostrada. La comunidad puede estar presente sin que el sistema haya sido sometido a una carga medible o sin que la prueba permita distinguir su respuesta.

Las fichas de [microorganismos y microfauna](../02_biologia/01_microorganismos/README.md) describen los grupos biológicos implicados. El ciclado considera la comunidad nitrificante por su función conjunta y por la capacidad observable del sistema, no por la etiqueta de un producto o por la identificación de una especie concreta. La aparición de diatomeas, cianobacterias, protozoos o microfauna puede aportar contexto, pero no forma parte de la prueba principal.

## Límites de interpretación

El ciclado no demuestra automáticamente:

- Madurez ecológica del acuario
- Capacidad para cualquier carga futura
- Compatibilidad con una población concreta
- Estabilidad química a largo plazo
- Desarrollo completo de la microfauna y de otros grupos biológicos

Por eso, el cierre del ciclado debe dar paso a una fase de maduración y no a la incorporación inmediata de toda la comunidad prevista.

## Relación con otras fases

El ciclado responde principalmente a la pregunta «¿puede el sistema procesar una carga nitrogenada conocida?». La maduración responde a una pregunta más amplia: «¿cómo evoluciona y se estabiliza la comunidad biológica bajo condiciones reales y cargas crecientes?».

La ejecución concreta pertenece al plan operativo del sistema. La evolución posterior se documenta en la [ficha de maduración](03_maduracion.md) y en el plan específico que corresponda.

## Términos relacionados

- **Nitrificación**: Oxidación biológica del amonio o amoníaco a nitrito y posteriormente a nitrato
- **Carga de prueba**: Cantidad conocida de nitrógeno amoniacal utilizada para evaluar la respuesta del sistema
- **Capacidad nitrificante**: Capacidad demostrada de procesar una carga de nitrógeno amoniacal bajo unas condiciones definidas
- **Maduración**: Desarrollo posterior de la comunidad y de la estabilidad ecológica del acuario
