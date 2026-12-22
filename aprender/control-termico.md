# ¿Por qué la misma temperatura puede producir dos decisiones?

[Aprender con Veril · Nivel 3](README.md#supervisión-diagnóstico-y-decisiones) · [Tabla de reglas del piloto](../sistema/04_control-termico.md#lógica-piloto-instalada)

El piloto de refrigeración documentado para Veril tiene en cuenta el valor del agua, cuánto tiempo lleva en esa situación y cómo está cambiando. Estos ejercicios simulan la lógica descrita desde el 28 de octubre de 2026. No envían órdenes al equipo.

## Primera decisión · ¿Se cumplen las condiciones?

En los tres casos suponemos una lectura de agua válida, control habilitado, sincronización disponible y ninguna restricción temporal por apagado reciente. El controlador parte del estado normal. Las derivadas están ausentes en este primer ejercicio.

| Caso | Temperatura del agua | Entorno |
| --- | --- | --- |
| A | 26,4 °C durante 15 min | Previsión de 31 °C dentro de 3 h |
| B | 26,5 °C durante 10 min | Dos sensores ambientales recientes marcan 29,2 y 29,4 °C |
| C | 26,8 °C durante 5 min | Sin lecturas de ambiente ni previsión disponibles |

**Predice.** ¿Qué caso activa la condición preventiva? ¿Cuál cumple el respaldo por temperatura del agua?

<details>
<summary>Resolver las tres situaciones</summary>

- **A.** La previsión supera el umbral ambiental. El agua todavía está por debajo de los 26,5 °C que exige la condición preventiva.
- **B.** Se cumplen tanto la persistencia del agua como el requisito de dos sensores interiores. Corresponde al estado preventivo.
- **C.** Se cumple el respaldo por temperatura del agua. La regla de refrigeración puede aplicarse aunque falten las señales ambientales.

B y C pueden dar la misma consigna de 25 °C al Rowenta por motivos distintos. Para explicar una sesión conviene registrar la condición que se cumplió.

</details>

## Segunda decisión · ¿Qué aporta la tendencia?

Con el agua a 26,6 °C, las pendientes de 30 y 60 minutos son +0,30 y +0,20 °C/h. Ambas son recientes. El piloto utiliza la menor y proyecta dos horas.

**26,6 + 2 × 0,20 = 27,0 °C.**

La proyección alcanza el umbral de esa rama. Para que la regla actúe también debe mantenerse la condición durante cinco minutos. El cálculo describe qué ocurriría si continuara la pendiente elegida.

**Cambia un solo dato.** La pendiente de 60 minutos lleva 25 minutos sin actualizarse. ¿Se puede usar únicamente la de 30 minutos?

<details>
<summary>Comprobar el papel de cada dato</summary>

La rama anticipativa requiere dos pendientes válidas actualizadas en los últimos 20 minutos. Si una envejece, esa rama queda descartada. Las demás condiciones se evalúan con sus propios requisitos. Perder una derivada y perder la comunicación de la sonda de agua tienen consecuencias diferentes. Consulta [los límites del piloto](../sistema/04_control-termico.md#protección-autoridad-y-límites).

</details>

## Tercera decisión · ¿Entrar o salir?

A 27,6 °C, una sesión que ya estaba en protección aún no cumple la condición de salida. Para reducir a refrigeración debe permanecer por debajo de 27,5 °C durante 15 minutos. En cambio, si venía refrigerando, 27,6 °C por sí solo tampoco alcanza los 28,0 °C de entrada en protección.

Esta diferencia entre umbrales de entrada y salida se llama **histéresis**. Hace que el estado anterior importe. Para revisar una transición busca también la duración y la secuencia previa.

[Reconstruir una sesión real documentada](automatizacion.md) · [Evaluar si cambió el resultado](decisiones.md)
