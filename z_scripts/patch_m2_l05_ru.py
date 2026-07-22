# -*- coding: utf-8 -*-
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
path = ROOT / "lessons" / "002 Algorithms & Data Structure" / "RU" / "05_non_linear_data_structures.html"
body = (ROOT / "z_scripts" / "_m2_05_nonlinear_ru_book_body.html").read_text(encoding="utf-8")
t = path.read_text(encoding="utf-8")
start = t.index('<div class="lesson-card">') + len('<div class="lesson-card">')
end = t.index("  <script>")
new = t[:start] + "\n" + body.rstrip() + "\n    </div>\n  </div>\n\n" + t[end:]
path.write_text(new, encoding="utf-8")
print("OK", len(new), "chars", "h3=", new.count("<h3>"))
