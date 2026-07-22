# -*- coding: utf-8 -*-
"""Assemble M2 lesson from RU shell + body files for RU/EN/AM."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "lessons" / "002 Algorithms & Data Structure"

def assemble(lesson_ru_name: str, lesson_base: str, bodies: dict):
    """bodies: {'RU': path, 'EN': path, 'AM': path} relative to ROOT or absolute."""
    ru_path = BASE / "RU" / lesson_ru_name
    ru = ru_path.read_text(encoding="utf-8")
    head = ru[: ru.index("</head>") + len("</head>")]
    script = ru[ru.index("  <script>") :]

    topbars = {
        "RU": """  <div class="topbar">
    <a class="logo" href="../../../index.html?lang=RU" aria-label="На главную">
      <div class="icon">J</div>
      <div>
        <div>Уроки Java</div>
        <div style="font-size:13px;opacity:.9">Обучающий сайт</div>
      </div>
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
  </div>""",
        "EN": """  <div class="topbar">
    <a class="logo" href="../../../index.html?lang=EN" aria-label="Open home page">
      <div class="icon">J</div>
      <div>
        <div>Java Lessons</div>
        <div style="font-size:13px;opacity:.9">Learning site</div>
      </div>
    </a>
    <div class="menu">
      <a class="menu-item active" href="../../../index.html?lang=EN">Lessons &amp; Tasks</a>
      <a class="menu-item soon" href="#" title="Coming soon">Tests</a>
    </div>
    <div class="lang-switcher">
      <button type="button" class="lang-button active" data-lang="EN">EN</button>
      <button type="button" class="lang-button" data-lang="RU">RU</button>
      <button type="button" class="lang-button" data-lang="AM">AM</button>
    </div>
  </div>""",
        "AM": """  <div class="topbar">
    <a class="logo" href="../../../index.html?lang=AM" aria-label="Գլխավոր էջ">
      <div class="icon">J</div>
      <div>
        <div>Java Դաս</div>
        <div style="font-size:13px;opacity:.9">Ուսուցողական կայք</div>
      </div>
    </a>
    <div class="menu">
      <a class="menu-item active" href="../../../index.html?lang=AM">Դասեր և առաջադրանքներ</a>
      <a class="menu-item soon" href="#" title="Շուտով">Թեստեր</a>
    </div>
    <div class="lang-switcher">
      <button type="button" class="lang-button" data-lang="EN">EN</button>
      <button type="button" class="lang-button" data-lang="RU">RU</button>
      <button type="button" class="lang-button active" data-lang="AM">AM</button>
    </div>
  </div>""",
    }
    html_lang = {"RU": "ru", "EN": "en", "AM": "hy"}
    out_names = {
        "RU": f"{lesson_base}.html",
        "EN": f"{lesson_base}_EN.html",
        "AM": f"{lesson_base}_AM.html",
    }

    for lang, body_file in bodies.items():
        bp = Path(body_file)
        if not bp.is_absolute():
            bp = ROOT / bp
        body = bp.read_text(encoding="utf-8")
        h = head.replace('lang="ru"', f'lang="{html_lang[lang]}"', 1)
        html = (
            h
            + "\n<body>\n"
            + topbars[lang]
            + '\n  <div class="page">\n    <div class="lesson-card">\n'
            + body.rstrip()
            + "\n    </div>\n  </div>\n\n"
            + script
        )
        out = BASE / lang / out_names[lang]
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(html, encoding="utf-8")
        print("Wrote", out.relative_to(ROOT), "chars", len(html))


if __name__ == "__main__":
    # usage: python assemble_m2_lesson.py 02_searching_algorithms 02_searching_algorithms
    lesson_base = sys.argv[1]
    bodies = {
        "RU": ROOT / "z_scripts" / f"_m2_{lesson_base}_ru_body.html",
        "EN": ROOT / "z_scripts" / f"_m2_{lesson_base}_en_body.html",
        "AM": ROOT / "z_scripts" / f"_m2_{lesson_base}_am_body.html",
    }
    # RU source shell: prefer existing RU file with same base name
    ru_name = f"{lesson_base}.html"
    assemble(ru_name, lesson_base, bodies)
