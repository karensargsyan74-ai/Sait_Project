# -*- coding: utf-8 -*-
"""Build M2 T05 EN/AM task pages."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = Path(__file__).resolve().parent
RU = ROOT / "Tasks" / "002 Algorithms & Data Structure" / "RU" / "05_non_linear_data_structures_tasks.html"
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
    h = h.replace("Задания — Нелинейные структуры данных", title)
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


en_body = (SCRIPTS / "_m2_t05_en_body.html").read_text(encoding="utf-8")
am_body = (SCRIPTS / "_m2_t05_am_body.html").read_text(encoding="utf-8")
if "\ufffd" in am_body:
    raise SystemExit("AM body has U+FFFD")
write("EN", "en", "Tasks — Non-Linear Data Structures", en_body, "05_non_linear_data_structures_tasks_EN.html")
write("AM", "hy", "Առաջադրանքներ — Ոչ գծային կառուցվածքներ", am_body, "05_non_linear_data_structures_tasks_AM.html")
