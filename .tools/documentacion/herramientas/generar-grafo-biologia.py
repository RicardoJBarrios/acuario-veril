"""Exporta Biología desde el grafo general de la edición y mide su navegación."""
from argparse import ArgumentParser
from collections import Counter
import json
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

import networkx as nx
from graphify.cluster import cluster
from graphify.export import to_html, to_json


ROOT = Path(__file__).resolve().parents[3]
BIO = "biologia/"
OUT = ROOT / ".tools/graphify-out" / "biologia"
INDEX = BIO + "README.md"
MARKDOWN_LINK = re.compile(r"!?(?:\[(?:[^\[\]\n]|\[[^\]\n]*\])*\])\((<[^>\n]+>|[^()\s]+)\)")
VISUAL = {".png", ".jpg", ".jpeg", ".webp", ".svg"}
LEGACY_PREFIXES = (
    "conocimiento/02_biologia/", "sistema/03_biologia/",
    "planes-y-procedimientos/proliferacion/",
)
LEGACY_SUPPORT = {
    "conocimiento/01_dimensiones/06_biologica.md",
    "sistema/01_dimensiones/06_biologia.md",
    "planes-y-procedimientos/maduracion/02_plan-equipo-limpieza.md",
    "planes-y-procedimientos/maduracion/03_plan-microfauna.md",
}
CASES = (
    ("Pez payaso desde el índice biológico",
     "conocimiento/02_biologia/README.md",
     "conocimiento/02_biologia/04_peces/05_payasos-damiselas/amphiprion.md",
     INDEX, BIO + "peces/amphiprion-ocellaris/ficha-general.md"),
    ("Zoas → unidad Corona",
     "conocimiento/02_biologia/03_cnidarios-sesiles/02_analogos-coraliformes/zoanthus.md",
     "sistema/03_biologia/04_unidades-incorporadas/liv-0013-zoa-derecho.md",
     BIO + "coraliformes/zoanthus/ficha-general.md",
     BIO + "coraliformes/zoanthus/unidad-liv-0013-zoanthus.md"),
    ("Zoas → mapa de luz",
     "conocimiento/02_biologia/03_cnidarios-sesiles/02_analogos-coraliformes/zoanthus.md",
     "planes-y-procedimientos/maduracion/mapa-de-luz.md",
     BIO + "coraliformes/zoanthus/README.md", "sistema/iluminacion/mapa-de-luz.md"),
    ("Producto Lunaqua Tisbe → grupo inoculado",
     "conocimiento/05_productos/29_lunaqua-copepodos-tisbe/lunaqua-copepodos-tisbe.md",
     "sistema/03_biologia/04_unidades-incorporadas/liv-0006-tisbe.md",
     BIO + "microfauna/copepodos/tisbe/lunaqua-copepodos-tisbe.md",
     BIO + "microfauna/copepodos/tisbe/unidad-liv-0006-tisbe.md"),
    ("Ocellaris → dieta en Veril",
     None, None, BIO + "peces/amphiprion-ocellaris/ficha-general.md",
     BIO + "alimentacion/README.md"),
    ("Ocellaris → salud de peces",
     None, None, BIO + "peces/amphiprion-ocellaris/ficha-general.md",
     "conocimiento/biologia/peces/salud/enfermedades-y-problemas.md"),
    ("Equipo de limpieza → Cerithium",
     "planes-y-procedimientos/maduracion/02_plan-equipo-limpieza.md",
     "conocimiento/02_biologia/05_invertebrados/02_caracoles-pastadores/cerithium.md",
     BIO + "invertebrados/README.md", BIO + "invertebrados/cerithium-litteratum/ficha-general.md"),
    ("Life Bio Fil → referencias del ciclado",
     "conocimiento/05_productos/28_aquaforest-life-bio-fil/aquaforest-life-bio-fil.md",
     "planes-y-procedimientos/ciclado/README.md",
     BIO + "microfauna/bacteriana/aquaforest-life-bio-fil.md",
     "quimica/nutrientes-y-ciclo-del-nitrogeno/ciclado/ciclado.md"),
)


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def page_projection(graph):
    """Una relación entre secciones cuenta como un salto entre sus documentos."""
    docs = {n["id"]: n.get("source_file") for n in graph["nodes"]}
    pages = {n["source_file"] for n in graph["nodes"] if n.get("node_kind") == "page"}
    result = nx.DiGraph()
    result.add_nodes_from(pages)
    for edge in graph["links"]:
        a, b = docs.get(edge["source"]), docs.get(edge["target"])
        if a != b and a in pages and b in pages:
            result.add_edge(a, b)
    return result


def metadata(label, file, kind, line=1):
    return {
        "label": label, "norm_label": label.casefold(), "node_kind": kind,
        "source_file": file, "source_location": f"L{line}",
        "file_type": ("image" if kind == "image" else "concept"),
    }


def evidence(graph, a, b, relation, file, line):
    # A DiGraph stores one directed edge per pair. Keep the more specific link.
    prior = graph.get_edge_data(a, b, {})
    prior_relation = prior.get("relation")
    if prior_relation == "consulta_contexto" and relation == "ubicacion_registrada":
        pass
    elif prior_relation not in {None, "references", "includes"}:
        return
    graph.add_edge(a, b, relation=relation, confidence="EXTRACTED", confidence_score=1.0,
                   weight=1.0, source_file=file, source_location=f"L{line}")


def local_links(file, content):
    path = ROOT / file
    for line, text in enumerate(content.splitlines(), 1):
        for m in MARKDOWN_LINK.finditer(text):
            parsed = urlsplit(m[1].strip("<>"))
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            target = (path.parent / unquote(parsed.path)).resolve()
            if target.is_relative_to(ROOT) and target.is_file():
                yield line, target.relative_to(ROOT).as_posix(), m[0].startswith("!"), unquote(parsed.fragment)


def register_proposal(graph, pages, plan, line, window, target, entry, criterion, zone=None, year="2027"):
    file = Path(target).with_name("ficha-general.md").as_posix()
    label = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", entry).replace("*", "")
    label = re.sub(r"<a [^>]+></a>", "", label)
    node = f"propuesta:{pages[file]}"
    additional_option = entry.strip().startswith("Opción")
    approval = ({"composicion": "opción posterior", "opcional": True}
                if additional_option else
                {"composicion": "validada", "opcional": "opcional" in entry.lower(),
                 "validada_por": "Elite Reef Kanarias", "fecha_validacion": "2026-12-30"})
    graph.add_node(node, **metadata(f"{label} · {window} · {year}", plan, "concept", line),
                   ventana=window, año=year, criterio=criterion,
                   estado="propuesto" if additional_option else "planificado", **approval)
    evidence(graph, pages[file], node, "tiene_propuesta", plan, line)
    evidence(graph, pages[plan], node, "programa_propuesta", plan, line)
    if zone:
        evidence(graph, node, pages[zone], "ubicacion_propuesta", plan, line)


def make_graph(raw):
    pages = {n["source_file"]: n["id"] for n in raw["nodes"] if n.get("node_kind") == "page"}
    docs = {p.relative_to(ROOT).as_posix(): p.read_text(encoding="utf-8")
            for p in sorted((ROOT / "biologia").rglob("*.md"))}
    if set(docs) - pages.keys():
        raise ValueError(f"El grafo general está desactualizado: {sorted(set(docs) - pages.keys())}")
    links = {file: list(local_links(file, content)) for file, content in docs.items()}
    adjacent = {dest for items in links.values() for _, dest, _, _ in items
                if dest in pages and not dest.startswith(BIO)}
    graph = nx.DiGraph()
    context_ids = {pages[f] for f in adjacent}
    for node in raw["nodes"]:
        if node["source_file"] in docs or node["id"] in context_ids:
            attrs = {k: v for k, v in node.items() if k != "id"}
            if node["source_file"] in adjacent:
                attrs["contexto"] = True
            graph.add_node(node["id"], **attrs)
    for edge in raw["links"]:
        a, b = edge["source"], edge["target"]
        if a in graph and b in graph:
            graph.add_edge(a, b, **{k: v for k, v in edge.items() if k not in {"source", "target"}})

    # Rebuild link routes from actual relative Markdown paths, resolving common
    # filenames like README.md in their own folder.
    for file, items in links.items():
        for line, target, is_image, fragment in items:
            if is_image and Path(target).suffix.lower() in VISUAL:
                asset_id = f"imagen:{target}"
                if asset_id not in graph:
                    graph.add_node(asset_id, **metadata(Path(target).name, target, "image"))
                evidence(graph, pages[file], asset_id, "tiene_imagen", file, line)
                if file.startswith(BIO + "peces/") and Path(target).name.startswith("referencia-"):
                    graph.edges[pages[file], asset_id]["clase_imagen"] = "catálogo"
                continue
            if target not in pages or pages[target] not in graph:
                continue
            directory = Path(file).parent
            parent = Path(target).parent
            relation = "references"
            if target in adjacent:
                relation = "consulta_contexto"
            elif Path(file).name == "README.md" and parent.is_relative_to(directory) and target != file:
                relation = "incluye"
            if Path(target).name == "ficha-general.md" and Path(file).name == "README.md" and parent == directory:
                relation = "tiene_ficha"
            elif (Path(file).name.startswith("lunaqua-") and Path(target).name.startswith("unidad-liv-")):
                relation = "inoculado_como"
            elif Path(target).name.startswith("unidad-liv-") and parent == directory:
                relation = "tiene_unidad_biologica"
            evidence(graph, pages[file], pages[target], relation, file, line)
            if fragment:
                graph.edges[pages[file], pages[target]].setdefault("ancla", fragment)

    # Distinguish units in the same folder from product units elsewhere.
    for file, items in links.items():
        if not file.endswith("/ficha-general.md"):
            continue
        folder = Path(file).parent
        index = (folder / "README.md").as_posix()
        for line, target, _, _ in links[index]:
            if Path(target).parent == folder and Path(target).name.startswith("unidad-liv-"):
                evidence(graph, pages[file], pages[target], "tiene_unidad_biologica", index, line)
            if Path(target).parent == folder and Path(target).name.startswith("lunaqua-") and not target.endswith("-unidad.md"):
                evidence(graph, pages[file], pages[target], "cultivo_comercial", index, line)
    plan = BIO + "incorporaciones/README.md"
    calendar = False
    for i, line in enumerate(docs[plan].splitlines(), 1):
        if line.startswith("## "):
            calendar = line in {"## Calendario de 2027", "## Calendario de 2028"}
            year = line.rsplit(" ", 1)[-1]
        if not calendar or not line.startswith("| ") or line.startswith(("| Mes ", "| ---")):
            continue
        row = [part.strip() for part in line.strip("|").split("|")]
        if len(row) != 4:
            raise ValueError(f"Fila del calendario sin cuatro campos: {plan}:L{i}")
        window, corals, fauna, criterion = row
        for coral in corals.split("<br>"):
            targets = [target for _, target, _, _ in local_links(plan, coral)]
            if not targets:
                continue
            if len(targets) != 2 or not targets[0].startswith("sistema/hardscape/zonas/"):
                raise ValueError(f"Coral o zona sin identificar: {plan}:L{i}")
            zone, target = targets
            register_proposal(graph, pages, plan, i, window, target, coral, criterion, zone, year)
        for animal in fauna.split("<br>"):
            targets = [target for _, target, _, _ in local_links(plan, animal)]
            if len(targets) > 1:
                raise ValueError(f"Hay varias fichas para una entrada de fauna: {plan}:L{i}")
            if targets:
                register_proposal(graph, pages, plan, i, window, targets[0], animal, criterion, year=year)
    # This occurrence is explicitly recorded as an existing garden, not a plan.
    zoas = BIO + "coraliformes/zoanthus/ficha-general.md"
    line = next(i for i, l in enumerate(docs[zoas].splitlines(), 1) if "El jardín está en Z01" in l)
    garden_zone = next(target for link_line, target, _, _ in links[zoas]
                       if link_line == line and target.startswith("sistema/hardscape/zonas/"))
    evidence(graph, pages[zoas], pages[garden_zone], "ubicacion_registrada", zoas, line)
    return graph, docs, adjacent


def hops(graph, a, b):
    try:
        return nx.shortest_path_length(graph, a, b)
    except nx.NodeNotFound:
        return "falta un extremo"
    except nx.NetworkXNoPath:
        return "sin ruta"


def export_audit(old, raw, graph, docs, adjacent, new_json, summary):
    source_map = read_json(ROOT / ".tools/documentacion/migracion/origen.json")
    integrated = read_json(ROOT / ".tools/documentacion/migracion/origenes-integrados.json")
    sources = {source_map[file] for file in docs if file in source_map}
    sources.update(file for file, entry in integrated.items() if entry.get("documento") in docs)
    old_p = page_projection(old)
    new_p = page_projection(new_json)
    raw_p = page_projection(raw)
    old_scope = {file for file in old_p if file.startswith(LEGACY_PREFIXES) or file in LEGACY_SUPPORT or file in sources}
    legacy_nodes = [n for n in old["nodes"] if n["source_file"] in old_scope]
    legacy_ids = {n["id"] for n in legacy_nodes}
    legacy_edges = sum(e["source"] in legacy_ids and e["target"] in legacy_ids for e in old["links"])
    reached = nx.descendants(new_p, INDEX) | {INDEX}
    disconnected = sorted(set(docs) - reached)
    # These are titles of legacy docs which are not covered by an editorial origin,
    # useful to distinguish absent material from already migrated sources.
    remaining = sorted(set(old_scope) - sources)
    relations = Counter(e.get("relation") for _, _, e in graph.edges(data=True))
    pictured = {graph.nodes[a]["source_file"] for a, _, edge in graph.edges(data=True)
                if edge.get("relation") == "tiene_imagen"}
    biological_cards = {file for file in docs if file.endswith("/ficha-general.md")
                        or Path(file).name.startswith("unidad-liv-")}
    relevant_types = set(relations) - {"contains", "references"}
    results = [{"consulta": title, "antiguo": hops(old_p, a, b) if a and b else None, "edicion_general": hops(raw_p, c, d),
                "biologia": hops(new_p, c, d)} for title, a, b, c, d in CASES]
    payload = {
        "actual": summary, "antiguo_alcance_biologico": {
            "documentos": len(old_scope), "nodos": len(legacy_nodes), "aristas_internas": legacy_edges,
        },
        "cobertura": {
            "origenes_antiguos_registrados": len(old_scope & sources),
            "antiguos_sin_correspondencia_registrada": remaining,
            "actuales_fuera_de_la_navegacion_desde_indice": disconnected,
            "fichas_biologicas_con_imagen": len(biological_cards & pictured),
            "fichas_biologicas_sin_imagen": sorted(biological_cards - pictured),
        },
        "rutas": results,
        "relaciones": dict(sorted(relations.items())),
        "tipos_editoriales": sorted(relevant_types),
    }
    (OUT / "comparacion.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n")
    return payload


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--antiguo", type=Path, default=ROOT / "privado/archivo-raiz-veril/graphify-out/graph.json")
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    raw = read_json(ROOT / ".tools/graphify-out/graph.json")
    old = read_json(args.antiguo)
    graph, docs, adjacent = make_graph(raw)
    communities = cluster(graph)
    labels = {key: graph.nodes[max(members, key=graph.degree)]["label"]
              for key, members in communities.items()}
    path = OUT / "graph.json"
    if not to_json(graph, communities, str(path), force=True, community_labels=labels):
        raise SystemExit("Graphify no escribió graph.json")
    if not to_html(graph, communities, str(OUT / "graph.html"), community_labels=labels):
        raise SystemExit("Graphify no escribió graph.html")
    summary = dict(documentos=len(docs), documentos_contexto=len(adjacent),
                   nodos=graph.number_of_nodes(), aristas=graph.number_of_edges(),
                   imagenes=sum(n.get("node_kind") == "image" for _, n in graph.nodes(data=True)))
    audit = export_audit(old, raw, graph, docs, adjacent, read_json(path), summary)
    print(json.dumps({k: v for k, v in audit.items() if k != "cobertura"}, ensure_ascii=False))


if __name__ == "__main__":
    main()
