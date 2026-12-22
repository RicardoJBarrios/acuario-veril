# Siete preguntas sobre un acuario de arrecife

[Verilpedia](../README.md) · [Configuración de Veril](../../sistema/README.md) · [Aprender con casos](../../aprender/README.md)

Una dimensión es una manera de estudiar el acuario. Mira, por ejemplo, la roca baja de los zoas. Su posición determina cuánto espacio queda para limpiar el cristal. Su relieve influye en la corriente y en las sombras. Para entender por qué dos grupos vecinos pueden responder de forma distinta, conviene reunir esas observaciones.

<a id="dimensiones"></a>

## Las siete dimensiones de Veril

| Capítulo | Pregunta que resuelve | Aplicación en Veril | Caso práctico |
| --- | --- | --- | --- |
| [Infraestructura](01_infraestructura.md) | ¿Qué contiene el agua y qué espacio queda para los equipos? | [Urna con compartimento lateral](../../sistema/01_dimensiones/01_infraestructura.md) | [Comparar niveles entre cámaras](../../aprender/niveles.md) |
| [Espacio](02_espacial.md) | ¿Qué zonas quedan libres para el paso, el crecimiento y la limpieza? | [Distribución de roca y arena](../../sistema/01_dimensiones/02_espacial.md) | [Estimar el espacio que ocupa una roca](../../aprender/rocas.md) |
| [Hidráulica](03_hidraulica.md) | ¿Por dónde pasa el agua y qué transporta? | [Retorno y bomba de movimiento](../../sistema/01_dimensiones/03_hidraulica.md) | [Seguir partículas en dos alturas](../../aprender/flujo-y-polipos.md) |
| [Iluminación](04_iluminacion.md) | ¿Qué luz llega a cada zona durante el día? | [Luminaria y perfiles](../../sistema/01_dimensiones/04_iluminacion.md) | [Calcular la dosis diaria](../../aprender/dosis-de-luz.md) |
| [Química](05_quimica.md) | ¿Qué hay disuelto y cómo cambia su concentración? | [Referencias químicas de maduración](../../sistema/01_dimensiones/05_quimica.md#referencias-químicas-para-la-maduración) | [Comparar pH y alcalinidad](../../aprender/ph-y-kh.md) |
| [Biología](06_biologica.md) | ¿Qué necesitan los organismos y qué recursos comparten? | [Comunidad de arrecife mixto](../../sistema/01_dimensiones/06_biologia.md) | [Estudiar la competencia por alimento](../../aprender/recursos-compartidos.md) |
| [Procesamiento](07_procesamiento.md) | ¿Qué materia se transforma, se acumula o sale del sistema? | [Método Berlín en Veril](../../sistema/01_dimensiones/07_procesamiento.md) | [Seguir el destino del alimento](../../aprender/filtracion.md) |

## Cómo se relacionan

El esquema sigue algunas relaciones que se pueden investigar en la urna. Las flechas muestran qué condiciona a qué. Para saber cuánto influye cada factor hay que comparar observaciones.

```mermaid
flowchart TD
    I["Infraestructura"] -->|delimita| E["Espacio entre las rocas"]
    E -->|abre y estrecha pasos| H["Circulación del agua"]
    E -->|crea sombras| L["Luz que llega a cada zona"]
    H -->|transporta partículas| P["Procesamiento de la materia"]
    H -->|lleva alimento| B["Comunidad biológica"]
    L -->|permite la fotosíntesis| B
    B -->|consume y libera sustancias| Q["Química del agua"]
    P -->|transforma y retira sustancias| Q
    Q -->|condiciona el crecimiento| B
```

## De la roca a los pólipos

En la [roca de los zoas](../../sistema/03_biologia/04_unidades-incorporadas/zoas-2026-12-16.md#posiciones-iniciales), el grupo central posterior está elevado y el delantero queda más cerca del cristal. Si en una visita abrieran de forma distinta, podrías empezar por tres comparaciones.

- **Espacio e iluminación.** Localiza las bases en las fotos y comprueba qué punto representa el [mapa de luz](../../aprender/zoas-y-luz.md). Una referencia de zona puede ocultar sombras locales.
- **Hidráulica y procesamiento.** Sigue partículas junto a ambas bases. Distingue [cuántas llegan de cuántas permanecen](../../aprender/comparar-zonas.md).
- **Biología y química.** Compara cada grupo consigo mismo a la misma hora del fotoperiodo. Contrasta los cambios de [apertura](../../aprender/diagnostico.md) con las mediciones de agua de esas fechas. Una muestra común describe el entorno compartido y deja abiertas las diferencias entre bases.

La [operación y el mantenimiento](../06_procesos/05_operacion.md) conectan las siete preguntas con lo que se puede comprobar en cada visita.
