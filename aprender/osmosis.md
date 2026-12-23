# ¿Qué cuenta cada lectura del agua de ósmosis?

[Aprender con Veril · Nivel 1](README.md#filtración-y-mantenimiento) · [Diseño de la rama DI](../conocimiento/04_hardware/di-ro/sistema-di.md) · [Procedimiento previsto para la resina](../planes-y-procedimientos/operacion-recurrente/03_rellenado-resina-di.md)

El agua de reposición y el agua que se usa para preparar una mezcla salada comparten un punto de partida. En el diseño de Veril, la ósmosis inversa (RO) produce un agua filtrada llamada *permeado*. Una derivación anterior a la remineralización conduce parte de ese permeado a dos etapas de desionización (DI). Las resinas retienen iones del agua.

El [23 de diciembre de 2026](../operaciones/2026/12.md#dia-23) el sistema aún estaba en montaje. Los [11 ppm de TDS del día 15](../operaciones/2026/12.md#dia-15) se midieron en agua desionizada UNEX-NEUTREX de garrafa. Esa lectura queda fuera de los tres puntos del esquema.

## De la entrada a la salida

```mermaid
flowchart LR
  R[Permeado del RO] --> A[TDS 1]
  A --> B[DI1]
  B --> C[TDS 2]
  C --> D[DI2]
  D --> E[TDS 3]
```

El esquema representa la [ruta prevista para el RO6CB](../conocimiento/04_hardware/ro6cb/aplicacion-veril.md). Los números identifican puntos de lectura. La compra de un [medidor ARKA](../conocimiento/04_hardware/arka-myaqua-in-line-tds/arka-myaqua-in-line-tds.md) no establece en cuál de ellos se instaló.

TDS significa sólidos disueltos totales. El valor indicado por el medidor ayuda a comparar tramos del circuito. No identifica cada sustancia presente. Para interpretar una diferencia importa conocer el punto, el instrumento y las condiciones de lectura.

## ¿Qué cambio quedaría oculto mirando solo la salida?

Datos ficticios en ppm indicadas por el medidor, con flujo y condiciones de lectura comparables.

| Visita | TDS 1 · Antes de DI1 | TDS 2 · Entre etapas | TDS 3 · Salida |
| --- | ---: | ---: | ---: |
| A | 8 | 0 | 0 |
| B | 8 | 3 | 0 |
| C | 15 | 3 | 0 |

**Predice.** ¿Qué tramo investigarías al pasar de A a B? ¿Qué novedad aporta C?

<details>
<summary>Leer la serie desde la entrada</summary>

Entre A y B, el valor de entrada permanece en 8 y el intermedio aumenta. La primera etapa merece atención. Es compatible con una pérdida de capacidad de DI1, aunque conviene distinguirla de una lectura inestable o de un problema en el recorrido del agua.

En C también cambia el agua que llega desde el RO. Antes de atribuir la diferencia a la resina, interesa comparar el permeado y las condiciones de producción. Las tres visitas comparten una lectura final de cero. Ese dato aislado oculta las diferencias anteriores.

</details>

## Qué permite decidir una lectura

La [pauta de renovación por etapas](../planes-y-procedimientos/operacion-recurrente/03_rellenado-resina-di.md#renovación-por-etapas) explica por qué se observa el punto intermedio. El [apartado de aceptación](../planes-y-procedimientos/operacion-recurrente/03_rellenado-resina-di.md#montaje-enjuague-y-aceptación) distingue estabilidad de las lecturas, estanqueidad y criterio operativo. Las cifras del ejercicio no fijan umbrales de uso para Veril.

[Destino 1 · Reponer evaporación](reposicion.md) · [Destino 2 · Preparar agua salada](../cambios-de-agua.md)
