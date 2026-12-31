# Histórico de operaciones y mediciones

[Operaciones](../README.md) · [Plan de mejora](../../.tools/documentacion/plan-de-mejora.md) · [Métodos de medición](../../quimica/medicion/README.md).

El histórico usa SQLite para localizar y comparar registros fechados. La tabla `operacion` contiene el texto de cada día y su ancla. La vista `historico` añade el enlace al diario a las lecturas estructuradas de `medicion`. El grafo permite encontrar el parámetro, el instrumento, la ficha de referencia y el día. Los nodos fechados ofrecen el mismo identificador que SQLite, **AAAA-MM-DD**.

## Consultar

Desde la raíz del repositorio:

```bash
python3 .tools/historico/historico.py sincronizar
python3 .tools/historico/historico.py dia 2026-12-30
python3 .tools/historico/historico.py operaciones --desde 2026-12-23 --texto Easybooster
python3 .tools/historico/historico.py mediciones --magnitud alcalinidad --muestra acuario
python3 .tools/historico/historico.py mediciones --magnitud tds --instrumento ARKA --json
```

La base local se genera en `.tools/historico/veril.sqlite3`. Consulta el [índice revisable de mediciones](mediciones.tsv) y el [esquema SQL](../../.tools/historico/esquema.sql).

El resultado literal conserva el orden comunicado de intervalos como **0,1–0 mg/L**, y la consulta tiene límites numéricos separados. `valor` queda vacío para intervalos y límites unilaterales. Distingue la salinidad en ppt de la SG, el fósforo medido del fosfato calculado y la posición de jeringa del resultado. La columna `muestra` separa la mezcla, el acuario, las diluciones y la salida del DI. La columna `procedencia` distingue diario, Home Assistant y estimaciones. Un instrumento sin atribución y una hora sin comunicar se dejan vacíos. La base conserva unidades originales y no las convierte automáticamente.

```sql
SELECT fecha, hora, muestra, resultado_literal, unidad, fuente
FROM historico
WHERE magnitud = 'salinidad' AND muestra = 'mezcla'
ORDER BY fecha, linea;
```

La consulta `python3 .tools/historico/historico.py plan` devuelve las ventanas de 2027 y 2028 y la aprobación de la composición. Se reconstruye desde el calendario común. Los registros de Operaciones documentan las incorporaciones ejecutadas.

## Registrar y mantener

1. Añade el hecho o la lectura al [diario](../README.md), en su fecha y con la fuente que corresponda. Incluye allí las actuaciones, lecturas y cálculos derivados, con su método y unidades. Enlaza las interpretaciones de su ficha temática.
2. Usa `registrar` para añadir una lectura a la serie y regenerar la base. Pasa el resultado literal y la línea exacta del diario en `--evidencia`. Consulta `registrar --help` para incluir la muestra, la unidad y el instrumento, entre otros campos. Indica `--hora` y `--zona-horaria` juntos cuando conste el momento.
3. Usa `sincronizar` tras añadir una operación o corregir una fila existente del índice. La importación valida el día y la correspondencia de la lectura y la jeringa con la evidencia. La base se publica completa tras la validación y se rechazan duplicados.

```bash
python3 .tools/historico/historico.py registrar AAAA-MM-DD magnitud 'lectura literal' \
  --muestra 'nombre de la muestra' --unidad 'unidad' \
  --evidencia 'línea exacta de la entrada de ese día'
```

La base contiene todo el diario migrado y un conjunto de lecturas verificadas para las series. La presencia de un día sin filas de medición indica que su texto sigue disponible en `operacion`. Antes de interpretar un hueco, consulta ese texto. Los resultados de la base son locales y regenerables.
