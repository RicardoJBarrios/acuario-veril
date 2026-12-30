"""Navegación por páginas y relaciones documentadas de Veril."""
import argparse
import json
import re
import unicodedata
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[3]
GRAPH = ROOT / ".tools/graphify-out/graph.json"
CHEMISTRY = "quimica/README.md"
LINK = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")


def normalize(text):
    return "".join(
        char for char in unicodedata.normalize("NFKD", text.casefold())
        if not unicodedata.combining(char)
    )


def load_index():
    files = sorted(path.relative_to(ROOT).as_posix() for path in ROOT.rglob("*.md")
                   if not path.is_symlink() and not set(path.relative_to(ROOT).parts) & {"graphify-out", "privado", ".git", ".agents", ".graphify"})
    pages = {
        file: {"title": Path(file).stem, "headings": [], "aliases": []}
        for file in files
    }
    graph = json.loads(GRAPH.read_text()) if GRAPH.is_file() else {"nodes": [], "links": []}
    graph_nodes = {node["id"]: node for node in graph["nodes"]}
    for file, page in pages.items():
        lines = (ROOT / file).read_text(encoding="utf-8").splitlines()
        title = next((line[2:].strip() for line in lines if line.startswith("# ")), None)
        page["title"] = title or page["title"]
        current_headings = {
            f"L{i}": line.lstrip("# ").strip()
            for i, line in enumerate(lines, 1) if re.match(r"^#{2,6} ", line)
        }
        page["headings"] = list(current_headings.items())
    relations = {"README.md": [("incluye", "estado-del-sistema.md")]}
    relations["README.md"].extend(
        ("incluye", file) for file in pages
        if file.count("/") == 1 and file.endswith("/README.md")
    )
    relations[CHEMISTRY] = []
    section = (ROOT / CHEMISTRY).read_text().split("## Consultar un parámetro\n", 1)[1]
    section = section.split("\n## ", 1)[0]
    for row in section.splitlines():
        cells = row.split("|")
        if len(cells) < 4:
            continue
        parameter = LINK.search(cells[1])
        method = LINK.search(cells[2])
        if not parameter or not method:
            continue
        parameter_path = "quimica/" + unquote(parameter[2])
        method_path = "quimica/" + unquote(method[2])
        for path in (parameter_path, method_path):
            if path.split("#")[0] not in pages:
                raise ValueError(f"Enlace sin página en la tabla de química: {path}")
        relations[CHEMISTRY].append(("incluye parámetro", parameter_path))
        relations.setdefault(parameter_path, []).append(("se mide con", method_path))
        pages[parameter_path]["aliases"].append(parameter[1])
        pages[method_path.split("#")[0]]["aliases"].append(method[1])
    references = {}
    for edge in graph["links"]:
        if edge.get("relation") != "references":
            continue
        source = edge.get("source_file")
        endpoints = {graph_nodes[node].get("source_file") for node in (edge["source"], edge["target"])}
        if source not in pages or source not in endpoints:
            continue
        for target in endpoints - {source}:
            if target in pages:
                references.setdefault(source, set()).add(target)
    return pages, relations, references


def describe(path, pages):
    file, _, fragment = path.partition("#")
    title = pages[file]["title"]
    return f"{title}{' · ' + fragment.replace('-', ' ') if fragment else ''} [{path}]"


def find(query, pages, limit):
    query = normalize(query.strip())
    terms = re.findall(r"\w+", query)
    matches = []
    for path, page in pages.items():
        names = [normalize(name) for name in (
            page["title"], Path(path).stem.replace("-", " "), *page["aliases"]
        )]
        ranked = [(0 if query == name else 1, None) for name in names if query in name]
        if all(term in normalize(path + " " + " ".join(names)) for term in terms):
            ranked.append((2, None))
        ranked.extend(
            (3, location) for location, label in page["headings"]
            if all(term in normalize(label) for term in terms)
        )
        if ranked:
            rank, location = min(ranked, key=lambda match: match[0])
            matches.append((rank, path, location))
    results = sorted(matches)[:limit]
    for _, path, location in results:
        print(describe(path, pages) + (f":{location}" if location else ""))
    return bool(results)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    browse = commands.add_parser("ver", help="Mostrar relaciones de una página")
    browse.add_argument("ruta", nargs="?", default="README.md")
    browse.add_argument("--referencias", action="store_true", help="Mostrar enlaces de Graphify")
    commands.add_parser("exportar", help="Exportar las páginas y relaciones como JSON")
    search = commands.add_parser("buscar", help="Localizar páginas y encabezados")
    search.add_argument("consulta")
    search.add_argument("--limite", type=int, default=8)
    args = parser.parse_args()
    pages, relations, references = load_index()
    if args.command == "exportar":
        edges = [
            {"source": source, "target": target, "relation": relation,
             "declared_in": CHEMISTRY if source != "README.md" else "README.md"}
            for source, links in relations.items() for relation, target in links
        ]
        edges.extend(
            {"source": source, "target": target, "relation": "referencia",
             "declared_in": source}
            for source, targets in sorted(references.items()) for target in sorted(targets)
        )
        print(json.dumps({"pages": pages, "edges": edges}, ensure_ascii=False))
        return 0
    if args.command == "buscar":
        if not args.consulta.strip() or args.limite < 1:
            parser.error("Indica una consulta y un límite positivo")
        return 0 if find(args.consulta, pages, args.limite) else 1
    route = args.ruta.removeprefix("new/")
    if route not in pages:
        parser.error(f"Página fuera del índice: {args.ruta}")
    print(describe(route, pages))
    for relation, target in relations.get(route, []):
        print(f"  {relation} → {describe(target, pages)}")
    if route not in relations:
        for location, label in pages[route]["headings"][:12]:
            print(f"  {location} {label}")
    if args.referencias:
        for target in sorted(references.get(route, [])):
            print(f"  referencia → {describe(target, pages)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
