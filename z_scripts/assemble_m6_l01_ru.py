# -*- coding: utf-8 -*-
"""Assemble RU lesson M6 L01 Introduction to Design Patterns."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "lessons" / "004 Database" / "RU" / "01_database_fundamentals.html"
OUT_DIR = ROOT / "lessons" / "006 Design Patterns" / "RU"
OUT = OUT_DIR / "01_introduction_to_design_patterns.html"

BODY = r"""
      <h1>Модуль 6: Шаблоны проектирования</h1>
      <h2>Введение в шаблоны проектирования<br><span style="font-size:20px; font-weight:400; color:var(--ink-soft);">Introduction to Design Patterns</span></h2>

<p>Вы уже умеете писать классы, работать с коллекциями, сетью, БД и потоками. Следующий уровень — не «ещё один синтаксис», а <strong>как проектировать</strong>: как назвать роли объектов, где провести границы, как оставить код гибким к изменениям.</p>
<p><strong>Design patterns</strong> (шаблоны / паттерны проектирования) — проверенные ответы на типовые задачи ООП. Этот урок — карта модуля: что такое паттерн, чем он не является, какие есть категории GoF и как ими пользоваться без overengineering. Конкретные Creational / Structural / Behavioral — в следующих трёх уроках.</p>
<hr />

<h3>1.1. Зачем вообще паттерны</h3>
<figure class="figure">
  <img src="images/l01_01_why.svg" alt="Зачем нужны паттерны">
  <figcaption>Рис. 1. Паттерны дают общий язык команде вместо длинных объяснений «как у нас устроено».</figcaption>
</figure>

<p>Одни и те же проблемы возникают снова и снова:</p>
<ul>
<li>нужно создать объект, не привязываясь к конкретному классу;</li>
<li>нужно добавить поведение, не ломая существующие классы;</li>
<li>нужно уведомить многих слушателей об изменении;</li>
<li>нужно заменить алгоритм «на лету».</li>
</ul>
<p>Паттерн фиксирует <em>имя</em>, <em>структуру</em> и <em>последствия</em> решения. На ревью достаточно сказать: «здесь Observer» — и опытный разработчик уже понимает связи и риски.</p>
<hr />

<h3>1.2. Что такое design pattern</h3>
<figure class="figure">
  <img src="images/l01_02_what.svg" alt="Определение паттерна">
  <figcaption>Рис. 2. Именованное решение повторяющейся задачи проектирования в определённом контексте.</figcaption>
</figure>

<p>Классическая формулировка (в духе GoF): паттерн описывает <strong>задачу</strong>, которая постоянно возникает в данной среде, и <strong>суть решения</strong>, так что решение можно применять многократно, не изобретая его заново.</p>
<p>Важно:</p>
<ul>
<li>это <strong>не</strong> готовая библиотека и не «магический» фреймворк;</li>
<li>это <strong>не</strong> жёсткий копипаст UML — реализацию подстраивают под язык и проект;</li>
<li>это способ <strong>думать и говорить</strong> о структуре кода.</li>
</ul>
<hr />

<h3>1.3. Паттерн vs алгоритм vs идиома vs архитектура</h3>
<figure class="figure">
  <img src="images/l01_03_vs.svg" alt="Паттерн и соседние понятия">
  <figcaption>Рис. 3. Разный масштаб абстракции: от шагов алгоритма до границ системы.</figcaption>
</figure>

<table>
<thead>
<tr><th>Понятие</th><th>О чём</th><th>Пример</th></tr>
</thead>
<tbody>
<tr><td>Алгоритм</td><td>Последовательность шагов вычисления</td><td>быстрая сортировка, BFS</td></tr>
<tr><td>Идиома языка</td><td>Принятый приём в Java/Kotlin/…</td><td>try-with-resources, Optional</td></tr>
<tr><td>Design pattern</td><td>Роли классов и их взаимодействие</td><td>Factory Method, Strategy</td></tr>
<tr><td>Архитектурный стиль</td><td>Крупная организация системы</td><td>слои, микросервисы, event-driven</td></tr>
</tbody>
</table>
<p>Паттерны модуля 6 — в основном уровень <strong>классов и объектов</strong> (GoF). Архитектурные паттерны (CQRS, Saga) — отдельная тема; здесь мы закладываем базу ООП-проектирования.</p>
<hr />

<h3>1.4. Краткая история: «банда четырёх»</h3>
<p>Книга <em>Design Patterns: Elements of Reusable Object-Oriented Software</em> (1994) — Erich Gamma, Richard Helm, Ralph Johnson, John Vlissides — закрепила каталог из <strong>23 паттернов</strong> и три категории. Их часто называют <strong>GoF</strong> (Gang of Four).</p>
<p>С тех пор появились новые каталоги (например, паттерны корпоративных приложений Fowler, паттерны облаков), а в Java многие идеи «вшиты» в API: <code>Iterator</code>, <code>Comparator</code> как Strategy, слушатели событий, фабрики в JDK. Изучать GoF всё равно полезно: вы узнаёте <em>почему</em> API так устроены.</p>
<hr />

<h3>1.5. Три категории GoF</h3>
<figure class="figure">
  <img src="images/l01_04_categories.svg" alt="Три категории паттернов">
  <figcaption>Рис. 4. Creational — создание; Structural — композиция; Behavioral — поведение и взаимодействие.</figcaption>
</figure>

<ul>
<li><strong>Creational (порождающие)</strong> — как создавать объекты гибко и контролируемо: Singleton, Factory Method, Abstract Factory, Builder, Prototype.</li>
<li><strong>Structural (структурные)</strong> — как собирать классы и объекты в более крупные структуры: Adapter, Bridge, Composite, Decorator, Facade, Flyweight, Proxy.</li>
<li><strong>Behavioral (поведенческие)</strong> — как распределить обязанности и общение: Strategy, Observer, Command, Template Method, State, Iterator, Mediator, и др.</li>
</ul>
<p>В этом модуле: урок 2 — creational, урок 3 — structural, урок 4 — behavioral (с акцентом на часто используемые в Java).</p>
<hr />

<h3>1.6. Как читать описание паттерна</h3>
<figure class="figure">
  <img src="images/l01_05_anatomy.svg" alt="Анатомия описания паттерна">
  <figcaption>Рис. 5. Intent → проблема → структура → последствия: читать в этом порядке.</figcaption>
</figure>

<p>Типичные разделы каталога:</p>
<ol>
<li><strong>Intent (намерение)</strong> — одной фразой: зачем паттерн.</li>
<li><strong>Motivation / Problem</strong> — в какой ситуации возникает боль.</li>
<li><strong>Structure / Participants</strong> — роли классов (Creator, Product, Subject, Observer…).</li>
<li><strong>Collaborations</strong> — кто кого вызывает.</li>
<li><strong>Consequences</strong> — плюсы, минусы, когда не стоит.</li>
<li><strong>Implementation / Sample</strong> — нюансы языка (в Java — интерфейсы, enum-singleton и т.д.).</li>
<li><strong>Known uses</strong> — где уже встречается в JDK / фреймворках.</li>
</ol>
<p>Ошибка новичка: выучить UML и «внедрить везде». Правильный порядок — <strong>сначала проблема и consequences</strong>.</p>
<hr />

<h3>1.7. Связь с принципами (SOLID и друзья)</h3>
<p>Паттерны часто помогают соблюдать принципы хорошего ООП:</p>
<ul>
<li><strong>SRP</strong> — вынести меняющуюся часть в отдельную роль (Strategy, Visitor);</li>
<li><strong>OCP</strong> — расширять поведение без правки ядра (Decorator, Template Method);</li>
<li><strong>LSP</strong> — подтипы должны быть взаимозаменяемы (иначе «ломаный» Factory/Strategy);</li>
<li><strong>ISP</strong> — узкие интерфейсы ролей паттерна;</li>
<li><strong>DIP</strong> — зависеть от абстракций (Abstract Factory, Bridge).</li>
</ul>
<p>Паттерн — не замена принципам: это <em>частый способ</em> их воплотить. Если принцип нарушен, «наклейка» имени паттерна код не спасёт.</p>
<hr />

<h3>1.8. Когда применять — и когда нет</h3>
<figure class="figure">
  <img src="images/l01_06_when.svg" alt="Когда применять паттерны">
  <figcaption>Рис. 6. Паттерн уместен при повторяющейся задаче и нужде в гибкости; вреден как украшение.</figcaption>
</figure>

<p><strong>Имеет смысл</strong>, если:</p>
<ul>
<li>меняется требование «как создавать / как уведомлять / как выбирать алгоритм»;</li>
<li>дублируется похожая структура в нескольких местах;</li>
<li>нужен явный контракт между модулями.</li>
</ul>
<p><strong>Стоп-сигналы overengineering:</strong></p>
<ul>
<li>один раз использовали и больше не планируете вариантов;</li>
<li>код стал длиннее и непонятнее без выигрыша в тестах или расширяемости;</li>
<li>«у нас должен быть паттерн в каждом классе» — антицель.</li>
</ul>
<p>Связанное понятие: <strong>антипаттерны</strong> — повторяющиеся <em>вредные</em> решения (God Object, Spaghetti Inheritance). Иногда «паттерн» в коде на самом деле маскирует антипаттерн.</p>
<hr />

<h3>1.9. Паттерны в повседневной Java</h3>
<p>Вы уже встречали многие идеи под другими именами:</p>
<ul>
<li><code>java.util.Iterator</code> — Iterator;</li>
<li><code>Comparator</code> / лямбды сортировки — Strategy;</li>
<li>обёртки <code>Collections.unmodifiable…</code>, буферы I/O — Decorator / Wrapper;</li>
<li><code>ExecutorService</code> + задачи — намёк на Command;</li>
<li>слушатели UI / Observer в event-модели;</li>
<li>Spring: DI-контейнер как развитая фабрика, Proxy для транзакций и AOP.</li>
</ul>
<p>Модуль научит <em>узнавать</em> эти формы и осознанно выбирать их в своём коде.</p>
<hr />

<h3>1.10. Углублённый уровень: для Middle/Senior</h3>
<p><strong>1. Pattern language.</strong> Паттерны сочетаются: Abstract Factory + Singleton для конфигурации, Composite + Visitor для деревьев. Важно видеть <em>систему</em> решений, а не изолированные ярлыки.</p>
<p><strong>2. Эволюция языка.</strong> Лямбды, sealed classes, records меняют «канонический» код GoF — intent остаётся, синтаксис упрощается.</p>
<p><strong>3. Тестируемость.</strong> Хороший паттерн обычно облегчает подмену зависимостей; если после «рефакторинга в паттерн» тесты усложнились — проверьте, ту ли проблему решали.</p>
<p><strong>4. Документация.</strong> Имя паттерна в JavaDoc / ADR экономит часы онбординга — если структура действительно соответствует каталогу.</p>
<p><strong>5. Не путать с библиотечным API.</strong> «У нас паттерн Repository» в команде может означать слой доступа к данным (DDD), а не GoF — уточняйте контекст.</p>
<hr />

<h3>1.11. Основные термины этой темы</h3>
<table>
<thead>
<tr><th>Термин</th><th>Значение</th></tr>
</thead>
<tbody>
<tr><td>Design pattern</td><td>Именованное типовое решение задачи проектирования</td></tr>
<tr><td>GoF</td><td>«Банда четырёх» — авторы каталога из 23 паттернов</td></tr>
<tr><td>Creational</td><td>Паттерны создания объектов</td></tr>
<tr><td>Structural</td><td>Паттерны структуры и композиции</td></tr>
<tr><td>Behavioral</td><td>Паттерны поведения и взаимодействия</td></tr>
<tr><td>Intent</td><td>Краткое назначение паттерна</td></tr>
<tr><td>Consequences</td><td>Плюсы, минусы и ограничения решения</td></tr>
<tr><td>Antipattern</td><td>Типовое вредное решение</td></tr>
</tbody>
</table>
<hr />

<h3>1.12. Краткое резюме</h3>
<ul>
<li>Паттерны — общий язык и каталог решений, а не культ UML.</li>
<li>Отличайте паттерн от алгоритма, идиомы языка и архитектуры системы.</li>
<li>GoF делит паттерны на creational, structural, behavioral.</li>
<li>Читайте intent и consequences раньше, чем копируете структуру.</li>
<li>Применяйте, когда есть повторяющаяся задача и нужда в гибкости; избегайте «паттерна ради паттерна».</li>
</ul>

      <div class="next-topic">
        <em>Следующая тема:</em> <strong>Creational Design Patterns</strong> — Factory Method, Abstract Factory, Builder, Singleton, Prototype и когда какой выбирать.
      </div>
"""

src = SRC.read_text(encoding="utf-8")
head = src[: src.index("<body>")]
head = head.replace(
    "Database Fundamentals — Lesson 1",
    "Introduction to Design Patterns — Lesson 1",
)
top_and_open = src[
    src.index("<body>") : src.index('<div class="lesson-card">')
    + len('<div class="lesson-card">')
]
script = src[src.index("  <script>") :]

html = (
    head
    + top_and_open
    + "\n"
    + BODY.rstrip()
    + "\n    </div>\n  </div>\n\n"
    + script
)

if "\ufffd" in html:
    raise SystemExit("U+FFFD in output")

OUT_DIR.mkdir(parents=True, exist_ok=True)
for name in re.findall(r'src="images/([^"]+)"', html):
    p = OUT_DIR / "images" / name
    if not p.exists():
        raise SystemExit(f"missing image {name}")
    bad = sum(1 for c in p.read_bytes() if c < 32 and c not in (9, 10, 13))
    if bad:
        raise SystemExit(f"bad svg {name}: {bad} ctrl")

OUT.write_text(html, encoding="utf-8")
print("OK", OUT.name, "bytes=", OUT.stat().st_size, "figures=", html.count('class="figure"'))
