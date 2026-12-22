# Estación de mezcla de agua salada de Veril

[Practicar con Veril · ¿Alcanza un barril para tres cambios?](../../aprender/mezcla.md)

## Qué es una estación de mezcla

Una estación de mezcla es un equipo que reúne lo necesario para **preparar, comprobar y guardar el agua salada** que usarás en los cambios del acuario. Preparas el agua en un recipiente aparte, a partir de agua de ósmosis inversa y desionización (RO/DI) y sal marina para acuarios. Así puedes medir la salinidad, ajustar la mezcla y tener una reserva lista para varios cambios.

El **barril** contiene el agua y la tapa limita la evaporación durante el almacenamiento. La **bomba** mantiene el agua en movimiento para disolver la sal y volver a homogeneizarla antes de tomar una muestra. El **calentador** permite acercar la temperatura del agua preparada a la del acuario cuando vas a usarla. Al hacer el cambio, mides y trasvasas solo el volumen que necesitas.

## Diseño previsto para Veril

La estación se plantea para preparar, guardar y trasvasar el agua de los cambios semanales de **7,5 L**, el **10 %** de los **75 L nominales** de Veril. El barril tendrá **30 L nominales** y un objetivo inicial de **27 L útiles**, sujeto a comprobar las marcas y los niveles con los equipos instalados.

## Barril y equipos

| Elemento | Configuración prevista |
| --- | --- |
| **Barril** | **GRAF de 30 L nominales**, de uso alimentario y con tapas selladas. A 27 L quedan **3 L de margen nominal** para aire y desplazamiento del equipo. |
| **Bomba** | **Sicce Micra** para la circulación del agua salada. Comprueba que mueve el agua del fondo y que conserva el nivel mínimo necesario. Si la usas también para trasvasar, comprueba el caudal con la manguera a la altura real de descarga. |
| **Calentador** | **ICA Temperamatic Pro de 100 W (TMP100)** como equipo previsto. La caja indica que es totalmente sumergible y marca un nivel mínimo. Sujétalo con sus ventosas, separado de la pared del barril y en una zona con circulación. La orientación horizontal queda condicionada a que ICA la admita. |
| **Controles** | Báscula, recipiente graduado, termómetro y medidor de salinidad calibrado. Usa el test de KH para seguir las primeras preparaciones y los lotes nuevos. |

Antes de estrenar el barril, mide y marca **4,5, 12, 19,5 y 27 L** con el equipo colocado. Comprueba que el calentador queda correctamente sumergido con **12 L**, que es el menor volumen previsto para encenderlo. Si la bomba sirve para extraer agua, verifica que puede entregar los últimos **7,5 L** del ciclo sin quedar por debajo de su nivel mínimo. La reserva de **4,5 L** es un volumen nominal dentro del barril.

## Ciclo de tres semanas

| Momento | Volumen antes de extraer | Volumen tras extraer 7,5 L |
| --- | ---: | ---: |
| Primer cambio | 27 L | 19,5 L |
| Segundo cambio | 19,5 L | 12 L |
| Tercer cambio | 12 L | 4,5 L |

1. **Llenado inicial.** Prepara **27 L** de agua salada con RO/DI y registra la sal, el lote y la fecha. Añade la sal al volumen completo de agua en circulación y verifica claridad, salinidad y KH tras homogeneizar.
2. **Reposición.** Después del tercer cambio, prepara **22,5 L de agua salada** y añádelos a los **4,5 L** restantes. Una vez recuperada la marca de 27 L, circula durante **8 horas** y comprueba la mezcla. Así renuevas el **83,3 %** del contenido cada **21 días**. Las 8 horas son el tiempo previsto de circulación. Comprueba la claridad y la disolución antes de usarla.
3. **Almacenamiento.** Mantén el barril tapado, con bomba y calentador apagados. Usa una fórmula compatible con el plazo previsto, como **Tropic Marin Pro-Reef**. Su ficha admite almacenar el agua preparada varias semanas. Los **4,5 L** se mezclan con la reposición, por lo que conviene registrar también cuándo vaciaste por completo el depósito. [Ficha de Pro-Reef](tropic-marin-pro-reef-sal-marina.md)

El objetivo de salinidad de Veril es **35 ppt**. Mide el agua del barril y la del acuario antes del cambio y registra ambas lecturas en ppt. Mide también **calcio y magnesio** al caracterizar una sal o lote nuevo.

### Alcance del volumen útil

Los **27 L** son el llenado útil previsto y los **4,5 L** corresponden
a la reserva del ciclo. Con esa reserva, el volumen disponible desde
el llenado completo es **22,5 L**. La preparación registrada de **10 L**
el 11/12/2026 documenta el uso de la Sicce Micra durante esa tanda.
El volumen entregable se comprueba en el barril con la bomba, la manguera
y la altura de descarga del montaje final. El diario de esa tanda está
en el [registro del 11 de diciembre](../../operaciones/2026/12.md#dia-11).

## Antes de cada cambio

1. Homogeneiza el agua del barril y mide su salinidad. Comprueba la claridad y el KH antes de usar la tanda.
2. Si necesitas calentarla, enciende el calentador con **27, 19,5 o 12 L** y con circulación suficiente, una vez comprobado el nivel. Iguala la temperatura a la del acuario y verifica la lectura con un termómetro. Mide el tiempo real de calentamiento en la primera prueba.
3. Apaga el calentador y déjalo enfriar sumergido antes de bajar el nivel. Con **4,5 L** residuales, mantenlo apagado. Si trasvasas con la bomba, detenla antes de que aspire aire.
4. Mide y trasvasa **7,5 L**. Durante el cambio del acuario, desactiva el ATO y restablécelo una vez estabilizado el nivel. Registra el volumen realmente cambiado y las lecturas relevantes.

## Mantenimiento y puesta en marcha

- Empieza con una prueba supervisada. Comprueba las marcas, la circulación, la inmersión a 12 L y el volumen que puedes extraer con la bomba o la manguera.
- Mantén una **limpieza integral trimestral** como pauta inicial. Revisa el barril, la bomba, la manguera y el calentador. Inspecciona antes si aparecen sedimentos persistentes, película u olor.
- En Home Assistant, la opción inicial comentada es un **recordatorio** con encendido manual supervisado. Si más adelante automatizas el calentamiento, la activación debe depender del nivel de agua y contar con corte por temperatura.
- Con **52 cambios semanales** se prevén **390 L al año** y unas **17–18 reposiciones**, aparte del llenado inicial cuando se pone en marcha.

[Salinidad · guía](salinidad.md) · [Salinidad](README.md) · [Química del agua](../README.md)
