# Baja el nivel en Retorno. ¿Falta agua en la urna?

[Aprender con Veril · Nivel 3](README.md#investigar-una-discrepancia) · [Recorrido entre cámaras](urna.md) · [Reposición automática](reposicion.md)

El sensor de reposición observa una parte de la urna. Si la Jebao devuelve al display más agua de la que llega a la cámara de Retorno durante un intervalo, el nivel de esa cámara baja. Parte del agua puede estar acumulándose al otro lado de un paso estrecho.

![Vista superior de las tres cámaras del compartimento técnico](../conocimiento/04_hardware/urna/vista-superior-compartimento-tecnico.jpg)

Sigue el [recorrido hidráulico](../conocimiento/04_hardware/urna/tecnica.md#recorrido-hidráulico). El agua entra desde el display, pasa por debajo del primer separador, supera el siguiente y regresa al display impulsada por la bomba. Una observación simultánea a ambos lados de cada paso permite localizar dónde cambia el reparto.

## Dos escenas hipotéticas

Las flechas comparan cada zona con **su propia marca habitual** bajo el mismo ajuste de retorno. Son instantáneas de un cambio en curso, antes de cualquier reposición en el ejercicio.

| Escena | Display | Entrada | Skimmer | Retorno |
| --- | --- | --- | --- | --- |
| A | Similar | Similar | Similar | Baja |
| B | Sube | Baja | Baja | Baja |

¿Qué investigarías primero en cada escena? ¿Puedes calcular cuántos litros faltan contando las flechas?

<details>
<summary>Seguir el agua hacia atrás desde Retorno</summary>

En A, revisa el intervalo desde la última reposición, las retiradas de agua y la evolución de la salinidad. Una pérdida por evaporación es compatible con el patrón. Una retirada de agua salada también podría bajar el nivel.

En B, el primer cambio de signo aparece entre el display y Entrada. Comprueba visualmente el paso que los comunica y si cambió el régimen de la bomba. Una restricción de entrada podría hacer que el agua se acumulara en el display mientras disminuye en las cámaras. El patrón orienta la búsqueda y deja abierta la causa.

Cada zona tiene una superficie distinta. Para estimar volumen necesitas la altura que cambió en cada una y la superficie libre efectiva. También debes incluir las zonas donde el agua subió.

</details>

## Práctica de balance

En una urna idealizada, el display tiene 1.500 cm² de superficie libre y sube 2 mm. Las cámaras juntas tienen 300 cm² y bajan todas 10 mm. Las superficies se mantienen constantes. ¿Cuánto cambia el volumen total?

<details>
<summary>Sumar ganancias y pérdidas</summary>

El display gana 1.500 × 0,2 = 300 cm³. Las cámaras pierden 300 × 1 = 300 cm³. El balance es **0 mL**. Se han redistribuido 300 mL. Reponer esa cantidad añadiría agua al conjunto. Estas dimensiones pertenecen al ejemplo.

</details>

## Cómo reconocer la recuperación

Vuelve a comparar las marcas de todas las zonas con el retorno en condiciones equivalentes. Distingue el paso visible de agua, la estabilización de los niveles y cualquier aporte del depósito. Una sola marca recuperada tras reponer deja abierta la causa del descenso.

[Niveles de referencia de la urna](../conocimiento/04_hardware/urna/tecnica.md#niveles-de-agua) · [Qué demuestra una toma disponible](incidencias.md)
