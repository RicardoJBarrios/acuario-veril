# Ocho preguntas para orientarte en Veril

[Portada](../README.md) · [Casos por nivel](README.md)

Abre la portada en otra pestaña. Para cada pregunta busca la respuesta desde allí y anota qué página te permitió decidir. Despliega la solución después de escribir tu respuesta. Cuando encuentres una cifra, intenta explicar qué se midió, cuándo y en qué condiciones.

## 1. ¿Cuánta agua puedes retirar?

Encuentra en dos clics como máximo cómo preparar un cambio. El diseño del barril prevé llenarlo con 27 L. ¿Qué comprobarías antes de retirar ese volumen del acuario?

<details>
<summary>Comprobar el recorrido y los dos límites</summary>

En la portada, «Preparar una tarea» lleva directamente a [Antes de retirar agua](../cambios-de-agua.md#antes-de-retirar-agua). Primero averigua cuánto puedes trasvasar descontando el agua que queda en el fondo y en la manguera. Después comprueba hasta dónde puede bajar el nivel en el acuario manteniendo la roca cubierta y los equipos dentro de sus niveles de trabajo.

Los [27 L de diseño, los 10 L cambiados el 11 de diciembre y los 7,5 L de la pauta semanal](../cambios-de-agua.md#referencias-para-cambios-de-agua) responden a tres preguntas distintas. Practica el [cálculo del volumen útil](mezcla.md).

</details>

## 2. ¿Por qué el cambio semanal representa un 10 %?

Dos personas dividen los mismos 7,5 L y obtienen 10 % y 12,5 %. ¿Qué volumen usó cada una y cuál corresponde al cambio?

<details>
<summary>Identificar el denominador</summary>

La pauta se refiere al [sistema completo](../estado-del-sistema.md). El cálculo es **7,5 ÷ 75 × 100 = 10 %**. Si divides entre los 60 L del display obtienes 12,5 %. Esa segunda base sirve, por ejemplo, para [expresar el retorno en volúmenes del display por hora](retorno.md). Ambos volúmenes son nominales. Para predecir la dilución real importa el volumen efectivo de agua.

</details>

## 3. ¿Entrega la Jebao 306 L/h?

Busca la recogida de agua que originó esa cifra y comprueba qué bomba estaba instalada.

<details>
<summary>Reconstruir el caudal y la fecha</summary>

El 19 de octubre, después de lavar el filtro y reinstalar la **Sicce Micra**, se recogieron 850 mL en 10 s. El caudal calculado fue **0,85 L ÷ 10 s × 3600 s/h = 306 L/h**. La [Jebao DC-650 se instaló el 31 de octubre](../sistema/01_dimensiones/03_hidraulica.md#identificación-y-caudal-del-retorno). Para conocer su caudal habría que repetir la recogida con ella. El [historial del retorno](historial-retorno.md) permite distinguir el efecto observado tras limpiar de la sustitución posterior.

</details>

## 4. ¿Por qué aparecen dos recetas de sal?

¿Qué sal se usó el 11 de diciembre? ¿Basta la compra para demostrarlo? ¿Puedes reutilizar los gramos por litro de la receta anterior?

<details>
<summary>Separar producto, lote y preparación</summary>

La [receta anterior](../planes-y-procedimientos/operacion-recurrente/01_cambios-agua.md) corresponde a Aquaforest Reef Salt, lote 4502148. El [7 de diciembre](../operaciones/2026/12.md#dia-07) se compró [Tropic Marin Pro-Reef](../quimica/salinidad/tropic-marin-pro-reef-sal-marina.md). La [preparación del día 11](../operaciones/2026/12.md#dia-11) documenta su uso en 10 L a 35 ppt. Se midieron 360 mL de sal por volumen. La receta anterior usa masa y corresponde a otro producto.

</details>

## 5. ¿Qué KH corresponde a 0,52 mL?

En un ejercicio de Salifert usas 4 mL de muestra. La jeringa empieza en 1,00 mL y termina en 0,52 mL. ¿Qué valor buscas en la tabla y qué resultado anotas?

<details>
<summary>Distinguir posición y consumo</summary>

En el modo estándar de 4 mL, la [fila de 0,52 mL](../quimica/alcalinidad/salifert-carbonate-hardness-alcalinity-profi-test.md#tabla-de-lectura) da **7,3 dKH**. Los 0,48 mL dispensados salen de la resta. Conserva el modo, la posición final y el resultado juntos. El [ejercicio de alcalinidad](alcalinidad.md#reconstruye-el-resultado) permite cambiar el tamaño de muestra y comprobar por qué importa anotarlo.

</details>

## 6. ¿Qué luz recibe el zoa central posterior?

Identifica su base entre las dos centrales. En el mapa aparece una referencia de ≈90 en la roca baja. ¿Se la asignarías a cada pólipo bajo Azul 45?

<details>
<summary>Contrastar la fotografía con el mapa</summary>

La [base posterior liv-0011](../sistema/03_biologia/04_unidades-incorporadas/liv-0011-zoa-centro-posterior.md) tenía cuatro pólipos, tantos como la delantera. La posición permite distinguirlas. En la roca baja izquierda frontal, el [ensayo del perfil Arrecife 75](zoas-y-luz.md#leer-el-mapa) dio una lectura directa de 70. Aplicando el factor orientativo de 1,25 se obtienen 87,5, redondeados a ≈90 µmol de fotones·m⁻²·s⁻¹. Para estimar la exposición de esa base bajo Azul 45 habría que comprobar tanto el punto como el perfil de luz.

</details>

## 7. ¿Qué sabía el controlador a las 17:28?

El 27 de septiembre la pantalla mostraba 28,8 °C a las 17:11 y a las 17:28. ¿Qué sensor daba el dato? ¿Puedes demostrar que el agua se mantuvo estable o que el aire acondicionado la enfrió?

<details>
<summary>Comprobar la hora de la muestra y el efecto físico</summary>

La [sonda de agua off-sns-05](../sistema/04_control-termico.md) está en la cámara del espumador. A las 17:28 la última actualización numérica seguía siendo la de las **17:11**. Es una muestra vista dos veces. El [episodio de automatización](automatizacion.md#reconstruye-el-episodio) distingue el estado del controlador de la confirmación posterior del propietario de que el Rowenta estaba en frío a 24 °C. Esa cifra es la consigna del equipo. Para evaluar la evolución del agua hacen falta nuevas muestras.

</details>

## 8. ¿Qué cambió al cerrar el ciclado?

El 10 de noviembre el amonio ya marcaba cero. ¿Por qué importa volver a la tabla del día 18? Formula una pregunta que quede abierta en la maduración.

<details>
<summary>Revisar el intervalo y el alcance del ensayo</summary>

Tras la [segunda carga del 7 de noviembre](../planes-y-procedimientos/ciclado/README.md#detalle-de-la-respuesta-a-la-segunda-carga), el día 10 el nitrito se anotó como **0,1–0 mg/L**. Sustituir ese intervalo por cero adelantaría el cierre sin evidencia. El día 18 se documentaron ambos ceros y se cerró el ciclado. La [secuencia de mediciones](ciclado.md#reconstruye-la-segunda-carga) deja abierta la fecha exacta en que ambos alcanzaron cero.

Una pregunta para la [maduración](maduracion.md) es si los copépodos inoculados el 20 de noviembre se establecieron. Para investigarla, busca [qué observaciones permitirían seguir su presencia](microfauna.md).

</details>

## Repite el caso que más te costó

Si te perdiste, vuelve a la portada y prueba otra entrada. Si llegaste a la página correcta pero tu conclusión cambió, identifica qué detalle te hizo corregirla. Termina con una frase que puedas defender con la fuente y otra que describa qué comprobarías después.
