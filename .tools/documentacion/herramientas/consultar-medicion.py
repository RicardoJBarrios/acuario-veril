"""Consulta las reglas de medición exportadas en el grafo de Veril."""
import argparse
import json
from pathlib import Path
import unicodedata


def normalize(text):
    return "".join(
        char for char in unicodedata.normalize("NFKD", text.casefold())
        if not unicodedata.combining(char)
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("terminos", nargs="+", help="Parámetro, método o unidad")
    parser.add_argument("--metodo", help="Filtra por el nombre del instrumento")
    parser.add_argument("--todos", action="store_true", help="Incluye los métodos auxiliares")
    args = parser.parse_args()
    graph_file = Path(__file__).resolve().parents[3] / ".tools/graphify-out" / "graph.json"
    try:
        graph = json.loads(graph_file.read_text())
    except FileNotFoundError:
        parser.exit(1, "Falta el grafo. Regénéralo con generar-grafo.py.\n")

    query = normalize(" ".join(args.terminos))
    terms = query.split()
    method = normalize(args.metodo) if args.metodo else None
    references = {}
    for node in graph["nodes"]:
        if "referencia_quimica" in node:
            reference = node["referencia_quimica"]
            references.setdefault(reference["parametro"], []).append({
                **reference,
                "fuente": f"{node['source_file']}:{node['source_location']}",
            })
    matches = []
    for node in graph["nodes"]:
        if "medicion" not in node:
            continue
        rule = node["medicion"]
        if method and not all(term in normalize(rule["metodo"]) for term in method.split()):
            continue
        searchable = normalize(" ".join(value for value in rule.values() if isinstance(value, str)))
        if all(term in searchable for term in terms):
            matches.append({
                **rule,
                "fuente": f"{node['source_file']}:{node['source_location']}",
            })
    exact = [match for match in matches if query in (
        normalize(match["parametro"]), normalize(match["parametro"]).split(" (")[0],
        normalize(match["parametro"]).partition(" (")[2].removesuffix(")"),
    )]
    if exact:
        matches = exact
        if not (args.todos or method):
            defaults = [match for match in matches if match.get("por_defecto")]
            if defaults:
                matches = defaults
    if not matches:
        parser.exit(1, "No hay reglas de medición que coincidan.\n")
    for match in matches:
        match["referencias_quimicas"] = references.get(match["parametro"], [])
        print(json.dumps(match, ensure_ascii=False))


if __name__ == "__main__":
    main()
