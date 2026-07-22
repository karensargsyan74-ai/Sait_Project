# -*- coding: utf-8 -*-
from pathlib import Path

path = Path(r"lessons/002 Algorithms & Data Structure/RU/01_sorting_algorithms.html")
body_path = Path(r"z_scripts/_m2_01_sorting_ru_book_body.html")
t = path.read_text(encoding="utf-8")
body = body_path.read_text(encoding="utf-8")
start = t.index('<div class="lesson-card">') + len('<div class="lesson-card">')
end = t.index("  <script>")
new = t[:start] + "\n" + body.rstrip() + "\n    </div>\n  </div>\n\n" + t[end:]
path.write_text(new, encoding="utf-8")
print("OK", len(new), "chars")
