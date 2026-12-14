"""Check the bilingual handbook, local documentation links and installable skill."""

from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

import yaml

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "phd-sop-narrative"
ENTRY = SKILL / "SKILL.md"
LINK = re.compile(r"""\]\(([^\s)]+)\)|(?:href|src)=["']([^"']+)["']""")
FENCE = re.compile(r"^```.*?^```\s*$", re.MULTILINE | re.DOTALL)


def local_links(document, errors):
    """Return local destinations and check that the skill works on its own."""
    links = set()
    content = FENCE.sub("", document.read_text(encoding="utf-8"))
    for md, html in LINK.findall(content):
        url = urlsplit(md or html)
        if url.scheme or url.netloc or not url.path:
            continue
        target = (document.parent / unquote(url.path)).resolve()
        base = SKILL if document.is_relative_to(SKILL) else ROOT
        if not target.is_relative_to(base) or not target.exists():
            errors.append(f"{document.relative_to(ROOT)}: invalid local link {url.path}")
        links.add(target)
    return links


def chapters(folder):
    return {p.relative_to(folder) for p in folder.rglob("*.md")}


def check():
    errors = []
    zh = chapters(ROOT / "handbook")
    en = chapters(ROOT / "handbook-en")
    if not zh or zh != en:
        errors.append(f"Handbook chapters missing or unpaired: {sorted(zh ^ en)}")

    text = ENTRY.read_text(encoding="utf-8")
    header = re.match(r"\A---\n(.+?)\n---\n", text, re.DOTALL)
    meta = yaml.safe_load(header[1]) if header else {}
    if not isinstance(meta, dict) or meta.get("name") != SKILL.name:
        errors.append("Skill name must match its directory.")
    elif not isinstance(meta.get("description"), str) or not meta["description"].strip():
        errors.append("Missing skill description.")
    elif len(meta["description"]) > 200:
        errors.append(f"Skill description exceeds 200 characters ({len(meta['description'])}).")

    bundled = SKILL / "LICENSE"
    if not bundled.is_file() or bundled.read_bytes() != (ROOT / "LICENSE").read_bytes():
        errors.append("The standalone skill must carry the repository license.")
    if isinstance(meta, dict) and meta.get("license") != "CC-BY-NC-ND-4.0":
        errors.append("Check the SPDX license identifier in SKILL.md.")

    interface = yaml.safe_load((SKILL / "agents/openai.yaml").read_text(encoding="utf-8"))
    if interface.get("interface", {}).get("display_name") != "PhD SOP Narrative":
        errors.append("Check the English skill display name.")

    docs = {ROOT / "llms.txt", *ROOT.glob("*.md")}
    for folder in (ROOT, ROOT / "skills"):
        docs.update(folder / name for name in ("README.md", "README.en.md"))
    for folder in ("handbook", "handbook-en", "skills"):
        docs.update((ROOT / folder).rglob("*.md"))
    links = {doc: local_links(doc, errors) for doc in docs}
    for ref in (SKILL / "references").glob("*.md"):
        if ref not in links[ENTRY]:
            errors.append(f"Unlinked skill reference: {ref.name}")

    if errors:
        sys.exit("\n".join(sorted(errors)))
    print(f"Checked {len(links)} documents, {len(zh)} chapter pairs and {SKILL.name}.")


if __name__ == "__main__":
    check()
