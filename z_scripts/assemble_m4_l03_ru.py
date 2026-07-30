# -*- coding: utf-8 -*-
"""Assemble RU lesson M4 L03 SQL Basics from L01 shell."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "lessons" / "004 Database" / "RU" / "01_database_fundamentals.html"
OUT = ROOT / "lessons" / "004 Database" / "RU" / "03_sql_basics.html"

BODY = r"""
      <h1>Модуль 4: Базы данных</h1>
      <h2>Основы SQL<br><span style="font-size:20px; font-weight:400; color:var(--ink-soft);">SQL Basics</span></h2>

<p>В уроках 1–2 мы разобрали, зачем нужна СУБД и как устроена реляционная модель: таблицы, ключи, связи, целостность. Теперь — язык, на котором с этой моделью разговаривают: <strong>SQL</strong> (Structured Query Language).</p>
<p>Цель урока — уверенно читать и писать базовые запросы: выборка, фильтры, сортировка, соединения, агрегаты и изменение данных. Диалекты (PostgreSQL, MySQL, Oracle, SQL Server) чуть различаются синтаксисом, но <em>идеи</em> общие. Примеры ниже — в «общем» SQL, близком к PostgreSQL/стандарту.</p>
<hr />

<h3>3.1. Что такое SQL и зачем он нужен</h3>
<p>SQL — декларативный язык: вы описываете <em>что</em> хотите получить, а СУБД решает <em>как</em> (план выполнения, индексы, порядок соединений). Это отличается от Java, где вы обычно пишете пошаговый алгоритм.</p>
<p>Исторически SQL вырос из реляционной модели Кодда и стал отраслевым стандартом. На практике вы почти всегда работаете с <strong>диалектом</strong> конкретной СУБД: типы, функции дат, <code>LIMIT</code> vs <code>TOP</code>, нюансы <code>NULL</code> и блокировок. Но фундамент один.</p>
<hr />

<h3>3.2. Семейства команд</h3>
<figure class="figure">
  <img src="images/l03_01_sql_families.svg" alt="DDL DQL DML DCL TCL">
  <figcaption>Рис. 1. SQL делят на семейства по назначению: схема, чтение, данные, права, транзакции.</figcaption>
</figure>

<table>
<thead>
<tr><th>Семейство</th><th>Задача</th><th>Примеры</th></tr>
</thead>
<tbody>
<tr><td><strong>DDL</strong> (Data Definition)</td><td>Описание структуры</td><td><code>CREATE</code>, <code>ALTER</code>, <code>DROP</code>, <code>TRUNCATE</code></td></tr>
<tr><td><strong>DQL</strong> (Data Query)*</td><td>Чтение</td><td><code>SELECT</code></td></tr>
<tr><td><strong>DML</strong> (Data Manipulation)</td><td>Изменение данных</td><td><code>INSERT</code>, <code>UPDATE</code>, <code>DELETE</code></td></tr>
<tr><td><strong>DCL</strong> (Data Control)</td><td>Права доступа</td><td><code>GRANT</code>, <code>REVOKE</code></td></tr>
<tr><td><strong>TCL</strong> (Transaction Control)</td><td>Транзакции</td><td><code>BEGIN</code>, <code>COMMIT</code>, <code>ROLLBACK</code></td></tr>
</tbody>
</table>
<p><small>* Иногда SELECT относят к DML; в учебниках удобно выделять DQL отдельно.</small></p>
<p>Транзакции подробно — в отдельном уроке. Здесь достаточно помнить: изменения данных обычно живут внутри транзакции и могут быть подтверждены или откатаны.</p>
<hr />

<h3>3.3. SELECT: чтение данных</h3>
<p>Минимальный запрос:</p>
<pre><code>SELECT name, email
FROM students;</code></pre>
<p><code>*</code> означает «все столбцы» — удобно в учёбе и отладке, в продакшене лучше перечислять нужные поля явно (меньше трафика, яснее контракт).</p>
<pre><code>SELECT *
FROM students;</code></pre>
<p>Псевдонимы (aliases) укорачивают имена и делают результат читаемым:</p>
<pre><code>SELECT s.name AS student_name, g.title AS group_title
FROM students AS s
JOIN groups AS g ON s.group_id = g.group_id;</code></pre>
<hr />

<h3>3.4. Логический порядок выполнения SELECT</h3>
<figure class="figure">
  <img src="images/l03_02_select_order.svg" alt="Порядок выполнения SELECT">
  <figcaption>Рис. 2. Пишем SELECT сверху, а логика СУБД идёт от FROM к ORDER BY — это ключ к пониманию ошибок с GROUP BY и псевдонимами.</figcaption>
</figure>

<p>Практические следствия:</p>
<ul>
<li>в <code>WHERE</code> нельзя ссылаться на псевдоним из списка <code>SELECT</code> (псевдоним «ещё не существует»);</li>
<li><code>WHERE</code> фильтрует <em>строки до группировки</em>, <code>HAVING</code> — уже <em>группы</em>;</li>
<li><code>ORDER BY</code> идёт почти в конце — сортирует готовый результат.</li>
</ul>
<hr />

<h3>3.5. WHERE: фильтры</h3>
<figure class="figure">
  <img src="images/l03_03_where_filter.svg" alt="WHERE отбирает строки">
  <figcaption>Рис. 3. WHERE оставляет только строки, для которых условие истинно.</figcaption>
</figure>

<pre><code>SELECT *
FROM students
WHERE group_id = 10
  AND name LIKE 'A%';</code></pre>

<p>Частые предикаты:</p>
<table>
<thead>
<tr><th>Конструкция</th><th>Смысл</th></tr>
</thead>
<tbody>
<tr><td><code>=</code>, <code>&lt;&gt;</code>, <code>&lt;</code>, <code>&gt;</code>, <code>&lt;=</code>, <code>&gt;=</code></td><td>Сравнение</td></tr>
<tr><td><code>AND</code> / <code>OR</code> / <code>NOT</code></td><td>Логика (помните приоритет: AND выше OR)</td></tr>
<tr><td><code>IN (…)</code></td><td>Значение из списка</td></tr>
<tr><td><code>BETWEEN a AND b</code></td><td>Диапазон (включительно)</td></tr>
<tr><td><code>LIKE 'A%'</code> / <code>'_a%'</code></td><td>Шаблон строки (% — любая длина, _ — один символ)</td></tr>
<tr><td><code>IS NULL</code> / <code>IS NOT NULL</code></td><td>Проверка на отсутствие значения</td></tr>
</tbody>
</table>
<p><strong>NULL:</strong> выражение <code>email = NULL</code> не находит «пустые» email — нужно <code>email IS NULL</code>. Сравнения с NULL дают UNKNOWN, а WHERE пропускает только TRUE.</p>
<hr />

<h3>3.6. ORDER BY, DISTINCT, LIMIT</h3>
<pre><code>SELECT name, group_id
FROM students
ORDER BY name ASC;          -- по возрастанию (по умолчанию)

SELECT name, group_id
FROM students
ORDER BY group_id DESC, name ASC;

SELECT DISTINCT group_id
FROM students;

SELECT *
FROM students
ORDER BY student_id
LIMIT 10 OFFSET 20;         -- «страница» результатов (диалектно)</code></pre>
<p><code>DISTINCT</code> убирает полные дубликаты строк результата. Для пагинации в разных СУБД синтаксис отличается (<code>LIMIT</code>, <code>FETCH FIRST</code>, <code>TOP</code>) — смотрите документацию.</p>
<hr />

<h3>3.7. JOIN: соединение таблиц</h3>
<figure class="figure">
  <img src="images/l03_04_join_types.svg" alt="INNER LEFT RIGHT JOIN">
  <figcaption>Рис. 4. INNER — только совпадения; LEFT/RIGHT — сохраняют «свою» сторону даже без пары.</figcaption>
</figure>

<pre><code>-- Только студенты, у которых есть группа (и группы со студентами)
SELECT s.name, g.title
FROM students s
INNER JOIN groups g ON s.group_id = g.group_id;

-- Все студенты; если группы нет — title будет NULL
SELECT s.name, g.title
FROM students s
LEFT JOIN groups g ON s.group_id = g.group_id;</code></pre>

<p><strong>Правило большого пальца:</strong> в приложениях чаще всего <code>INNER JOIN</code> и <code>LEFT JOIN</code>. <code>RIGHT JOIN</code> обычно переписывают в LEFT, поменяв таблицы местами. <code>FULL OUTER JOIN</code> нужен реже и не везде одинаково поддержан.</p>
<p>Условие связи пишут в <code>ON</code>. Дополнительный фильтр «после соединения» — в <code>WHERE</code>. Осторожно: условие на правую таблицу в <code>WHERE</code> после <code>LEFT JOIN</code> может превратить LEFT в «почти INNER» (отбросит строки с NULL).</p>
<hr />

<h3>3.8. Агрегаты и GROUP BY</h3>
<figure class="figure">
  <img src="images/l03_05_group_by.svg" alt="GROUP BY и AVG">
  <figcaption>Рис. 5. Группировка сворачивает много строк в одну строку на группу с агрегированным значением.</figcaption>
</figure>

<p>Базовые агрегаты: <code>COUNT</code>, <code>SUM</code>, <code>AVG</code>, <code>MIN</code>, <code>MAX</code>.</p>
<pre><code>SELECT course_id, AVG(score) AS avg_score, COUNT(*) AS n
FROM grades
GROUP BY course_id
HAVING AVG(score) &gt;= 4.0
ORDER BY avg_score DESC;</code></pre>

<p>Правило: в <code>SELECT</code> при наличии <code>GROUP BY</code> каждый столбец должен быть либо в <code>GROUP BY</code>, либо внутри агрегатной функции. Иначе СУБД (строго) выдаст ошибку — и это правильно.</p>
<p><code>COUNT(*)</code> считает строки; <code>COUNT(column)</code> не считает NULL в этом столбце. <code>HAVING</code> — фильтр уже по группам (например, «группы, где студентов больше 20»).</p>
<hr />

<h3>3.9. Подзапросы (введение)</h3>
<p>Запрос можно вложить в другой:</p>
<pre><code>-- Студенты из групп с названием, содержащим 'Java'
SELECT name
FROM students
WHERE group_id IN (
  SELECT group_id
  FROM groups
  WHERE title LIKE '%Java%'
);</code></pre>
<p>Подзапрос в <code>FROM</code> (derived table) и коррелированные подзапросы — следующий уровень; часто их можно переписать через <code>JOIN</code>. Читаемость важнее «хитрости»: выбирайте форму, которую команда поймёт через полгода.</p>
<hr />

<h3>3.10. INSERT, UPDATE, DELETE</h3>
<figure class="figure">
  <img src="images/l03_06_dml_crud.svg" alt="CRUD и SQL">
  <figcaption>Рис. 6. CRUD операций приложения обычно выражаются через INSERT / SELECT / UPDATE / DELETE.</figcaption>
</figure>

<pre><code>INSERT INTO students (name, group_id, email)
VALUES ('Karen', 10, 'k@ex.com');

UPDATE students
SET group_id = 20
WHERE student_id = 1;

DELETE FROM students
WHERE student_id = 1;</code></pre>

<p><strong>Критично:</strong> <code>UPDATE</code> и <code>DELETE</code> без <code>WHERE</code> затронут <em>все</em> строки таблицы. В учебных БД это неприятно; в проде — катастрофа. Привычка: сначала <code>SELECT</code> с тем же <code>WHERE</code>, потом изменение.</p>
<p><code>INSERT … SELECT …</code> копирует набор строк из запроса. Некоторые СУБД поддерживают <code>UPSERT</code> (<code>ON CONFLICT</code> / <code>MERGE</code>) — вставка или обновление при конфликте ключа.</p>
<hr />

<h3>3.11. DDL на минималках: CREATE TABLE</h3>
<p>Чтобы было куда писать данные, нужна схема:</p>
<pre><code>CREATE TABLE students (
  student_id  BIGINT PRIMARY KEY,
  name        VARCHAR(100) NOT NULL,
  email       VARCHAR(200) UNIQUE,
  group_id    BIGINT REFERENCES groups(group_id)
);</code></pre>
<p>Типы, ограничения и миграции схемы — тема моделирования и практики конкретной СУБД. Здесь важно: DDL меняет <em>структуру</em>, DML — <em>содержимое</em>. Путать их опасно (например, <code>DROP TABLE</code> vs <code>DELETE</code>).</p>
<hr />

<h3>3.12. SQL и Java: JDBC в двух абзацах</h3>
<p>Из Java запросы обычно шлют через JDBC (или через ORM поверх него):</p>
<pre><code>PreparedStatement ps = conn.prepareStatement(
  "SELECT name FROM students WHERE group_id = ?"
);
ps.setLong(1, groupId);
ResultSet rs = ps.executeQuery();</code></pre>
<p><strong>PreparedStatement</strong> с плейсхолдерами <code>?</code> — защита от SQL-инъекций и часто лучше для плана запроса. Никогда не склеивайте SQL строкой с пользовательским вводом: <code>"… WHERE name = '" + name + "'"</code> — классическая дыра безопасности.</p>
<hr />

<h3>3.13. Углублённый уровень: для Middle/Senior</h3>
<p><strong>1. План выполнения.</strong> <code>EXPLAIN</code> / <code>EXPLAIN ANALYZE</code> показывает, делает ли СУБД Seq Scan или Index Scan, в каком порядке соединяет таблицы. Без этого оптимизация — гадание.</p>
<p><strong>2. Семантика NULL в агрегатах и JOIN.</strong> <code>SUM</code> игнорирует NULL; <code>SUM</code> по пустому множеству даёт NULL, не 0 — часто оборачивают в <code>COALESCE</code>.</p>
<p><strong>3. Окно (window functions).</strong> <code>ROW_NUMBER() OVER (PARTITION BY … ORDER BY …)</code> считает «номер в группе» без схлопывания строк — мощнее, чем только GROUP BY.</p>
<p><strong>4. CTE (<code>WITH …</code>).</strong> Именованные подзапросы улучшают читаемость сложных отчётов и иногда помогают оптимизатору.</p>
<p><strong>5. Идемпотентность и батчи.</strong> В интеграциях важны повторно безопасные UPDATE и пакетный <code>addBatch()</code> в JDBC, а не тысяча одиночных round-trip.</p>
<p><strong>6. Диалекты и миграции.</strong> Храните схему в версионируемых миграциях (Flyway/Liquibase); не полагайтесь на «ручной SQL на проде».</p>
<hr />

<h3>3.14. Основные термины этой темы</h3>
<table>
<thead>
<tr><th>Термин</th><th>Значение</th></tr>
</thead>
<tbody>
<tr><td>SQL</td><td>Язык запросов к реляционным СУБД</td></tr>
<tr><td>DDL / DML / DQL / DCL / TCL</td><td>Семейства команд по назначению</td></tr>
<tr><td>SELECT / FROM / WHERE</td><td>Выборка, источник, фильтр строк</td></tr>
<tr><td>ORDER BY / LIMIT</td><td>Сортировка / ограничение результата</td></tr>
<tr><td>JOIN (INNER, LEFT, …)</td><td>Соединение таблиц по условию</td></tr>
<tr><td>GROUP BY / HAVING</td><td>Группировка и фильтр групп</td></tr>
<tr><td>Агрегат (COUNT, SUM, AVG…)</td><td>Свёртка множества значений</td></tr>
<tr><td>Подзапрос</td><td>SELECT внутри другого оператора</td></tr>
<tr><td>INSERT / UPDATE / DELETE</td><td>Создание, изменение, удаление строк</td></tr>
<tr><td>PreparedStatement</td><td>Параметризованный запрос в JDBC</td></tr>
<tr><td>SQL-инъекция</td><td>Внедрение вредоносного SQL через ввод</td></tr>
</tbody>
</table>
<hr />

<h3>3.15. Краткое резюме</h3>
<ul>
<li>SQL — декларативный язык работы с реляционными данными; диалекты отличаются деталями.</li>
<li>SELECT читает данные; логический порядок — FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY.</li>
<li>WHERE фильтрует строки; JOIN собирает ответ из нескольких таблиц; GROUP BY считает агрегаты по группам.</li>
<li>INSERT/UPDATE/DELETE меняют данные; без WHERE легко повредить всю таблицу.</li>
<li>DDL описывает схему; DML/DQL работают с содержимым.</li>
<li>В Java используйте параметризованные запросы — не конкатенацию строк.</li>
</ul>

      <div class="next-topic">
        <em>Следующая тема:</em> <strong>Data Modeling</strong> — проектирование схемы: сущности, нормализация, ER-диаграммы и практические решения «как разложить предметную область по таблицам».
      </div>
"""

src = SRC.read_text(encoding="utf-8")
head = src[: src.index("<body>")]
head = head.replace(
    "Database Fundamentals — Lesson 1",
    "SQL Basics — Lesson 3",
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
