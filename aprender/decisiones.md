# ¿Qué evidencia justificaría cambiar una decisión?

[Aprender con Veril · Nivel 3](README.md#supervisión-diagnóstico-y-decisiones) · [Historial y planes](../planes-y-procedimientos/README.md)

Una buena revisión empieza por formular qué resultado se esperaba y cuándo se introdujo el cambio. En Veril hay dos casos especialmente útiles para practicar. En uno se modificó una regla de refrigeración. En el otro se sustituyó una bomba.

## Caso 1 · ¿Funcionó la nueva lógica térmica?

La [ficha del piloto](../sistema/04_control-termico.md#estado-de-validación) resume dos sesiones iniciadas por la automatización. La tabla conserva los puntos que recoge esa síntesis. Las temperaturas corresponden al agua.

| Sesión de 2026 | Inicio | A los 30 min | A los 60 min | A las 2 h |
| --- | ---: | ---: | ---: | ---: |
| 26 de octubre | 27,5 °C | 27,4 °C | 27,3 °C | 27,0 °C |
| 27 de octubre | 27,5 °C | 27,4 °C | 27,3 °C | 27,0 °C |

El **28 de octubre** se cambió la lógica del piloto para anticipar la refrigeración. Un lector afirma que los dos descensos de medio grado demuestran que la nueva regla funcionó.

**¿Qué parte de la afirmación puedes comprobar con la tabla?**

<details>
<summary>Separar el cálculo de la evaluación</summary>

En ambas sesiones, 27,0 − 27,5 = **−0,5 °C** en dos horas. El cambio medio fue de −0,25 °C/h. Esa media resume los extremos del intervalo y no sustituye las pendientes de 30 y 60 minutos que evalúa el controlador.

Las dos sesiones preceden a la modificación. Sirven de antecedente para comparar episodios posteriores. Tampoco aíslan la influencia del climatizador frente a la temperatura del despacho y otros cambios coincidentes.

</details>

### Cómo plantear una revisión

Para estudiar si el piloto anticipa mejor la refrigeración, compara episodios anteriores y posteriores con condiciones iniciales semejantes. Busca la versión de la regla, temperatura y tendencia de partida, ambiente, hora de la orden, comprobación del aparato, máximo posterior y duración de cada episodio. Si una serie tiene huecos, identifica el máximo **observado** y conserva los huecos.

Una sesión que arranca antes permite evaluar el momento de la orden. Para valorar el efecto sobre el agua hay que seguir la evolución posterior. [Cómo se evalúan las condiciones del piloto](control-termico.md).

## Caso 2 · ¿Mejoró el retorno al cambiar la bomba?

El [historial de la sustitución](../planes-y-procedimientos/01_sustitucion-bomba-retorno-jebao-dc-650.md) permite distinguir dos objetivos. El propietario comunicó que instaló la Jebao DC-650 y comprobó su funcionamiento. La pregunta sobre cuánto caudal entrega en comparación con la Sicce requiere otra evidencia.

**¿Qué comparación elegirías?**

- A. Los vatios de la toma frente al caudal nominal de la bomba.
- B. Dos recogidas de la Sicce, antes y después de su limpieza.
- C. Una recogida de cada bomba en el mismo punto de salida, con tiempo, ajuste y condiciones del circuito identificados.

<details>
<summary>Comparar las alternativas con la misma pregunta</summary>

La opción C permite comparar litros por hora de ambas bombas en las condiciones ensayadas. La B responde a otra pregunta útil sobre una limpieza. La A mezcla potencia y caudal. La [lección de retorno](retorno.md) permite reconstruir las recogidas disponibles.

Puede cerrarse una tarea de instalación y mantenerse abierta la comparación de rendimiento.

</details>

## Plantilla para la próxima revisión

Si aún puedes elegir qué observar, usa la [ficha de preparación](../conocimiento/08_practicas/05_aprender-de-una-intervencion.md#ficha-para-copiar). Para revisar una decisión ya tomada, reconstruye lo que se sabía en ese momento.

| Pregunta | Qué conservar |
| --- | --- |
| ¿Qué se quería conseguir? | Resultado observable, situación de partida y alternativa considerada |
| ¿Qué cambió? | Decisión, fecha, versión o equipo y alcance |
| ¿Qué se observó después? | Mediciones originales, tiempos, condiciones y fuente |
| ¿Qué más pudo influir? | Cambios coincidentes y datos que permitirían distinguirlos |
| ¿Qué conclusión admite la comparación? | Resultado respaldado, incertidumbre y evidencia que cambiaría la conclusión |

[Consultar las sesiones y sus límites](../sistema/04_control-termico.md#seguimiento-necesario) · [Comparar una intervención de mantenimiento](mantenimiento.md)
