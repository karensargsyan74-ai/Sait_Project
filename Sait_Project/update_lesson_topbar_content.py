from pathlib import Path
import re

root = Path(__file__).resolve().parent / "lessons" / "001 Java programming language"

labels = {
    "RU": {
        "logoTitle": "Уроки Java",
        "logoSubtitle": "Обучающий сайт",
        "menu": ["Уроки и задания", "Тесты"],
        "testsSoon": "Скоро",
        "menuHtml": (
            '    <div class="menu">\n'
            '      <a class="menu-item active" href="../../../index.html?lang=RU">Уроки и задания</a>\n'
            '      <a class="menu-item soon" href="#" title="Скоро">Тесты</a>\n'
            "    </div>"
        ),
    },
    "EN": {
        "logoTitle": "Java Lessons",
        "logoSubtitle": "Learning site",
        "menu": ["Lessons & Tasks", "Tests"],
        "testsSoon": "Coming soon",
        "menuHtml": (
            '    <div class="menu">\n'
            '      <a class="menu-item active" href="../../../index.html?lang=EN">Lessons & Tasks</a>\n'
            '      <a class="menu-item soon" href="#" title="Coming soon">Tests</a>\n'
            "    </div>"
        ),
    },
    "AM": {
        "logoTitle": "Java Դաս",
        "logoSubtitle": "Ուսուցողական կայք",
        "menu": ["Դասեր և առաջադրանքներ", "Թեստեր"],
        "testsSoon": "Շուտով",
        "menuHtml": (
            '    <div class="menu">\n'
            '      <a class="menu-item active" href="../../../index.html?lang=AM">Դասեր և առաջադրանքներ</a>\n'
            '      <a class="menu-item soon" href="#" title="Շուտով">Թեստեր</a>\n'
            "    </div>"
        ),
    },
}

MENU_BLOCK_PATTERN = re.compile(
    r'<div class="menu">\s*'
    r'(?:<a class="menu-item"[^>]*>[^<]*</a>\s*){2,3}'
    r"</div>",
    re.S,
)

MENU_CSS_ACTIVE_SOON = (
    ".menu-item.active{font-weight:700;text-decoration:underline;text-underline-offset:4px}\n"
    "  .menu-item.soon{opacity:.55;cursor:default;pointer-events:none}"
)

UI_OBJECT = """    const ui = {
      RU: { logoTitle: 'Уроки Java', logoSubtitle: 'Обучающий сайт', menu: ['Уроки и задания', 'Тесты'], testsSoon: 'Скоро' },
      EN: { logoTitle: 'Java Lessons', logoSubtitle: 'Learning site', menu: ['Lessons & Tasks', 'Tests'], testsSoon: 'Coming soon' },
      AM: { logoTitle: 'Java Դաս', logoSubtitle: 'Ուսուցողական կայք', menu: ['Դասեր և առաջադրանքներ', 'Թեստեր'], testsSoon: 'Շուտով' }
    };"""

MENU_FOREACH_OLD = re.compile(
    r"menuEls\.forEach\(\(m, i\) => \{\s*"
    r"if \(dict\.menu && dict\.menu\[i\]\) m\.textContent = dict\.menu\[i\];\s*"
    r"\}\);",
    re.S,
)

MENU_FOREACH_NEW = """menuEls.forEach((m, i) => {
      if (dict.menu && dict.menu[i]) m.textContent = dict.menu[i];
      m.classList.toggle('active', i === 0);
      m.classList.toggle('soon', i === 1);
      if (i === 1) m.title = dict.testsSoon || '';
    });"""


def add_menu_css(text: str) -> str:
    if ".menu-item.active" in text:
        return text

    marker = ".menu-item{color:#fff;text-decoration:none;cursor:pointer}"
    if marker not in text:
        return text

    return text.replace(marker, f"{marker}\n  {MENU_CSS_ACTIVE_SOON}", 1)


def update_file(path: Path) -> bool:
    lang = path.parent.name
    if lang not in labels:
        return False

    label = labels[lang]
    original = path.read_text(encoding="utf-8")
    text = original

    text, menu_count = MENU_BLOCK_PATTERN.subn(label["menuHtml"], text)
    text = add_menu_css(text)

    ui_pattern = re.compile(
        r"const ui = \{[^}]+RU:[^}]+\}[^}]+EN:[^}]+\}[^}]+AM:[^}]+\}\s*\};",
        re.S,
    )
    text, ui_count = ui_pattern.subn(UI_OBJECT, text)
    text, foreach_count = MENU_FOREACH_OLD.subn(MENU_FOREACH_NEW, text)

    if text == original:
        print(f"No changes: {path}")
        return False

    path.write_text(text, encoding="utf-8")
    print(
        f"Updated {path.name} "
        f"(menu={menu_count}, ui={ui_count}, foreach={foreach_count})"
    )
    return True


def main() -> None:
    updated = 0
    for path in sorted(root.rglob("*.html")):
        if update_file(path):
            updated += 1
    print(f"\nTotal updated: {updated}")


if __name__ == "__main__":
    main()
