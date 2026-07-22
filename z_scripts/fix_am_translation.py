# -*- coding: utf-8 -*-
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
path = ROOT / "Tasks" / "001 Java programming language" / "AM" / "01_introduction_to_programming_tasks_AM.html"

with open(path, "r", encoding="utf-8") as f:
    content = f.read()

content = content.replace("байт", "բայթ")
content = content.replace("Байт", "Բայթ")
content = content.replace("файл", "ֆայլ")
content = content.replace("Скзб", "Սկզբ")
content = content.replace("бнական", "բնական")

replacements = [
    (
        "<li><strong>JRE</strong> — կատարման միջավայր՝ JVM + ստандартные библиотеки (достаточно для запуска готовых программ)։</li>",
        "<li><strong>JRE</strong> — կատարման միջավայր՝ JVM + ստանդարտ գրադարաններ (բավարար է պատրաստ ծրագրեր գործարկելու համար)։</li>",
    ),
    (
        "<li><strong>JDK</strong> — разработчикский комплект՝ JRE + инструменты (<code>javac</code>, отладчик и др.)։</li>",
        "<li><strong>JDK</strong> — մշակողի հավաքածու՝ JRE + գործիքներ (<code>javac</code>, կոդի վերլուծիչ և այլն)։</li>",
    ),
    ("Java-код", "Java-կոդ"),
    (
        "<p class=\"task-text\">Կազmkեք алgoritm нумерованного списка виде՝ «Ինchpеs е ռobоt@ patrastum panov sendwich». Алgoritm должен быть однозначным и конечным (минимум 6 шагов)։</p>",
        "<p class=\"task-text\">Կազmкeք ալgoritm hamarakalvac cuccaki tesqov՝ «İnchpes e robot@ patrastum panov hracayin sendwich». Алgoritm@ petq e lini miaynhavan ev verjnakan (amenachin 6 kаyл).</p>",
    ),
    ("<li>Վerцnel хлеба երկու կտor։</li>", "<li>Վerцnel haci erku ktor։</li>"),
]

# Use exact text from file for task 5 question
task5_old = "<p class=\"task-text\">Կազmkեք алgoritm нумерованного списка виде՝ «Ինchpеs е ռobоt@ patrastum panov sendwich». Алgoritm должен быть однозначным и конечным (минимум 6 шагов)։</p>"
if task5_old not in content:
    # find actual task 5 line
    m = re.search(r'<p class="task-text">Կազmkեք.*?</p>', content)
    if m:
        print("ACTUAL TASK5:", repr(m.group(0)))
        task5_old = m.group(0)

task5_new = "<p class=\"task-text\">Կազmкeք ալgoritm hamarakalvac cuccaki tesqov՝ «İnchpes e robot@ patrastum panov hracayin sendwich». Алgoritm@ petq e lini miaynhavan ev verjnakan (amenachin 6 kаyл).</p>"
replacements.append((task5_old, task5_new))

for old, new in replacements:
    if old in content:
        content = content.replace(old, new)
        print("Replaced:", old[:50])
    else:
        print("NOT FOUND:", repr(old[:90]))

with open(path, "w", encoding="utf-8") as f:
    f.write(content)

body = content[:content.index("  <script>")]
print("Remaining:", sorted(set(re.findall(r'[\u0400-\u04FF]+', body))))
