from pathlib import Path
import re

root = Path(r"c:\Users\Karen\OneDrive\Рабочий стол\Լյով\ATMK DASYNTAC_JAVA\Sait_Project\lessons\001 Java programming language")
files = sorted([p for p in root.rglob('*.html') if p.parent.name in {'RU', 'EN', 'AM'}])

new_script = '''<script>
    const pathParts = window.location.pathname.split('/');
    const currentLang = pathParts[pathParts.length - 2];

    const ui = {
      RU: { logoTitle: 'Уроки Java', logoSubtitle: 'Обучающий сайт', menu: ['Уроки','Задачи','Тесты'] },
      EN: { logoTitle: 'Java Lessons', logoSubtitle: 'Learning site', menu: ['Lessons','Tasks','Tests'] },
      AM: { logoTitle: 'Java Դաս', logoSubtitle: 'Ուսուցողական կայք', menu: ['Դասեր','Խնդիրներ','Թեստեր'] }
    };

    const dict = ui[currentLang] || ui.RU;
    const logoTitle = document.querySelector('.logo > div > div:first-child');
    const logoSubtitle = document.querySelector('.logo > div > div:last-child');
    const menuEls = document.querySelectorAll('.menu-item');

    if (logoTitle) logoTitle.textContent = dict.logoTitle;
    if (logoSubtitle) logoSubtitle.textContent = dict.logoSubtitle;
    menuEls.forEach((m, i) => {
      if (dict.menu && dict.menu[i]) m.textContent = dict.menu[i];
    });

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
  </script>'''

for path in files:
    text = path.read_text(encoding='utf-8')
    updated = False

    if '<script>' in text and '</script>' in text:
        new_text, count = re.subn(r'<script>[\s\S]*?</script>', new_script, text, count=1)
        if count == 1:
            text = new_text
            updated = True

    if updated:
        path.write_text(text, encoding='utf-8')
        print(f'Updated {path}')

print(f'Finished. {len(files)} files processed.')
