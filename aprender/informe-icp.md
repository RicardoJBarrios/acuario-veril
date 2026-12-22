# ¿Qué harías con una diferencia entre el laboratorio y el test?

[Aprender con Veril · Nivel 3](README.md#investigar-una-discrepancia) · [Qué mide un ICP](../conocimiento/06_procesos/10_analisis-icp.md) · [Uso previsto en Veril](../planes-y-procedimientos/operacion-recurrente/02_medicion-y-tests.md#análisis-icp-de-laboratorio)

Un informe de laboratorio describe la muestra recogida. Antes de interpretarlo, busca la fecha de toma, el origen del agua y la versión del análisis. La fecha de recepción del informe puede corresponder a un acuario que ya ha pasado por otro cambio de agua.

## Reconstruir una comparación de calcio

Supón que divides una muestra en dos. En casa usas el [kit de calcio de dos reactivos](calcio-y-magnesio.md) con 2 mL de muestra. Envías la otra parte al laboratorio. Todos los resultados del ejemplo son hipotéticos.

| Paso | Dato que conservas |
| --- | --- |
| Lectura original | Émbolo en 0,20 mL |
| Tabla del fabricante | 400 ppm |
| Conversión con densidad supuesta de 1,023 kg/L | 400 × 1,023 = 409,20 mg/L |
| Informe de laboratorio | 410 mg/L |

Al llevar ambos valores a mg/L, la diferencia aritmética es 0,80 mg/L. Los dos decimales proceden de la multiplicación. Para valorar la discrepancia hay que revisar el supuesto de densidad, la resolución del kit y la incertidumbre de ambos métodos.

## Práctica hipotética

El informe también señala fósforo (P) en µg/L. Tu hoja contiene fosfato (PO₄) en mg/L. Un compañero propone convertir las unidades y corregir el agua hasta que coincidan. ¿Qué comprobarías primero?

<details>
<summary>Decidir qué se puede comparar</summary>

Comprueba qué formas de fósforo incluye el método de laboratorio y a qué responde el test. El fósforo elemental informado por ICP puede incluir aportes ajenos al fosfato reactivo. El [factor de conversión de P a PO₄](fosforo-y-fosfato.md) cambia la forma de expresar el resultado. Aplicarlo a todo el P supondría que procede íntegramente de fosfato.

Verifica además que sean muestras del mismo origen y momento, con salinidad comparable y resultados dentro de los límites de cuantificación. Si representan fracciones distintas, conserva dos series identificadas por método.

</details>

## De la discrepancia a una decisión

Una diferencia entre métodos y una desviación respecto al objetivo de Veril son preguntas distintas. Para estudiar una posible corrección, identifica el objetivo y su fundamento, contrasta la desviación con otra muestra comparable y revisa las intervenciones desde la toma. Una propuesta de ajuste requeriría además conocer el volumen efectivo de agua y la concentración del producto. [Revisa qué datos permitirían valorar una corrección](valorar-correccion.md) antes de estudiar la [decisión](decisiones.md).
