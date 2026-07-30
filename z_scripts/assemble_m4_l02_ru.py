# -*- coding: utf-8 -*-
"""Assemble RU lesson M4 L02 Relational Database Concepts from L01 shell."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "lessons" / "004 Database" / "RU" / "01_database_fundamentals.html"
OUT = ROOT / "lessons" / "004 Database" / "RU" / "02_relational_database_concepts.html"

BODY = r"""
      <h1>Модуль 4: Базы данных</h1>
      <h2>Реляционная модель данных<br><span style="font-size:20px; font-weight:400; color:var(--ink-soft);">Relational Database Concepts</span></h2>

<p>В уроке 1 мы поняли, зачем нужна СУБД и что такое таблица «на пальцах». Теперь — сердце большинства бизнес-систем на Java: <strong>реляционная модель</strong>. Здесь данные живут в связанных таблицах, а не в одной гигантской «простыне». Цель урока — чтобы вы уверенно оперировали понятиями отношение, ключ, внешний ключ, кардинальность и целостность — как в учебнике, а не по шпаргалке на два абзаца.</p>
<p>SQL-синтаксис (<code>SELECT</code>, <code>JOIN</code>…) — следующий урок. Здесь важнее <em>смысл модели</em>: что именно мы моделируем и какими правилами это скрепляем.</p>
<hr />

<h3>2.1. Откуда взялась реляционная модель</h3>
<p>В 1970 году Эдгар Кодд предложил хранить данные как <strong>отношения (relations)</strong> — математические множества кортежей — и манипулировать ими через операции реляционной алгебры. Практический результат: таблицы, ключи, язык запросов SQL и независимость приложения от физического расположения байтов на диске.</p>
<p>Идея победила, потому что:</p>
<ul>
<li>данные структурированы и предсказуемы;</li>
<li>связи выражаются явно (через ключи), а не копированием одних и тех же полей повсюду;</li>
<li>СУБД может проверять правила целостности;</li>
<li>один и тот же набор таблиц обслуживает много разных запросов и приложений.</li>
</ul>
<hr />

<h3>2.2. Отношение, кортеж, атрибут, домен</h3>
<figure class="figure">
  <img src="images/l02_01_relation.svg" alt="Таблица students как отношение">
  <figcaption>Рис. 1. Отношение на практике выглядит как таблица: атрибуты — столбцы, кортежи — строки.</figcaption>
</figure>

<table>
<thead>
<tr><th>Термин Кодда</th><th>Практика SQL</th><th>Смысл</th></tr>
</thead>
<tbody>
<tr><td>Relation (отношение)</td><td>Table</td><td>Набор строк одной структуры</td></tr>
<tr><td>Tuple (кортеж)</td><td>Row</td><td>Одна запись</td></tr>
<tr><td>Attribute (атрибут)</td><td>Column</td><td>Поле / столбец</td></tr>
<tr><td>Domain (домен)</td><td>тип + ограничения</td><td>Множество допустимых значений столбца</td></tr>
<tr><td>Degree</td><td>число столбцов</td><td>«Ширина» отношения</td></tr>
<tr><td>Cardinality</td><td>число строк</td><td>«Высота» отношения (в другой смысле — ещё и мощность связи)</td></tr>
</tbody>
</table>
<p><strong>Важно:</strong> в строгой теории отношение — <em>множество</em> (дубликатов нет). В реальном SQL таблицы допускают одинаковые строки, пока вы сами не запретите это ключами/`DISTINCT`. Поэтому на практике мы всегда проектируем так, чтобы у строки был явный идентификатор.</p>
<hr />

<h3>2.3. Первичный ключ и кандидаты в ключи</h3>
<figure class="figure">
  <img src="images/l02_02_keys.svg" alt="Primary key, unique и foreign key">
  <figcaption>Рис. 2. PK однозначно называет строку; UNIQUE — альтернативный уникальный атрибут; FK — ссылка наружу.</figcaption>
</figure>

<p><strong>Ключ-кандидат (candidate key)</strong> — минимальный набор атрибутов, который <em>уникально</em> определяет строку. Примеры для студента: <code>student_id</code>, или <code>email</code> (если email обязателен и уникален).</p>
<p><strong>Первичный ключ (primary key, PK)</strong> — тот кандидат, который мы выбрали «официальным» идентификатором. Свойства на практике:</p>
<ul>
<li>уникален;</li>
<li>не NULL;</li>
<li>стабилен (плохо менять PK, на который уже ссылаются другие таблицы).</li>
</ul>
<p><strong>Суррогатный ключ</strong> — искусственный номер (<code>id SERIAL</code>, UUID), не взятый из жизни. Удобен, когда натуральный ключ длинный, составной или может меняться (ФИО — плохой PK).</p>
<p><strong>Натуральный ключ</strong> — из предметной области (ISBN книги, ИНН). Иногда уместен, но чаще в приложениях комбинируют: суррогатный PK + UNIQUE на натуральный атрибут.</p>
<hr />

<h3>2.4. Внешний ключ: как таблицы «связываются»</h3>
<figure class="figure">
  <img src="images/l02_03_fk_link.svg" alt="students.group_id ссылается на groups.group_id">
  <figcaption>Рис. 3. Внешний ключ хранит ссылку на первичный ключ другой таблицы — вместо копирования названия группы в каждую строку студента.</figcaption>
</figure>

<p><strong>Внешний ключ (foreign key, FK)</strong> — атрибут (или набор), значения которого должны совпадать с PK (или UNIQUE) в родительской таблице — либо быть NULL, если связь необязательна.</p>
<p>Зачем это нужно:</p>
<ul>
<li><strong>нет рассинхрона:</strong> переименовали группу один раз в <code>groups</code> — у всех студентов ссылка осталась верной;</li>
<li><strong>нет «сирот»:</strong> нельзя поставить <code>group_id = 999</code>, если такой группы нет (при включённом FK);</li>
<li><strong>понятная модель:</strong> связи читаются из схемы, а не из догадок в Java-коде.</li>
</ul>
<p>Поведение при удалении родителя задают правилами: <code>ON DELETE RESTRICT/NO ACTION</code> (запретить), <code>CASCADE</code> (удалить детей), <code>SET NULL</code> (обнулить FK). Выбор — решение предметной области, не «магия СУБД».</p>
<hr />

<h3>2.5. Кардинальность связей: 1:1, 1:N, M:N</h3>
<figure class="figure">
  <img src="images/l02_04_cardinalities.svg" alt="Примеры связей один-к-одному, один-ко-многим и многие-ко-многим">
  <figcaption>Рис. 4. Три базовых вида связей между сущностями.</figcaption>
</figure>

<table>
<thead>
<tr><th>Связь</th><th>Смысл</th><th>Как обычно моделируют</th></tr>
</thead>
<tbody>
<tr><td><strong>1 : 1</strong></td><td>Одной записи A соответствует не больше одной B</td><td>PK/FK в одной из таблиц или общий PK</td></tr>
<tr><td><strong>1 : N</strong></td><td>Одна A — много B</td><td>FK в «многих» (студент → группа)</td></tr>
<tr><td><strong>M : N</strong></td><td>Много A связано с многими B</td><td>Отдельная таблица-связка (student_course)</td></tr>
</tbody>
</table>
<p><strong>Пример M:N.</strong> Студент посещает много курсов, курс читают много студентов. Таблица <code>enrollments(student_id, course_id, enrolled_at)</code> с PK из пары ключей (или суррогатом + UNIQUE пары) — правильный путь. Пытаться хранить «список курсов через запятую» в одной ячейке — антипаттерн.</p>
<hr />

<h3>2.6. Целостность данных</h3>
<figure class="figure">
  <img src="images/l02_05_integrity.svg" alt="Entity, referential и domain integrity">
  <figcaption>Рис. 5. Три классических вида целостности, которые держит реляционная СУБД.</figcaption>
</figure>

<ul>
<li><strong>Целостность сущности (entity integrity):</strong> у каждой строки есть идентичность; PK не NULL и уникален.</li>
<li><strong>Ссылочная целостность (referential integrity):</strong> FK не указывает «в никуда».</li>
<li><strong>Доменная целостность (domain integrity):</strong> значения соответствуют типу и ограничениям (<code>NOT NULL</code>, <code>CHECK</code>, <code>UNIQUE</code>).</li>
</ul>
<p>Часть правил можно дублировать в Java, но <strong>правила в БД</strong> защищают и от бага в приложении, и от ручного SQL в консоли, и от второго клиента (отчёт, админка).</p>
<hr />

<h3>2.7. NULL — не ноль и не пустая строка</h3>
<p><code>NULL</code> означает «значение неизвестно / неприменимо». Сравнения с NULL в SQL трёхзначны: <code>NULL = NULL</code> не даёт TRUE. Отсюда:</p>
<ul>
<li>для поиска «пустых» используют <code>IS NULL</code> / <code>IS NOT NULL</code>;</li>
<li>агрегаты вроде <code>AVG</code> обычно игнорируют NULL;</li>
<li>в ключах и обязательных бизнес-поляхях NULL часто запрещают.</li>
</ul>
<p>Путать NULL с <code>0</code> или <code>""</code> — частая ошибка проектирования и запросов.</p>
<hr />

<h3>2.8. Почему не одна широкая таблица</h3>
<p>Антипаттерн новичка: таблица <code>everything</code> со столбцами <code>student_name, group_title, course1, course2, teacher_phone…</code>.</p>
<p>Проблемы:</p>
<ul>
<li>дублирование (название группы повторяется сотни раз);</li>
<li>аномалии обновления (переименовали группу — забыли в части строк);</li>
<li>аномалии вставки/удаления;</li>
<li>негибкость (третий курс некуда писать).</li>
</ul>
<p>Реляционный подход: <strong>сущности в своих таблицах + связи ключами</strong>. Полная теория нормализации — в уроке Data Modeling; уже сейчас принцип ясен: одна правда в одном месте, ссылки — через ключи.</p>
<hr />

<h3>2.9. Идея соединения (JOIN) без синтаксиса</h3>
<figure class="figure">
  <img src="images/l02_06_join_idea.svg" alt="JOIN объединяет students и groups">
  <figcaption>Рис. 6. Запрос «имя студента и название группы» — это соединение двух отношений по ключу.</figcaption>
</figure>

<p>Когда данные разнесены по таблицам, ответ на бизнес-вопрос часто требует <strong>соединения</strong>: взять строки из A и B, где <code>A.fk = B.pk</code>. В SQL это <code>JOIN</code> (урок 3). Важно понять заранее: нормализация не «ломает» удобство — она переносит сборку ответа на этап запроса, зато хранение остаётся чистым.</p>
<hr />

<h3>2.10. Реляционная алгебра (обзор для ориентира)</h3>
<p>Классические операции (имена встретите в учебниках и оптимизации запросов):</p>
<ul>
<li><strong>Selection (σ)</strong> — отбор строк по условию → фильтр <code>WHERE</code>;</li>
<li><strong>Projection (π)</strong> — выбор столбцов → список в <code>SELECT</code>;</li>
<li><strong>Join (⋈)</strong> — соединение по условию;</li>
<li><strong>Union / Difference / Intersection</strong> — операции над множествами строк.</li>
</ul>
<p>Планировщик СУБД переписывает ваш SQL в план из таких шагов. Вам как разработчику полезно знать, что «запрос — не магия», а композиция операций над отношениями.</p>
<hr />

<h3>2.11. Связь с Java</h3>
<p>В коде вы часто увидите:</p>
<ul>
<li>классы-сущности (<code>Student</code>, <code>Group</code>) ≈ таблицы;</li>
<li>поле <code>Long id</code> ≈ PK;</li>
<li>поле <code>Long groupId</code> или объект <code>Group group</code> ≈ FK / связь;</li>
<li>ORM (JPA) описывает <code>@ManyToOne</code>, <code>@OneToMany</code>, <code>@ManyToMany</code> — это кардинальности из этого урока.</li>
</ul>
<p>Если модель в голове верная, маппинг в Java становится предсказуемым. Если в БД «каша», никакой Hibernate это красиво не спрячет.</p>
<hr />

<h3>2.12. Углублённый уровень: для Middle/Senior разработчиков</h3>
<p><strong>1. Составные ключи.</strong> PK из нескольких столбцов законен (пара в таблице-связке). Суррогат упрощает FK в дочерних таблицах, но составной ключ иногда точнее отражает смысл.</p>
<p><strong>2. Идентифицирующие vs неидентифицирующие связи.</strong> Иногда PK ребёнка включает FK родителя (сильная зависимость жизненного цикла). Это влияет на каскады и на ER-диаграммы.</p>
<p><strong>3. Денормализация осознанно.</strong> Иногда дублируют поле ради скорости чтения (кэш названия на заказе). Это компромисс с риском рассинхрона — документируйте и синхронизируйте.</p>
<p><strong>4. Soft delete.</strong> Флаг <code>deleted_at</code> вместо физического DELETE ломает простые UNIQUE («email свободен?») — нужны частичные индексы / другая стратегия.</p>
<p><strong>5. Полиморфические ассоциации.</strong> <code>owner_type + owner_id</code> без настоящего FK — гибко в коде, слабо для целостности. Часто лучше отдельные таблицы связей или единый родитель.</p>
<p><strong>6. Временные и битемпоральные модели.</strong> «Что было верно 1 марта?» требует отдельных приёмов (valid_from/to) — уже не классическая «текущая строка».</p>
<hr />

<h3>2.13. Основные термины этой темы</h3>
<table>
<thead>
<tr><th>Термин</th><th>Значение</th></tr>
</thead>
<tbody>
<tr><td>Relation / Table</td><td>Отношение / таблица</td></tr>
<tr><td>Tuple / Row</td><td>Кортеж / строка</td></tr>
<tr><td>Attribute / Column</td><td>Атрибут / столбец</td></tr>
<tr><td>Domain</td><td>Допустимые значения атрибута</td></tr>
<tr><td>Primary Key (PK)</td><td>Главный уникальный идентификатор строки</td></tr>
<tr><td>Foreign Key (FK)</td><td>Ссылка на ключ другой таблицы</td></tr>
<tr><td>Candidate / Surrogate key</td><td>Кандидат в ключи / искусственный ключ</td></tr>
<tr><td>Cardinality 1:1, 1:N, M:N</td><td>Тип связи между сущностями</td></tr>
<tr><td>Referential integrity</td><td>Ссылочная целостность</td></tr>
<tr><td>NULL</td><td>Отсутствие значения (неизвестно / неприменимо)</td></tr>
<tr><td>JOIN</td><td>Соединение таблиц по условию связи</td></tr>
</tbody>
</table>
<hr />

<h3>2.14. Краткое резюме</h3>
<ul>
<li>Реляционная модель хранит данные в отношениях (таблицах) и связывает их ключами.</li>
<li>PK идентифицирует строку; FK выражает связь и поддерживает ссылочную целостность.</li>
<li>Связи бывают 1:1, 1:N и M:N (для M:N нужна таблица-связка).</li>
<li>Целостность сущности, ссылок и домена — правила, которые должна держать СУБД.</li>
<li>NULL — отдельная семантика; не путать с нулём и пустой строкой.</li>
<li>Нормальное разбиение на таблицы + JOIN при запросе лучше одной «божественной» таблицы.</li>
<li>В Java кардинальности отражаются в модели домена и в JPA-аннотациях связей.</li>
</ul>

      <div class="next-topic">
        <em>Следующая тема:</em> <strong>SQL Basics</strong> — язык запросов: SELECT, INSERT, UPDATE, DELETE, фильтры, сортировка и соединения таблиц на практике.
      </div>
"""

src = SRC.read_text(encoding="utf-8")
head = src[: src.index("<body>")]
head = head.replace(
    "Database Fundamentals — Lesson 1",
    "Relational Database Concepts — Lesson 2",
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
# verify referenced images
import re
for name in re.findall(r'src="images/([^"]+)"', html):
    p = OUT.parent / "images" / name
    if not p.exists():
        raise SystemExit(f"missing image {name}")
    bad = sum(1 for c in p.read_bytes() if c < 32 and c not in (9, 10, 13))
    if bad:
        raise SystemExit(f"bad svg {name}: {bad} ctrl")

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(html, encoding="utf-8")
print("OK", OUT.name, "bytes=", OUT.stat().st_size, "figures=", html.count('class="figure"'))
