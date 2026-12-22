# Árbol de diagnóstico

[Diagnóstico y bioseguridad](README.md) · [Comparar señales](identificacion-rapida.md) · [Practicar con dos pólipos cerrados](../../../aprender/diagnostico.md)

Empieza por la velocidad del cambio y por los animales afectados. Una pérdida rápida de tejido merece atención aunque el organismo que aparece en la foto siga sin identificar. La comparación entre días sirve para estudiar cambios estables y nunca debe retrasar la atención de un deterioro rápido.

```mermaid
flowchart TD
  A[Describir el cambio y situarlo en el tiempo] --> B{¿Respiración alterada, pérdida activa de tejido o deterioro rápido?}
  B -->|Sí| C[Priorizar al animal y revisar el entorno con ayuda competente]
  B -->|Sin esas señales| D{¿Qué ha cambiado?}
  D -->|Conducta o aspecto| E[Comparar el mismo animal y sus vecinos]
  D -->|Película o filamentos| F[Comparar superficie, forma y extensión]
  D -->|Acompañante| G[Separar presencia, contacto y daño]
  E --> H{¿Qué dato cambiaría la decisión?}
  F --> H
  G --> H
  H -->|Evolución| I[Repetir una observación comparable]
  H -->|Identidad| J[Buscar rasgos distintivos o identificación especializada]
  H -->|Condiciones del agua| K[Contrastar mediciones y cambios recientes]
  C --> L[Revisar la evolución y las actuaciones realizadas]
  I --> L
  J --> L
  K --> L
```

## Cómo recorrer el árbol

| Situación | Primera pregunta | Dónde contrastarla |
| --- | --- | --- |
| Un pez respira de forma distinta | ¿Qué otros peces cambiaron a la vez y qué mediciones corresponden a ese momento? | [Prioridad diagnóstica en peces](../../02_biologia/04_peces/06_salud/enfermedades-y-problemas.md#prioridad-diagnóstica) |
| El borde de tejido retrocede | ¿Cuánto ha avanzado respecto a un punto fijo y en qué intervalo? | [Salud de corales](../../02_biologia/03_cnidarios-sesiles/01_corales/06_salud/README.md) |
| Un pólipo permanece cerrado | ¿Se compara la misma base en la misma fase de luz? | [Señales y comprobaciones de Veril](../../../planes-y-procedimientos/maduracion/04_plan-indicadores-visuales-corales.md#señales-y-comprobaciones) |
| Hay un animal junto a un daño | ¿Se observó la interacción o se descubrieron juntos después? | [Organismos acompañantes](../../02_biologia/05_invertebrados/07_riesgos/README.md) |
| Aparece una película parda | ¿Dónde se acumula, qué textura presenta y qué cambia entre luz y oscuridad? | [Comparar películas](../../../aprender/pelicula.md) |

Si la identificación determina la intervención, la apariencia puede ser insuficiente. Una película con burbujas deja abiertas varias posibilidades. Para distinguir *Ostreopsis*, *Amphidinium* y *Prorocentrum* puede hacer falta microscopía o una identificación especializada. Evita apagar la circulación, forzar nitrato o fosfato a cero o cambiar varias variables para provocar una respuesta visual.

## Cómo revisar el resultado

Vuelve a la señal inicial. Si preguntabas por la apertura de los pólipos, compara su apertura. Si preguntabas por el avance de una lesión, vuelve al mismo borde. Que el organismo sospechoso haya desaparecido de la foto responde a otra pregunta.

En la [ficha de intervención](../05_aprender-de-una-intervencion.md#ficha-para-copiar), distingue qué cambió, qué se hizo y qué explicaciones siguen abiertas. Si aparece una nueva señal de deterioro, vuelve a valorar la prioridad.
