"""Genera el grafo estructural del prototipo con el Python de Graphify."""
from pathlib import Path
import json
import os
import re
import subprocess
import sys
from urllib.parse import unquote

from graphify.analyze import god_nodes, suggest_questions, surprising_connections
from graphify.build import build_from_json
from graphify.cluster import cluster, score_all
from graphify.export import to_json
from graphify.extractors.markdown import extract_markdown
from graphify.report import generate

root = Path(__file__).resolve().parents[3]
os.chdir(root)
subprocess.run([sys.executable, str(Path(__file__).with_name("localizar-enlaces.py")), "--comprobar"], check=True)
out = Path(".tools/graphify-out")
out.mkdir(exist_ok=True)
files = sorted(p for p in Path(".").rglob("*.md") if not set(p.parts) & {"graphify-out", "privado", ".git", ".agents", ".graphify"})
def section_titles(path):
    return re.findall(r"^## (.+)$", path.read_text(), re.M)


product_template = section_titles(Path(".tools/documentacion/plantillas/producto.md"))
unit_template = section_titles(Path(".tools/documentacion/plantillas/unidad.md"))
for path in files:
    if path.parts[:2] == (".tools", "documentacion"):
        continue
    headings = section_titles(path)
    if re.search(r"-unidad(?:-.+)?$", path.stem) and headings != unit_template:
        raise SystemExit(f"Ficha de unidad fuera de plantilla: {path}")
    if path.parts[0] == "quimica" and "Unidades adquiridas" in headings:
        unit = path.with_name(path.stem + "-unidad.md")
        if not unit.is_file() or f"]({unit.name})" not in path.read_text() or f"]({path.name})" not in unit.read_text():
            raise SystemExit(f"Falta la conexión entre producto y unidad: {path}")
    if "Unidades adquiridas" in headings and headings != product_template:
        raise SystemExit(f"Ficha de producto fuera de plantilla: {path}")

nodes, edges = [], []
for path in files:
    extracted = extract_markdown(path)
    nodes.extend(extracted["nodes"])
    edges.extend(extracted["edges"])

pages = {node["source_file"]: node for node in nodes if node.get("node_kind") == "page"}
titles = {
    file: next((line[2:] for line in Path(file).read_text().splitlines() if line.startswith("# ")),
               page["label"])
    for file, page in pages.items()
}
title_nodes = {
    node["id"]: pages[node["source_file"]]["id"]
    for node in nodes if node.get("node_kind") == "heading"
    and node.get("source_location") == "L1" and node["label"] == titles[node["source_file"]]
}
nodes = [node for node in nodes if node["id"] not in title_nodes]
ids = {node["id"] for node in nodes}
for edge in edges:
    for side in ("source", "target"):
        edge[side] = title_nodes.get(edge[side], edge[side])
edges = [edge for edge in edges if edge["source"] in ids and edge["target"] in ids
         and edge["source"] != edge["target"]]
typed = {}
measurement_rules = {}
measurement_defaults = {}
chemical_references = {}


def connect(source, target, relation, location):
    target = target.split("#", 1)[0]
    key = pages[source]["id"], pages[target]["id"]
    typed[key] = dict(source=key[0], target=key[1], relation=relation, confidence="EXTRACTED",
                      confidence_score=1.0, weight=1.0, source_file=source, source_location=location)


index_targets = {"estado-del-sistema.md", ".tools/documentacion/README.md", *(
    file for file in pages if file.count("/") == 1 and file.endswith("/README.md")
)}
for i, line in enumerate(Path("README.md").read_text().splitlines(), 1):
    for target in re.findall(r"\[[^\]]+\]\(([^)#]+)(?:#[^)]*)?\)", line):
        if target in index_targets:
            connect("README.md", target, "incluye", f"L{i}")
            index_targets.remove(target)
chemistry_path = "quimica/README.md"
chemistry = Path(chemistry_path).read_text()
areas = {}
for i, line in enumerate(chemistry.splitlines(), 1):
    for target in re.findall(r"\[[^\]]+\]\(([^)#]+/README\.md)\)", line):
        area = f"quimica/{target}"
        if area not in pages or Path(area).parent.parent != Path("quimica"):
            continue
        if "## Parámetros de esta área" in Path(area).read_text():
            areas[Path(area).parent] = area
        connect(chemistry_path, area, "incluye", f"L{i}")
parameter_template = section_titles(Path(".tools/documentacion/quimica/plantillas/parametro.md"))
for folder, area in areas.items():
    in_parameters = False
    for i, line in enumerate(Path(area).read_text().splitlines(), 1):
        if line.startswith("## "):
            in_parameters = line == "## Parámetros de esta área"
        if not in_parameters or not line.startswith("|"):
            continue
        cells = line.split("|")
        parameter_link = re.search(r"\[[^\]]+\]\(([^)]+)\)", cells[1])
        if not parameter_link:
            continue
        parameter = (folder / unquote(parameter_link[1])).as_posix()
        headings = section_titles(Path(parameter))
        if [h for h in headings if h in parameter_template] != parameter_template:
            raise SystemExit(f"Parámetro fuera de plantilla: {parameter}")
        connect(area, parameter, "incluye", f"L{i}")
        for href in re.findall(r"\[[^\]]+\]\(([^)]+)\)", cells[2]):
            method = (folder / unquote(href.split("#")[0])).as_posix()
            if method != parameter:
                connect(parameter, method, "se_mide_con", f"L{i}")
                typed[(pages[parameter]["id"], pages[method]["id"])]["source_file"] = area

# Cada fila declara la escala, la regla y sus condiciones para un método.
for file, page in pages.items():
    if not file.startswith("quimica/"):
        continue
    lines = Path(file).read_text().splitlines()
    heading = "### Unidad y conversión"
    if heading not in lines:
        continue
    first_row = lines.index(heading) + 4
    for index in range(first_row, len(lines)):
        row = lines[index]
        if not row.startswith("|"):
            break
        method, use, input_unit, output_unit, rule, condition, scale, accuracy = (
            cell.strip() for cell in row.strip("|").split("|")
        )
        location = f"L{index + 1}"
        link = re.fullmatch(r"\[([^\]]+)\]\(([^)]+)\)", method)
        if link:
            target = os.path.normpath(Path(file).parent / unquote(link[2]))
            if target not in pages:
                raise SystemExit(f"Método sin ficha en {file}:{location}: {target}")
            method_name = link[1]
        elif method == "Sin ficha de instrumento":
            target = None
            method_name = method
        else:
            raise SystemExit(f"Método sin enlace en {file}:{location}")
        rule_id = f"{page['id']}_medicion_{index - first_row + 1}"
        is_default = use == "Principal"
        if is_default:
            if target is None or page["id"] in measurement_defaults:
                raise SystemExit(f"Debe haber un solo instrumento principal con ficha en {file}:{location}")
            measurement_defaults[page["id"]] = {
                "metodo": method_name, "ficha": target, "regla": rule_id,
            }
        label = f"{titles[file]} · {method_name} · {input_unit} → {output_unit} · {rule}"
        if is_default:
            label += " · instrumento por defecto"
        nodes.append(dict(id=rule_id, label=label, norm_label=label.casefold(),
                          node_kind="concept", source_file=file, source_location=location))
        measurement_rules[rule_id] = dict(
            parametro=titles[file], metodo=method_name, uso=use,
            unidad_lectura=input_unit, unidad_destino=output_unit,
            regla=rule, condicion=condition, por_defecto=is_default,
            escala_y_resolucion=scale, exactitud_o_limitacion=accuracy
        )
        metadata = dict(confidence="EXTRACTED", confidence_score=1.0, weight=1.0,
                        source_file=file, source_location=location)
        typed[(page["id"], rule_id)] = dict(
            source=page["id"], target=rule_id, relation="regla_de_medicion", **metadata
        )
        if target and target != file:
            typed[(rule_id, pages[target]["id"])] = dict(
                source=rule_id, target=pages[target]["id"], relation="definida_por", **metadata
            )
            if (page["id"], pages[target]["id"]) not in typed:
                connect(file, target, "se_mide_con", location)

# Las correspondencias pertenecen a la ficha del refractómetro y se indexan
# directamente desde su tabla para evitar una segunda copia editorial.
scale_file = "quimica/condiciones-del-agua/salinidad/dd-atc-natural-sea-water-refractometer/dd-atc-natural-sea-water-refractometer.md"
parameter_file = "quimica/condiciones-del-agua/salinidad/salinidad.md"
scale_lines = Path(scale_file).read_text().splitlines()
scale_heading = "### Tabla de equivalencias de la escala D-D"
start = scale_lines.index(scale_heading)
table_start = next(i for i in range(start, len(scale_lines)) if scale_lines[i].startswith("| Salinidad (ppt) |"))
for index in range(table_start + 2, len(scale_lines)):
    row = scale_lines[index]
    if not row.startswith("|"):
        break
    ppt, sg = (cell.strip() for cell in row.strip("|").split("|"))
    rule_id = f"{pages[scale_file]['id']}_equivalencia_{index + 1}"
    location = f"L{index + 1}"
    label = f"Salinidad · D-D AQPR001 · {ppt} ppt ≈ SG {sg} · 20/20 °C"
    nodes.append(dict(id=rule_id, label=label, norm_label=label.casefold(),
                      node_kind="concept", source_file=scale_file, source_location=location))
    measurement_rules[rule_id] = dict(
        parametro="Salinidad", metodo="D-D ATC Natural Sea Water Refractometer",
        uso="Equivalencia de escala", unidad_lectura=f"{ppt} ppt",
        unidad_destino="SG 20/20", regla=f"{ppt} ppt ≈ {sg} SG",
        condicion="Misma marca en la escala marina D-D a 20/20 °C.",
        por_defecto=False, escala_y_resolucion="30–40 ppt",
        exactitud_o_limitacion="Interpolación gráfica aproximada; 35 ppt especificado por el manual."
    )
    metadata = dict(confidence="EXTRACTED", confidence_score=1.0, weight=1.0,
                    source_file=scale_file, source_location=location)
    typed[(pages[parameter_file]["id"], rule_id)] = dict(
        source=pages[parameter_file]["id"], target=rule_id,
        relation="regla_de_medicion", **metadata
    )
    typed[(rule_id, pages[scale_file]["id"])] = dict(
        source=rule_id, target=pages[scale_file]["id"], relation="definida_por", **metadata
    )

# Índice inverso extraído de la tabla SG → ppt del mismo instrumento.
inverse_heading = "### Equivalencias de SG a ppt"
inverse_start = scale_lines.index(inverse_heading)
inverse_table = next(i for i in range(inverse_start, len(scale_lines))
                     if scale_lines[i].startswith("| SG 20/20 |"))
for index in range(inverse_table + 2, len(scale_lines)):
    row = scale_lines[index]
    if not row.startswith("|"):
        break
    sg, ppt = (cell.strip() for cell in row.strip("|").split("|"))
    rule_id = f"{pages[scale_file]['id']}_sg_ppt_{index + 1}"
    location = f"L{index + 1}"
    label = f"Salinidad · D-D AQPR001 · SG {sg} ≈ {ppt} ppt · 20/20 °C"
    nodes.append(dict(id=rule_id, label=label, norm_label=label.casefold(),
                      node_kind="concept", source_file=scale_file, source_location=location))
    measurement_rules[rule_id] = dict(
        parametro="Salinidad", metodo="D-D ATC Natural Sea Water Refractometer",
        uso="Equivalencia de escala", unidad_lectura=f"SG {sg} 20/20",
        unidad_destino="ppt", regla=f"SG {sg} ≈ {ppt} ppt",
        condicion="Misma posición en la escala marina D-D a 20/20 °C.",
        por_defecto=False, escala_y_resolucion="SG 1,0230–1,0300",
        exactitud_o_limitacion="Estimación aproximada por interpolación gráfica."
    )
    metadata = dict(confidence="EXTRACTED", confidence_score=1.0, weight=1.0,
                    source_file=scale_file, source_location=location)
    typed[(pages[parameter_file]["id"], rule_id)] = dict(
        source=pages[parameter_file]["id"], target=rule_id,
        relation="regla_de_medicion", **metadata
    )
    typed[(rule_id, pages[scale_file]["id"])] = dict(
        source=rule_id, target=pages[scale_file]["id"],
        relation="definida_por", **metadata
    )

reference_file = "quimica/referencias-quimicas.md"
reference_page = pages[reference_file]["id"]
reference_count = {}
in_reference_table = False
for index, line in enumerate(Path(reference_file).read_text().splitlines(), 1):
    if line.startswith("| Parámetro | Estado | Mínimo | Máximo | Unidad |"):
        in_reference_table = True
        continue
    if not in_reference_table:
        continue
    if not line.startswith("|"):
        break
    if line.startswith("| ---"):
        continue
    parameter, state, minimum, maximum, unit, application = (
        cell.strip() for cell in line.strip("|").split("|")
    )
    link = re.fullmatch(r"\[([^\]]+)\]\(([^)]+)\)", parameter)
    if not link:
        raise SystemExit(f"Referencia sin ficha en {reference_file}:L{index}")
    path = (Path(reference_file).parent / unquote(link[2])).as_posix()
    parameter_id = pages[path]["id"]
    reference_count[parameter_id] = reference_count.get(parameter_id, 0) + 1
    rule_id = f"{parameter_id}_referencia_{reference_count[parameter_id]}"
    bounds = [None if value == "—" else float(value.replace(",", "."))
              for value in (minimum, maximum)]
    if None not in bounds and bounds[0] > bounds[1]:
        raise SystemExit(f"Intervalo invertido en {reference_file}:L{index}")
    value = minimum if minimum == maximum else f"{minimum}–{maximum}"
    label = f"{titles[path]} · {state}"
    if value != "—":
        label += f" · {value} {unit}"
    nodes.append(dict(id=rule_id, label=label, norm_label=label.casefold(),
                      node_kind="concept", source_file=reference_file, source_location=f"L{index}"))
    chemical_references[rule_id] = dict(
        parametro=titles[path], estado=state, minimo=bounds[0], maximo=bounds[1],
        unidad=None if unit == "—" else unit, aplicacion=application,
    )
    for source, target, relation in (
        (parameter_id, rule_id, "tiene_referencia_quimica"),
        (rule_id, reference_page, "definida_por"),
    ):
        typed[(source, target)] = dict(
            source=source, target=target, relation=relation, confidence="EXTRACTED",
            confidence_score=1.0, weight=1.0, source_file=reference_file, source_location=f"L{index}",
        )

# Cada capacidad nominal se extrae de la ficha de los utensilios, única fuente
# de la tabla y de la calculadora de combinaciones.
measures_file = "quimica/medicion/cazos-y-cucharas-medidoras/cazos-y-cucharas-medidoras-unidad.md"
measure_page = pages[measures_file]["id"]
for index, line in enumerate(Path(measures_file).read_text().splitlines(), 1):
    match = re.fullmatch(r"\| ([\d,]+) mL \| ([\d,]+) \|", line)
    if not match:
        continue
    if match[1] != match[2]:
        raise SystemExit(f"Capacidad inconsistente en {measures_file}:L{index}")
    measure_id = f"{measure_page}_capacidad_{index}"
    label = f"Cazo o cuchara medidora · {match[1]} mL · capacidad nominal"
    nodes.append(dict(id=measure_id, label=label, norm_label=label.casefold(),
                      node_kind="concept", source_file=measures_file, source_location=f"L{index}"))
    typed[(measure_page, measure_id)] = dict(
        source=measure_page, target=measure_id, relation="tiene_capacidad",
        confidence="EXTRACTED", confidence_score=1.0, weight=1.0,
        source_file=measures_file, source_location=f"L{index}",
    )

for file in pages:
    if not file.endswith("-unidad.md"):
        continue
    product = file.removesuffix("-unidad.md") + ".md"
    if product in pages:
        location = next(
            (f"L{i}" for i, line in enumerate(Path(product).read_text().splitlines(), 1)
             if file.rsplit("/", 1)[-1] in line),
            None,
        )
        if location:
            connect(product, file, "tiene_unidad", location)

# Each anchored row in these lists is an evaluation, not an incorporation.
taxon_lists = (
    "biologia/macroalgas-y-coralinas.md",
    "biologia/coraliformes/alternativas.md",
    "biologia/peces/alternativas.md",
    "biologia/invertebrados/alternativas.md",
)
for file in taxon_lists:
    for index, line in enumerate(Path(file).read_text().splitlines(), 1):
        match = re.match(r'^\| <a id="([^"]+)"></a>(.+?) \| (.+?) \| (.+?) \|$', line)
        if not match:
            continue
        anchor, taxon, status, reason = match.groups()
        if anchor.startswith("alternativa-"):
            continue
        label = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", taxon).replace("*", "")
        node_id = f"{pages[file]['id']}_{anchor}"
        nodes.append(dict(id=node_id, label=label, norm_label=label.casefold(),
                          node_kind="concept", source_file=file, source_location=f"L{index}",
                          evaluacion_previa=status, criterio=reason))
        source = pages[file]["id"]
        typed[(source, node_id)] = dict(
            source=source, target=node_id, relation="evalua_alternativa",
            confidence="EXTRACTED", confidence_score=1.0, weight=1.0,
            source_file=file, source_location=f"L{index}",
        )
        link = re.fullmatch(r"\[[^\]]+\]\(([^)]+)\)", taxon)
        if link:
            target = (Path(file).parent / unquote(link[1])).resolve().relative_to(root).as_posix()
            typed[(node_id, pages[target]["id"])] = dict(
                source=node_id, target=pages[target]["id"], relation="consulta_ficha",
                confidence="EXTRACTED", confidence_score=1.0, weight=1.0,
                source_file=file, source_location=f"L{index}",
            )

# Direct alternatives recorded in the comparison table.
comparison = "biologia/coraliformes/alternativas.md"
for index, line in enumerate(Path(comparison).read_text().splitlines(), 1):
    if not line.startswith('| <a id="alternativa-'):
        continue
    fields = [cell.strip() for cell in line.strip("|").split("|")]
    selected = re.search(r"\]\(([^)]+)\)", fields[0])[1]
    alternative = re.search(r"\]\(([^)]+)\)", fields[1])[1]
    origin = (Path(comparison).parent / selected).resolve().relative_to(root).as_posix()
    target = (Path(comparison).parent / alternative).resolve().relative_to(root).as_posix()
    connect(origin, target, "alternativa_considerada", f"L{index}")
    typed[(pages[origin]["id"], pages[target]["id"])].update(
        source_file=comparison, motivo=fields[2], criterio_revision=fields[3],
        estado="reserva")

# Relations declared by the species guide, with the destination heading retained.
routes = {
    "Dieta en Veril": "dieta_aplicada",
    "Alimento previsto": "alimento_previsto",
    "Salud de peces": "guia_sanitaria",
    "Cuarentena y hospital": "protocolo_de_cuarentena",
}
for source in pages:
    if not source.startswith("biologia/peces/") or not source.endswith("/ficha-general.md"):
        continue
    for i, line in enumerate(Path(source).read_text().splitlines(), 1):
        for label, href in re.findall(r"\[([^]]+)\]\(([^ )]+)\)", line):
            if label not in routes:
                continue
            path, _, fragment = href.partition("#")
            target = (root / Path(source).parent / unquote(path)).resolve().relative_to(root).as_posix()
            connect(source, target, routes[label], f"L{i}")
            if fragment:
                typed[(pages[source]["id"], pages[target]["id"])]["ancla"] = unquote(fragment)

# Documentary dates are shared identifiers for graph and historical queries.
operation_dates = {}
for path in files:
    month = re.fullmatch(r"operaciones/(\d{4})/(\d{2})\.md", path.as_posix())
    if not month:
        continue
    text = path.read_text()
    for entry in re.finditer(r'^<a id="dia-(\d{2})"></a>\n## ', text, re.M):
        location = f"L{text.count(chr(10), 0, entry.start()) + 2}"
        operation_dates[(str(path), location)] = f"{month[1]}-{month[2]}-{entry[1]}"

heading_counts = {}
for node in nodes:
    if node.get("node_kind") == "heading":
        heading_counts[node["label"]] = heading_counts.get(node["label"], 0) + 1

for node in nodes:
    date = operation_dates.get((node["source_file"], node.get("source_location")))
    if date and node.get("node_kind") == "heading":
        node["fecha"] = date
        node["historial"] = {
            "base": ".tools/historico/veril.sqlite3",
            "consulta": f"python3 .tools/historico/historico.py dia {date}",
        }
        node["label"] = f"{date} · {node['label'].split(' · ', 1)[-1]}"
        node["norm_label"] = node["label"].casefold()
    elif node.get("node_kind") == "heading" and heading_counts[node["label"]] > 1:
        title = titles.get(node["source_file"], Path(node["source_file"]).stem)
        node["encabezado"] = node["label"]
        node["label"] = f"{node['label']} · {title}"
        node["norm_label"] = node["label"].casefold()
    node["_origin"] = "semantic"
edges = [edge for edge in edges if (edge["source"], edge["target"]) not in typed]
edges.extend(typed.values())
for edge in edges:
    edge["_origin"] = "semantic"
graph = build_from_json({"nodes": nodes, "edges": edges}, root=str(root), directed=True)
for path, page in pages.items():
    label = titles[path]
    if Path(path).name == "README.md" and list(titles.values()).count(label) > 1:
        label += " · índice"
    graph.nodes[page["id"]]["label"] = label
    graph.nodes[page["id"]]["norm_label"] = label.casefold()
communities = cluster(graph)
labels = {
    key: graph.nodes[max(members, key=graph.degree)]["label"]
    for key, members in communities.items()
}
if not to_json(graph, communities, str(out / "graph.json"), force=True, community_labels=labels):
    raise SystemExit("Graphify no escribió el grafo")
graph_file = out / "graph.json"
exported_graph = json.loads(graph_file.read_text())
for node in exported_graph["nodes"]:
    if node["id"] in measurement_rules:
        node["medicion"] = measurement_rules[node["id"]]
    if node["id"] in chemical_references:
        node["referencia_quimica"] = chemical_references[node["id"]]
    if node["id"] in measurement_defaults:
        node["instrumento_por_defecto"] = measurement_defaults[node["id"]]
graph_file.write_text(json.dumps(exported_graph, ensure_ascii=False, indent=2) + "\n")

report = generate(graph, communities, score_all(graph, communities), labels, god_nodes(graph),
                  surprising_connections(graph, communities),
                  {"total_files": len(files), "total_words": sum(len(p.read_text().split()) for p in files)},
                  {"input": 0, "output": 0}, str(root), suggest_questions(graph, communities, labels))
(out / "GRAPH_REPORT.md").write_text(report)
(out / ".graphify_root").write_text(str(root))
print(json.dumps(dict(documents=len(files), nodes=graph.number_of_nodes(),
                      edges=graph.number_of_edges(), typed=len(typed))))
