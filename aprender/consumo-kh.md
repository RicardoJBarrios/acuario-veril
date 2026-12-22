# ¿Una bajada de KH indica crecimiento de los corales?

[Aprender con Veril · Nivel 2](README.md#relacionar-biología-y-química) · [Test de alcalinidad](alcalinidad.md) · [Sistema carbonato](../quimica/sistema-carbonato.md#cambios-característicos-del-sistema)

El [resumen del 16 de diciembre](../estado-del-sistema.md#mediciones-fechadas) reúne **7,3 dKH**, **≈419 mg/L de calcio** y **pH 8,0**. Para hablar de consumo hace falta otra medida comparable y saber qué entró o salió del acuario entre ambas.

## La primera pregunta es si las medidas se pueden comparar

Busca el 21 y el 25 de octubre en la [tabla del ciclado](../planes-y-procedimientos/ciclado/README.md#seguimiento-y-resumen-de-mediciones). Ambos días figura 6,1 dKH. El 25 se comunicó que las mediciones anteriores con Salifert se habían hecho incorrectamente. Restar 6,1 − 6,1 daría cero, pero la coincidencia entre cifras obtenidas con procedimientos distintos deja abierta la evolución real.

Un segundo ejemplo aparece el 6 de noviembre. Antes y después del cambio de agua figura 5,7 dKH. El pH pasó de 8,0 a 8,15–8,3. Esta vez merece la pena preguntar [cómo puede variar el pH con la misma lectura de KH](ph-y-kh.md).

## Qué procesos podrían explicar un descenso repetido

| Mecanismo | Qué esperaríamos si actuase por separado | Qué ayudaría a distinguirlo |
| --- | --- | --- |
| Formación de carbonato cálcico por organismos | Consumo de calcio y alcalinidad | Evolución de estructuras calcáreas identificables en imágenes comparables. |
| Precipitación de carbonato cálcico sobre equipos | También consume calcio y alcalinidad | Aparición de incrustaciones y comprobación de su composición. |
| Nitrificación | Consumo de alcalinidad y oxígeno sin una demanda equivalente de calcio por esa reacción | Contexto de carga y evolución de las [formas del nitrógeno](balance-nitrogeno.md). |
| Cambio de agua con menor alcalinidad | El KH de la mezcla se desplaza hacia el del agua nueva | Volumen cambiado y KH de ambas aguas antes de mezclar. |

Los dos primeros mecanismos comparten la [misma relación química ideal](../quimica/sistema-carbonato.md#calcificación-precipitación-y-estado-de-saturación). Incluso un descenso conjunto de calcio y alcalinidad deja abierta la pregunta de dónde se formó el sólido.

## Práctica hipotética

Dos muestras de 4 mL separadas por 48 horas dan lecturas finales de 0,52 y 0,56 mL en la [tabla de Salifert](../quimica/alcalinidad/salifert-carbonate-hardness-alcalinity-profi-test.md#tabla-de-lectura). Entre ambas se sustituyó el 10 % del volumen efectivo por agua de 7,3 dKH. Calcula la variación media y comprueba si la mezcla por sí sola la explica.

<details>
<summary>Pasar de la jeringa a la interpretación</summary>

Las lecturas equivalen a 7,3 y 6,7 dKH. La variación media es (6,7 − 7,3) ÷ 2 = **−0,3 dKH por día**. Esa cifra resume dos días y admite ritmos distintos dentro del intervalo.

Si el único proceso hubiese sido el cambio de agua, el resultado previsto sería 0,90 × 7,3 + 0,10 × 7,3 = **7,3 dKH**. La mezcla por sí sola deja sin explicar los 0,6 dKH de diferencia.

Para comprobar si la caída se repite, compara nuevas lecturas a la misma hora y revisa la dispersión de varias titulaciones de una muestra. Para estudiar su origen, añade calcio, salinidad y una cronología de intervenciones. Con esta pareja de datos aún sería prematuro fijar una pauta de adición.

</details>

## Dos semanas y un cambio de agua

**Serie simulada.** Se usa el mismo método a salinidad constante y se comparan dos periodos de siete días sin aportes de suplementos. Entre ambos hay un cambio del 10 % con agua de 9,0 dKH, 450 mg/L de Ca y 1.400 mg/L de Mg. Para aislar el efecto de la renovación, la fila posterior es un cálculo de mezcla ideal.

| Momento | KH (dKH) | Ca (mg/L) | Mg (mg/L) |
| --- | ---: | ---: | ---: |
| Día 0 | 8,4 | 430 | 1.350 |
| Día 7, antes del cambio | 7,0 | 420 | 1.350 |
| Día 7, tras la mezcla, calculado | 7,2 | 423 | 1.355 |
| Día 14 | 5,8 | 413 | 1.355 |

¿Obtienes la misma demanda semanal si solo comparas el día 0 con el 14? ¿Qué dato de la tabla convendría sustituir por una medición en una serie real?

<details>
<summary>Descontar lo aportado por la mezcla</summary>

En el primer intervalo bajan 1,4 dKH y 10 mg/L de calcio. El magnesio se mantiene. El cambio añade al balance 0,2 dKH, 3 mg/L de calcio y 5 mg/L de magnesio. Por ejemplo, 0,90 × 420 + 0,10 × 450 = **423 mg/L de Ca**.

Con esa referencia calculada, el segundo intervalo repite las tres variaciones del primero. Si solo comparas los extremos, obtienes una caída media semanal de 1,3 dKH y 8,5 mg/L de calcio, y una subida de 2,5 mg/L de magnesio. Esa subida se explica íntegramente por la mezcla en el ejercicio.

En una serie real, mide después de mezclar y comprueba cuánto se dispersan las repeticiones. La misma caída conjunta puede deberse a calcificación o a precipitación. El patrón simulado justifica investigar una demanda repetida de KH y Ca. No demuestra una demanda de todos los componentes de [All-For-Reef](https://www.tropic-marin-smartinfo.com/all-for-reef?lang=en). Antes de valorar una pauta regular en Veril, el [calendario](../planes-y-procedimientos/operacion-recurrente/calendario.md#corrección-de-parámetros) pide identificar y cuantificar el consumo real.

</details>

[Cómo revisar una decisión](decisiones.md) · [Cómo comparar el calcio con el laboratorio](informe-icp.md)

[Revisar la serie anterior a la corrección del test](cambio-de-metodo.md)
