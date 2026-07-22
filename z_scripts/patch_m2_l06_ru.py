# -*- coding: utf-8 -*-
"""Create RU Hash-Based Structures lesson from L05 shell + book body."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "lessons" / "002 Algorithms & Data Structure"
src = (BASE / "RU" / "05_non_linear_data_structures.html").read_text(encoding="utf-8")
body = (ROOT / "z_scripts" / "_m2_06_hash_ru_book_body.html").read_text(encoding="utf-8")

head = src[: src.index("</head>") + len("</head>")]
head = head.replace(
    "Non-Linear Data Structures — Lesson 5",
    "Hash-Based Structures — Lesson 6",
)
# restore fuller :root block style from L04 if compacted — keep L05 head as-is
script = src[src.index("  <script>") :]

topbar = """  <div class="topbar">
    <a class="logo" href="../../../index.html?lang=RU" aria-label="На главную">
      <div class="icon">J</div>
      <div><div>Уроки Java</div><div style="font-size:13px;opacity:.9">Обучающий сайт</div></div>
    </a>
    <div class="menu">
      <a class="menu-item active" href="../../../index.html?lang=RU">Уроки и задания</a>
      <a class="menu-item soon" href="#" title="Скоро">Тесты</a>
    </div>
    <div class="lang-switcher">
      <button type="button" class="lang-button" data-lang="EN">EN</button>
      <button type="button" class="lang-button active" data-lang="RU">RU</button>
      <button type="button" class="lang-button" data-lang="AM">AM</button>
    </div>
  </div>"""

html = (
    head
    + "\n<body>\n"
    + topbar
    + '\n\n  <div class="page">\n    <div class="lesson-card">\n'
    + body.rstrip()
    + "\n    </div>\n  </div>\n\n"
    + script
)

out = BASE / "RU" / "06_hash_based_structures.html"
out.write_text(html, encoding="utf-8")
print("OK", out.name, "chars=", len(html), "h3=", html.count("<h3>"))
