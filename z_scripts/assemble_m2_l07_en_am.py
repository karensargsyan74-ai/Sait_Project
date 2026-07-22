# -*- coding: utf-8 -*-
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "lessons" / "002 Algorithms & Data Structure"
ru = (BASE / "RU" / "07_data_structure_in_java.html").read_text(encoding="utf-8")
head = ru[: ru.index("</head>") + len("</head>")]
script = ru[ru.index("  <script>") :]

TOP = {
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


def write(lang: str, html_lang: str, body_file: str, out_name: str) -> None:
    body = (ROOT / body_file).read_text(encoding="utf-8")
    h = head.replace('lang="ru"', f'lang="{html_lang}"', 1)
    html = (
        h
        + "\n<body>\n"
        + TOP[lang]
        + '\n  <div class="page">\n    <div class="lesson-card">\n'
        + body.rstrip()
        + "\n    </div>\n  </div>\n\n"
        + script
    )
    out = BASE / lang / out_name
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print(f"{lang}: {out.name} chars={len(html)} h3={html.count('<h3>')}")


write("EN", "en", "z_scripts/_m2_07_ds_java_en_book_body.html", "07_data_structure_in_java_EN.html")
write("AM", "hy", "z_scripts/_m2_07_ds_java_am_book_body.html", "07_data_structure_in_java_AM.html")

for label, name in [
    ("RU", "_m2_07_ds_java_ru_book_body.html"),
    ("EN", "_m2_07_ds_java_en_book_body.html"),
    ("AM", "_m2_07_ds_java_am_book_body.html"),
]:
    t = (ROOT / "z_scripts" / name).read_text(encoding="utf-8")
    print(f"body {label}: chars={len(t)} h3={t.count('<h3>')}")
