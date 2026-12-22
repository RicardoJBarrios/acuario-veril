# ¿Cuánta agua devuelve la bomba?

[Aprender con Veril · Nivel 2](README.md#movimiento-y-renovación-del-agua) · [Circuito de Veril](../sistema/01_dimensiones/03_hidraulica.md) · [Historial de la sustitución](../planes-y-procedimientos/01_sustitucion-bomba-retorno-jebao-dc-650.md)

El agua pasa de la zona visible del acuario (el *display*) al compartimento técnico integrado. La bomba de retorno la impulsa de vuelta por una salida en forma de pico de pato. La bomba de movimiento, en cambio, desplaza agua dentro del propio display.

```mermaid
flowchart LR
  D[Display] -->|Rebosadero| T[Compartimento técnico]
  T --> R[Bomba de retorno]
  R --> S[Salida de pico de pato]
  S -->|Aquí se recogió el agua| D
  D --> M[Bomba de movimiento]
  M --> D
```

*Esquema funcional del circuito. La forma de las flechas no representa la distribución del flujo entre las rocas.*

## Dos recogidas, dos tiempos

El 19 de octubre de 2026 el propietario encontró el filtro de la **Sicce Micra** bastante obstruido. Las [recogidas en la salida](../sistema/01_dimensiones/03_hidraulica.md#identificación-y-caudal-del-retorno) dieron 500 mL en 15 segundos antes de la limpieza y 850 mL en 10 segundos después.

**Haz una predicción.** En la segunda recogida entró un 70 % más de agua en el recipiente. ¿Aumentó también un 70 % el caudal?

<details>
<summary>Calcular y comparar los caudales</summary>

Para comparar necesitamos el mismo intervalo. Dividimos los litros entre los segundos y multiplicamos por los 3.600 segundos de una hora.

| Recogida | Operación | Caudal | Caudal dividido por los 60 L nominales del display |
| --- | --- | ---: | ---: |
| Antes | 0,500 ÷ 15 × 3.600 | 120 L/h | 2,0 veces/h |
| Después | 0,850 ÷ 10 × 3.600 | 306 L/h | 5,1 veces/h |

El cociente de caudales es **306 ÷ 120 = 2,55**. El aumento fue del **155 %**. Comparar únicamente los mililitros oculta que la segunda recogida duró cinco segundos menos.

</details>

## Qué permite concluir la prueba

La segunda recogida dio mayor caudal. Para aislar el efecto de la limpieza interesaría conocer la variación entre repeticiones con el mismo ajuste, nivel y punto de recogida. Incluso con un caudal conocido, la orientación de la salida y los obstáculos condicionan cómo circula el agua en cada zona. Un solo recipiente en la salida no detecta una zona de poco movimiento detrás de una roca.

**Otro lector afirma que la Jebao renueva el agua de Veril 5,1 veces por hora. ¿Qué corregirías?**

<details>
<summary>Comprobar el equipo, el denominador y el significado de renovar</summary>

La [Jebao DC-650](../conocimiento/04_hardware/jebao-dc-650/jebao-dc-650.md) sustituyó a la [Sicce Micra](../conocimiento/04_hardware/sicce-micra/sicce-micra.md) el 31 de octubre. Los 306 L/h corresponden a la Sicce. La cifra 5,1 utiliza el display. Sobre 75 L nominales de sistema el mismo caudal equivale a 4,08 volúmenes por hora. En ambos cálculos vuelve agua del propio sistema.

La lectura de 9,74 W indicada en [la toma eléctrica](../sistema/01_dimensiones/03_hidraulica.md#alimentación-y-protección-eléctrica-del-retorno) informa de potencia. La [rejilla de la DC-650](../planes-y-procedimientos/disenos-3d/rejilla-dc650/README.md) está instalada y funciona según el propietario. Ninguno de esos datos aporta una recogida cronometrada de la Jebao.

</details>

[Qué registrar en otra prueba](../planes-y-procedimientos/01_sustitucion-bomba-retorno-jebao-dc-650.md#seguimiento-técnico) · [Sustituir agua por agua nueva](dilucion.md)

[Estudiar el movimiento detrás de las rocas](circulacion.md)

[Investigar el cambio de caudal en octubre](historial-retorno.md)
