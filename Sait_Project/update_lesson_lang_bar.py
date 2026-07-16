from pathlib import Path
import re

root = Path(r"c:\Users\Karen\OneDrive\Рабочий стол\Լյով\ATMK DASYNTAC_JAVA\Sait_Project\lessons\001 Java programming language")
files = sorted([p for p in root.rglob('*.html') if p.parent.name in {'RU', 'EN', 'AM'}])

css = """
  .topbar{display:flex;align-items:center;justify-content:space-between;background:#1a73e8;color:#fff;padding:12px 20px;box-shadow:0 2px 6px rgba(0,0,0,0.12);margin-bottom:20px}
  .logo{display:flex;align-items:center;gap:10px;font-weight:700;font-size:18px;color:#fff;text-decoration:none}
  .icon{width:36px;height:36px;display:inline-flex;align-items:center;justify-content:center;background:#fff;color:#1a73e8;border-radius:8px;font-size:18px}
  .menu{display:flex;gap:18px;align-items:center}
  .menu-item{color:#fff;text-decoration:none;cursor:pointer}
  .lang-switcher{display:flex;gap:8px}
  .lang-button{background:rgba(255,255,255,0.14);border:1px solid rgba(255,255,255,0.22);color:#fff;border-radius:6px;padding:6px 10px;cursor:pointer}
  .lang-button.active{background:#fff;color:#1a73e8;border-color:#fff}
"""

html = """<body>
  <div class=\"topbar\">
    <a class=\"logo\" href=\"../../../index.html?lang=__LANG__\" aria-label=\"Open home page\">
      <div class=\"icon\">J</div>
      <div>
        <div>Уроки Java</div>
        <div style=\"font-size:13px;opacity:.9\">Обучающий сайт</div>
      </div>
    </a>

    <div class=\"menu\">
      <a class=\"menu-item\" href=\"#\">Уроки</a>
      <a class=\"menu-item\" href=\"#\">Задачи</a>
      <a class=\"menu-item\" href=\"#\">Тесты</a>
    </div>

    <div class=\"lang-switcher\">
      <button type=\"button\" class=\"lang-button\" data-lang=\"EN\">EN</button>
      <button type=\"button\" class=\"lang-button\" data-lang=\"RU\">RU</button>
      <button type=\"button\" class=\"lang-button\" data-lang=\"AM\">AM</button>
    </div>
  </div>
"""

script = """
  <script>
    const pathParts = window.location.pathname.split('/');
    const currentLang = pathParts[pathParts.length - 2];
    document.querySelectorAll('.lang-button').forEach(btn => {
      btn.addEventListener('click', () => {
        const targetLang = btn.getAttribute('data-lang');
        const currentFile = pathParts[pathParts.length - 1];
        const baseName = currentFile.replace(/(_EN|_AM)?\.html$/i, '');
        const targetFile = targetLang === 'RU' ? `${baseName}.html` : `${baseName}_${targetLang}.html`;
        const newPath = pathParts.slice(0, -2).concat(targetLang, targetFile).join('/');
        window.location.href = newPath;
      });
    });
    document.querySelectorAll('.lang-button').forEach(btn => {
      btn.classList.toggle('active', btn.getAttribute('data-lang') === currentLang);
    });
  </script>
"""

updated = []
for path in files:
    text = path.read_text(encoding='utf-8')

    if '</style>' in text:
        text = text.replace('</style>', css + '\n</style>', 1)
    if '<body>' in text and '<div class="topbar">' not in text:
        text = text.replace('<body>', html, 1)
    if '</body>' in text and '<script>' not in text.split('</body>')[0]:
        text = text.replace('</body>', script + '\n</body>', 1)

    if '<div class="topbar">' in text and '<a class="logo"' not in text:
        lang = path.parent.name
        text = text.replace('    <div class="logo">', f'    <a class="logo" href="../../../index.html?lang={lang}" aria-label="Open home page">', 1)
        text = text.replace('    </div>\n\n    <div class="menu">', '    </a>\n\n    <div class="menu">', 1)

    path.write_text(text, encoding='utf-8')
    updated.append(path)

print(f'Updated {len(updated)} lesson files')
for p in updated[:3]:
    print(p)
