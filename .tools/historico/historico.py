"""Reconstruye y consulta el histórico local de Veril."""
import argparse
import csv
from datetime import date
import fcntl
import hashlib
import json
from pathlib import Path
import re
import sqlite3
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OPERACIONES = ROOT / "operaciones"
BASE = HERE / "veril.sqlite3"
INDICE = OPERACIONES / "historico/mediciones.tsv"
CAMPOS = ("fecha", "hora", "zona_horaria", "magnitud", "muestra", "momento", "instrumento",
          "procedencia", "resultado_literal", "unidad", "jeringa_literal", "evidencia", "contexto")
ENTRADA = re.compile(r'^<a id="(dia-(\d{2}))"></a>\n## [^\n]+', re.M)
NUMERO = r'\d+(?:[.,]\d+)*'
CAPTURA = re.compile(rf'^(≈|[<>≤≥]|cerca de )?\s*({NUMERO})(?:\s*([–-])\s*(<|≤)?\s*({NUMERO}))?(\+)?')


def fecha_iso(value):
    parsed = date.fromisoformat(value)
    if parsed.isoformat() != value:
        raise ValueError(f"Fecha fuera del formato AAAA-MM-DD: {value}")
    return value


def numero(value):
    if ',' in value:
        return float(value.replace('.', '').replace(',', '.'))
    if re.fullmatch(r'\d{1,3}(?:\.\d{3})+', value) and not value.startswith('0.'):
        return float(value.replace('.', ''))
    return float(value)


def magnitud_numerica(literal, unidad):
    detected = re.match(rf"^entre ({NUMERO}) y ({NUMERO})", literal)
    if detected:
        low, high = sorted(map(numero, detected.groups()))
        return None, low, high, "intervalo"
    match = CAPTURA.match(literal)
    if not match:
        return None, None, None, "cualitativo"
    prefix, number, separator, upper_limit, end, plus = match.groups()
    val = float(number.replace(',', '.')) if unidad == 'SG' else numero(number)
    if separator:
        low, high = sorted((val, numero(end)))
        return None, low, high, "intervalo superior abierto" if upper_limit == '<' else (
            "intervalo aproximado" if prefix == '≈' else "intervalo")
    if prefix in ('<', '≤'):
        return None, None, val, prefix
    if plus or prefix in ('>', '≥'):
        return None, val, None, prefix or 'al menos'
    return val, None, None, "aproximado" if prefix in ('≈', 'cerca de ') else "puntual"


def leer_operaciones():
    dias = {}
    for path in sorted(OPERACIONES.glob("[0-9][0-9][0-9][0-9]/[0-9][0-9].md")):
        text = path.read_text()
        entries = list(ENTRADA.finditer(text))
        if not entries:
            raise ValueError(f"Mes sin entradas fechadas: {path.name}")
        title = path.relative_to(ROOT).as_posix()
        for index, entry in enumerate(entries):
            anchor, day = entry.groups()
            when = fecha_iso(f"{path.parent.name}-{path.stem}-{day}")
            if when in dias:
                raise ValueError(f"Hay dos entradas para {when}")
            end = entries[index + 1].start() if index + 1 < len(entries) else len(text)
            lines = text[entry.end():end].splitlines()
            start = text.count('\n', 0, entry.end()) + 1
            header = entry[0].splitlines()[-1].removeprefix('## ')
            dias[when] = (header, title, anchor, '\n'.join(lines).strip(), start, lines)
    if not dias:
        raise ValueError("No hay meses de operaciones para importar")
    return dias


def medicion_fila(row, dias):
    fecha = fecha_iso(row["fecha"])
    if fecha not in dias:
        raise ValueError(f"Medición sin operación del {fecha}")
    _, _, _, _, start, lines = dias[fecha]
    if row["hora"] and not re.fullmatch(r"(?:[01]\d|2[0-3]):[0-5]\d(?::[0-5]\d)?", row["hora"]):
        raise ValueError(f"Hora no válida: {row['hora']}")
    if bool(row["hora"]) != bool(row["zona_horaria"]):
        raise ValueError("Una hora explícita necesita zona horaria")
    indexes = [i for i, line in enumerate(lines) if line.strip() == row["evidencia"]]
    if len(indexes) != 1:
        raise ValueError(f"Evidencia ausente o ambigua el {fecha}: {row['evidencia']}")
    if row["resultado_literal"] not in row["evidencia"] or (
            row["jeringa_literal"] and row["jeringa_literal"] not in row["evidencia"]):
        raise ValueError(f"El resultado o la jeringa no aparecen en la evidencia del {fecha}")
    values = tuple(row[name] or None for name in CAMPOS)
    identity = hashlib.sha256(json.dumps(values, ensure_ascii=False).encode()).hexdigest()[:24]
    valor, low, high, qualifier = magnitud_numerica(row["resultado_literal"], row["unidad"])
    return (*values[:10], identity, valor, low, high, qualifier, values[10], values[11],
            start + indexes[0], values[12])


def leer_indice():
    with INDICE.open(newline="") as stream:
        reader = csv.DictReader(stream, delimiter="\t")
        if tuple(reader.fieldnames or ()) != CAMPOS:
            raise ValueError("Cabecera inesperada en mediciones.tsv")
        return list(reader)


def sincronizar(nueva=None):
    lock = HERE / ".historico.lock"
    with lock.open("a") as stream:
        fcntl.flock(stream, fcntl.LOCK_EX)
        dias = leer_operaciones()
        records = leer_indice()
        if nueva:
            records.append(nueva)
        measures = [medicion_fila(row, dias) for row in records]
        # Build off to the side so a failed import leaves the last database readable.
        with tempfile.TemporaryDirectory(dir=HERE) as folder:
            temp = Path(folder) / BASE.name
            with sqlite3.connect(temp) as db:
                db.executescript((HERE / "esquema.sql").read_text())
                year = None
                plan = ROOT / "biologia/incorporaciones/README.md"
                for line_number, line in enumerate(plan.read_text().splitlines(), 1):
                    if line.startswith("## "):
                        year = int(line.rsplit(" ", 1)[-1]) if line.startswith("## Calendario de ") else None
                    if year and line.startswith("| ") and not line.startswith(("| Mes ", "| ---")):
                        cells = [part.strip() for part in line.strip("|").split("|")]
                        if len(cells) != 4:
                            raise ValueError(f"Fila del calendario sin cuatro campos: {line_number}")
                        db.execute("""INSERT INTO plan_incorporacion
                            (anio, ventana, corales, fauna, seguimiento, validada_por,
                             fecha_validacion, fuente, linea) VALUES (?,?,?,?,?,?,?,?,?)""",
                            (year, *cells, "Elite Reef Kanarias", "2026-12-30",
                             "biologia/incorporaciones/README.md", line_number))

                db.executemany("INSERT INTO operacion VALUES (?, ?, ?, ?, ?)",
                               ((day, *entry[:4]) for day, entry in dias.items()))
                db.executemany("""
                    INSERT INTO medicion (fecha, hora, zona_horaria, magnitud, muestra, momento,
                        instrumento, procedencia, resultado_literal, unidad, id, valor, minimo,
                        maximo, calificador, jeringa_literal, evidencia, linea, contexto)
                    VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
                    """, measures)
            if nueva:
                staged_index = Path(folder) / INDICE.name
                with staged_index.open("w", newline="") as target:
                    writer = csv.DictWriter(target, fieldnames=CAMPOS, delimiter="\t",
                                            lineterminator="\n")
                    writer.writeheader()
                    writer.writerows(records)
                # The verified text index remains the source if publishing the database fails.
                staged_index.replace(INDICE)
            temp.replace(BASE)
    print(f"{len(dias)} días y {len(measures)} lecturas en {BASE.relative_to(ROOT)}")



def mostrar(args):
    with sqlite3.connect(BASE.as_uri() + '?mode=ro', uri=True) as db:
        db.row_factory = sqlite3.Row
        if args.command == "plan":
            rows = db.execute("SELECT * FROM plan_incorporacion ORDER BY anio, id")
            print(json.dumps([dict(row) for row in rows], ensure_ascii=False, indent=2))
            return
        if args.command == "dia":
            row = db.execute("SELECT * FROM operacion WHERE fecha=?", (args.fecha,)).fetchone()
            if row is None:
                raise ValueError(f"Sin entrada el {args.fecha}")
            if args.json:
                print(json.dumps(dict(row), ensure_ascii=False))
            else:
                print(f"{row['fecha']} · {row['titulo']} · {row['diario']}#{row['ancla']}\n")
                print(row["texto"])
            return
        filters = {
            "fecha >= ?": args.desde, "fecha <= ?": args.hasta,
            "magnitud = ? COLLATE NOCASE": args.magnitud, "muestra = ? COLLATE NOCASE": args.muestra,
            "instrumento LIKE ?": f"%{args.instrumento}%" if args.instrumento else None,
            "unidad = ? COLLATE NOCASE": args.unidad,
            "procedencia = ? COLLATE NOCASE": args.procedencia,
            "instr(lower(titulo || char(10) || texto), lower(?)) > 0": args.texto,
        }
        active = {k: v for k, v in filters.items() if v}
        where = " WHERE " + " AND ".join(active) if active else ""
        columns = ("fecha, titulo, diario || '#' || ancla AS fuente" if args.command == "operaciones"
                   else "fecha, hora, zona_horaria, magnitud, muestra, momento, instrumento, "
                        "procedencia, resultado_literal, unidad, valor, minimo, maximo, jeringa_literal, "
                        "calificador, fuente, linea, contexto")
        table = "operacion" if args.command == "operaciones" else "historico"
        order = "fecha" if table == "operacion" else "fecha, linea, hora"
        rows = [dict(r) for r in db.execute(f"SELECT {columns} FROM {table}{where} ORDER BY {order}",
                                          tuple(active.values()))]
        if args.json:
            print(json.dumps(rows, ensure_ascii=False, indent=2))
        elif rows:
            print("\t".join(rows[0]))
            for row in rows:
                print("\t".join(str(v) if v is not None else "" for v in row.values()))
        else:
            print("Sin resultados.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("sincronizar")
    commands.add_parser("plan", help="Consulta ventanas planificadas y aprobación de la composición")
    for command in ("operaciones", "mediciones"):
        query = commands.add_parser(command)
        query.add_argument("--desde", type=fecha_iso)
        query.add_argument("--hasta", type=fecha_iso)
        query.add_argument("--json", action="store_true")
        if command == "operaciones":
            query.add_argument("--texto", help="Busca en el título y el cuerpo de cada día")
        else:
            query.set_defaults(texto=None)
        for field in ("magnitud", "muestra", "instrumento", "unidad", "procedencia"):
            if command == "mediciones":
                query.add_argument(f"--{field}")
            else:
                query.set_defaults(**{field: None})
    day = commands.add_parser("dia")
    day.add_argument("fecha", type=fecha_iso)
    day.add_argument("--json", action="store_true")
    record = commands.add_parser("registrar", help="Indexa una lectura que ya consta en el diario")
    record.add_argument("fecha", type=fecha_iso)
    record.add_argument("magnitud")
    record.add_argument("resultado_literal")
    record.add_argument("--evidencia", required=True, help="Línea completa del diario")
    record.add_argument("--procedencia", choices=("diario", "HA", "estimacion"), default="diario")
    for field in ("hora", "zona-horaria", "muestra", "momento", "instrumento", "unidad",
                  "jeringa-literal", "contexto"):
        record.add_argument(f"--{field}", default="")
    args = parser.parse_args()
    try:
        if args.command == "sincronizar":
            sincronizar()
        elif args.command == "registrar":
            sincronizar({key: getattr(args, key) for key in CAMPOS})
        else:
            if not BASE.is_file():
                raise ValueError("Falta veril.sqlite3. Ejecuta primero el subcomando sincronizar.")
            mostrar(args)
    except (OSError, ValueError, sqlite3.Error) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
