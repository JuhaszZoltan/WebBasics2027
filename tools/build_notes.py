"""A fejezeteket egy fájlba fűzi a PDF-hez. Használat: python3 tools/build_notes.py <ki.md>
A fejezetek közti hivatkozásból belső ugrás lesz, a mintakódra és a fájlokra mutató a kiadás címkéjére visz."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILES = sorted(ROOT.glob("[0-9][0-9]-*.md")) + sorted(ROOT.glob("appendix-*.md"))
NUMBER = {path.name: path.name[9] if path.name.startswith("app") else int(path.name[:2]) for path in FILES}


VERSION = re.search(r"(?m)^## (\S+)$", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"))[1]
REPO = "https://github.com/JuhaszZoltan/WebBasics2027"


def outside_code(text, change):
    """A változtatást csak a kódblokkokon kívülre alkalmazza."""
    pieces = re.split(r"(?ms)^(```.*?^```$)", text)
    return "".join(p if p.startswith("```") else change(p) for p in pieces)


def slug(title):
    """A címsor horgonya, ahogy a GitHub képzi."""
    return re.sub(r"[^\w\- ]", "", title.replace("`", "").lower()).replace(" ", "-")


def link(match, number):
    target = match[1]
    if re.match(r"https?:|img/", target):
        return match[0]
    if target.startswith("#"):
        return f"](#ch-{number}-{target[1:]})"
    if target in NUMBER:
        return f"](#ch-{NUMBER[target]})"
    if target.startswith(("samples/", "files/")):
        # a sorszámok csak ugyanabban a kiadásban pontosak
        kind = "tree" if (ROOT / target).is_dir() else "blob"
        return f"]({REPO}/{kind}/v{VERSION}/{target})"
    return match[0]


chapters, rows = [], []
for path in FILES:
    text = path.read_text(encoding="utf-8").strip()
    number = NUMBER[path.name]
    title = re.match(r"# (?:\d+\. |[A-Z] függelék: )(.*)", text)[1]
    title = title[0].upper() + title[1:]
    # a képernyőképek vékony keretet kapnak
    text = re.sub(r"(?m)^(\s*!\[.*\]\(img/(exam-|ch\S+phone|vscode|explorer|t\d\d-)?\S*\.png\))$",
                  lambda m: m[1] + ("{.shot .task}" if (m[2] or "").startswith("t") else "{.shot .tall}" if m[2] else "{.shot}"), text)

    def change(part):
        part = re.sub(r"(?m)^(#{2,3}) (.+)$", lambda m: f"{m[1]} {m[2]} {{#ch-{number}-{slug(m[2])}}}", part)
        return re.sub(r"\]\(([^)\s]+)\)", lambda m: link(m, number), part)

    text = outside_code(text, change)
    text = re.sub(r"\A(# .*)", rf"\1 {{#ch-{number}}}", text)
    chapters.append(text)
    rows.append(f"| {str(number).upper()}. | [{title}](#ch-{number}) |")

intro = (ROOT / "tools/intro.md").read_text(encoding="utf-8")
intro = intro.replace("{{chapters}}", "| | Fejezet |\n|---|---|\n" + "\n".join(rows))
Path(sys.argv[1]).write_text(intro.strip() + "\n\n" + "\n\n".join(chapters) + "\n", encoding="utf-8")
