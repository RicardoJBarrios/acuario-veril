"""Comprueba que los enlaces locales de Markdown se resuelven dentro de la raíz."""
import argparse
import json
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[3]
DESTINATION = r"(<[^>\n]+>|(?:[^\s()]+|\([^()\n]*\))+)"
LINK = re.compile(
    r'(\]\(\s*)' + DESTINATION
    + r'|(^ {0,3}\[(?!\^)[^\]\n]+\]:[ \t]*)' + DESTINATION
    + r'|(<[^>\n]*?\b(?:src|href|poster)\s*=\s*["\'])([^"\'\n]+)',
    re.M | re.I,
)
FENCE = re.compile(r"^\s{0,3}(`{3,}|~{3,})(.*)$")
SCHEME = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*:")


def markdown_files():
    return sorted(p for p in ROOT.rglob("*.md") if not set(p.relative_to(ROOT).parts) & {"graphify-out", "privado", ".git", ".agents", ".graphify"})


def edit_links(text, replace):
    result = []
    fence = None
    for line in text.splitlines(keepends=True):
        marker = FENCE.match(line)
        if marker and fence is None:
            fence = marker[1]
        elif marker and marker[1].startswith(fence or "\0") and not marker[2].strip():
            fence = None
        elif fence is None:
            line = LINK.sub(replace, line)
        result.append(line)
    return "".join(result)


def split_match(match):
    for i in (1, 3, 5):
        if match[i] is not None:
            return match[i], match[i + 1]
    raise ValueError("Enlace sin destino")


def local_path(raw, base):
    raw = raw.strip("<>")
    if raw.startswith("//"):
        return None
    if SCHEME.match(raw) and not raw.lower().startswith("file:"):
        return None
    url = urlsplit(raw)
    if not url.path:
        return None
    return (base / unquote(url.path)).resolve(), url.query, url.fragment


def check_provenance(anchors, issues):
    migration = ROOT / ".tools/documentacion/migracion"
    for name in ("origen.json", "origenes-integrados.json"):
        manifest = migration / name
        for origin, entry in json.loads(manifest.read_text()).items():
            path = entry["documento"] if name == "origenes-integrados.json" else origin
            fragment = entry.get("ancla") if isinstance(entry, dict) else None
            target = (ROOT / path).resolve()
            if (not target.is_relative_to(ROOT) or not target.exists()
                    or (fragment and fragment not in anchors.get(target, set()))):
                issues.append((manifest.relative_to(ROOT), f"{origin} → {path}#{fragment or ''}"))


def check():
    issues = []
    anchors = {}
    for doc in markdown_files():
        content = doc.read_text(encoding="utf-8")
        titles = re.findall(r"^#{1,6} (.+)$", content, re.M)
        anchors[doc] = {re.sub(r"[^\w -]", "", t.lower()).replace(" ", "-") for t in titles}
        anchors[doc].update(re.findall(r'<a id="([^"]+)"', content))
    for doc in markdown_files():
        def verify(match):
            _, raw = split_match(match)
            result = local_path(raw, doc.parent)
            if raw.startswith("#"):
                result = doc, "", raw[1:]
            if result:
                target, _, fragment = result
                if not target.is_relative_to(ROOT) or not target.exists() or raw.startswith(("/", "file:")):
                    issues.append((doc.relative_to(ROOT), raw))
                elif fragment and target in anchors and unquote(fragment) not in anchors[target]:
                    issues.append((doc.relative_to(ROOT), raw))
            return match[0]
        edit_links(doc.read_text(encoding="utf-8"), verify)
    check_provenance(anchors, issues)
    for doc, link in issues:
        print(f"{doc}: {link}")
    print(f"{len(issues)} problemas de enlaces locales o procedencia en la raíz")
    return not issues



if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--comprobar", action="store_true", help="Comprueba enlaces locales y procedencia")
    parser.parse_args()
    raise SystemExit(0 if check() else 1)
