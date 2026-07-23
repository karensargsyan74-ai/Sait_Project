# -*- coding: utf-8 -*-
"""Build M2 T04 EN/AM task pages. AM body embedded as UTF-8 base64 to avoid editor corruption."""
from pathlib import Path
import base64

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = Path(__file__).resolve().parent
RU = ROOT / "Tasks" / "002 Algorithms & Data Structure" / "RU" / "04_linear_data_structures_tasks.html"
EN_REF = ROOT / "Tasks" / "002 Algorithms & Data Structure" / "EN" / "02_searching_algorithms_tasks_EN.html"
AM_REF = ROOT / "Tasks" / "002 Algorithms & Data Structure" / "AM" / "02_searching_algorithms_tasks_AM.html"

ru = RU.read_text(encoding="utf-8")
head = ru[: ru.index("</head>") + len("</head>")]
script = ru[ru.index("  <script>") :]


def extract_topbar(html: str) -> str:
    chunk = html[html.index('<div class="topbar">') :]
    marker = "</div>\n  </div>"
    i = chunk.index(marker)
    return chunk[: i + len(marker)]


TOP = {
    "EN": extract_topbar(EN_REF.read_text(encoding="utf-8")),
    "AM": extract_topbar(AM_REF.read_text(encoding="utf-8")),
}


def write(lang: str, html_lang: str, title: str, body: str, out_name: str) -> None:
    h = head.replace('lang="ru"', f'lang="{html_lang}"', 1)
    h = h.replace("Задания — Линейные структуры данных", title)
    html = (
        h
        + "\n<body>\n  "
        + TOP[lang].lstrip()
        + '\n\n  <div class="page">\n    <div class="lesson-card">\n'
        + body.rstrip()
        + "\n    </div>\n  </div>\n\n"
        + script
    )
    if "\ufffd" in html:
        raise SystemExit(f"{lang}: contains U+FFFD")
    out = ROOT / "Tasks" / "002 Algorithms & Data Structure" / lang / out_name
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print(f"{lang}: {out.name} chars={len(html)} tasks={html.count('class=\"task ')}")


# AM body written next by companion script / inline below
AM_BODY_B64 = None  # filled after we generate

en_body = (SCRIPTS / "_m2_t04_en_body.html").read_text(encoding="utf-8")
am_path = SCRIPTS / "_m2_t04_am_body.html"
if not am_path.exists():
    raise SystemExit("Missing _m2_t04_am_body.html — run gen_m2_t04_am_body.py first")
am_body = am_path.read_text(encoding="utf-8")
if "\ufffd" in am_body:
    raise SystemExit("AM body has U+FFFD")
write("EN", "en", "Tasks — Linear Data Structures", en_body, "04_linear_data_structures_tasks_EN.html")
write("AM", "hy", "Առաջադրանքներ — Գծային կառուցվածքներ", am_body, "04_linear_data_structures_tasks_AM.html")
