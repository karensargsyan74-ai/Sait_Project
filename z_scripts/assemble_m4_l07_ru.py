# -*- coding: utf-8 -*-
"""Assemble RU lesson M4 L07 Views and Stored Procedures from L01 shell."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "lessons" / "004 Database" / "RU" / "01_database_fundamentals.html"
OUT = ROOT / "lessons" / "004 Database" / "RU" / "07_views_and_stored_procedures.html"

BODY = r"""
      <h1>Модуль 4: Базы данных</h1>
      <h2>Представления и хранимые процедуры<br><span style="font-size:20px; font-weight:400; color:var(--ink-soft);">Views and Stored Procedures</span></h2>

<p>Индексы ускоряют доступ к строкам. Следующий слой — <strong>именованная логика внутри СУБД</strong>: представления (views), хранимые процедуры и функции. Они помогают упростить чтение, спрятать сложность схемы и иногда выполнить много шагов за один вызов с сервера БД.</p>
<p>Цель урока — понять, чем VIEW отличается от таблицы и от материализованного снимка, что умеют процедуры/функции, и где граница: логика в Java vs логика в СУБД. Синтаксис диалектов (PL/pgSQL, T-SQL, PL/SQL) различается — идеи общие.</p>
<hr />

<h3>7.1. Что такое VIEW</h3>
<figure class="figure">
  <img src="images/l07_01_view_idea.svg" alt="VIEW как сохранённый SELECT">
  <figcaption>Рис. 1. Обычное представление — это сохранённый запрос с именем, а не отдельная «физическая» копия всех данных.</figcaption>
</figure>

<pre><code>CREATE VIEW v_student_groups AS
SELECT s.student_id, s.name, g.title AS group_title
FROM students s
JOIN groups g ON s.group_id = g.group_id;

SELECT * FROM v_student_groups WHERE group_title LIKE 'Java%';</code></pre>
<p>Для клиента VIEW часто выглядит как таблица: можно делать <code>SELECT</code> (иногда и ограниченный DML). При обычном VIEW СУБД при обращении <em>подставляет</em> определение запроса (или его план) — данные берутся из базовых таблиц «на лету».</p>
<hr />

<h3>7.2. Зачем использовать представления</h3>
<figure class="figure">
  <img src="images/l07_02_view_uses.svg" alt="Зачем нужны VIEW">
  <figcaption>Рис. 2. Типичные роли VIEW: упрощение, безопасность, стабильный контракт чтения.</figcaption>
</figure>

<ul>
<li><strong>Упрощение:</strong> сложный JOIN/фильтр пишут один раз — отчёты и приложение читают короткое имя.</li>
<li><strong>Безопасность:</strong> выдать права на VIEW без столбцов с ПДн, а на базовую таблицу — нет.</li>
<li><strong>Стабильный API:</strong> схема таблиц меняется, а VIEW сохраняет привычные имена для старых клиентов.</li>
<li><strong>Документация модели:</strong> «канонический» способ видеть связанный срез данных.</li>
</ul>
<p>VIEW не заменяет нормализацию и не « Magically» ускоряет запросы: планировщик всё равно работает с базовыми таблицами (плюс оптимизации вроде view merging).</p>
<hr />

<h3>7.3. Обновляемость и ограничения</h3>
<p>Не всякий VIEW можно обновлять через <code>INSERT/UPDATE/DELETE</code>. Обычно проще обновлять представления «близкие к одной таблице» без сложных агрегатов. После <code>GROUP BY</code>, многих JOIN, DISTINCT — запись через VIEW часто запрещена или требует триггеров <code>INSTEAD OF</code>.</p>
<p>Практичный подход в приложениях: читать через VIEW, писать в базовые таблицы (или через явный сервисный слой).</p>
<hr />

<h3>7.4. Материализованные представления</h3>
<figure class="figure">
  <img src="images/l07_03_materialized.svg" alt="VIEW и MATERIALIZED VIEW">
  <figcaption>Рис. 3. Материализованное представление хранит снимок результата и требует обновления.</figcaption>
</figure>

<pre><code>-- идея (PostgreSQL)
CREATE MATERIALIZED VIEW mv_course_stats AS
SELECT course_id, AVG(score) AS avg_score, COUNT(*) AS n
FROM grades
GROUP BY course_id;

REFRESH MATERIALIZED VIEW mv_course_stats;</code></pre>
<p>Имеет смысл для тяжёлой аналитики и витрин, где допустима задержка свежести. Цена: место на диске, политика обновления, возможные индексы уже на самом MV.</p>
<hr />

<h3>7.5. Хранимые процедуры</h3>
<figure class="figure">
  <img src="images/l07_04_procedure.svg" alt="Вызов процедуры в СУБД">
  <figcaption>Рис. 4. Процедура выполняет сценарий из нескольких шагов на стороне сервера БД.</figcaption>
</figure>

<p><strong>Хранимая процедура (stored procedure)</strong> — программа на процедурном расширении SQL, живущая в каталоге СУБД. Типичные задачи:</p>
<ul>
<li>многошаговая операция (перевод, закрытие заказа) с проверками;</li>
<li>батч-обработка на больших объёмах без гонки данных по сети;</li>
<li>единый сценарий для разных клиентов (старое desktop-приложение + новый API).</li>
</ul>
<p>Минусы: привязка к диалекту, сложнее тестировать и версионировать, чем Java-код; риск «второй модели предметной области» только в БД.</p>
<hr />

<h3>7.6. Процедуры и функции</h3>
<figure class="figure">
  <img src="images/l07_05_proc_vs_func.svg" alt="PROCEDURE vs FUNCTION">
  <figcaption>Рис. 5. Условное разделение: процедура — действие, функция — значение (в реальности границы по СУБД разные).</figcaption>
</figure>

<p>В учебниках часто:</p>
<ul>
<li><strong>FUNCTION</strong> возвращает значение и может вызываться в выражениях <code>SELECT</code>;</li>
<li><strong>PROCEDURE</strong> вызывается как команда (<code>CALL</code>) и ориентирована на побочные эффекты.</li>
</ul>
<p>В PostgreSQL исторически доминировали функции; процедуры (<code>PROCEDURE</code> + <code>CALL</code>) появились позже. В SQL Server / Oracle терминология и возможности свои. Не спорьте о названиях — смотрите, можно ли вызывать объект из SELECT и управляет ли он транзакциями.</p>
<hr />

<h3>7.7. Триггеры (кратко)</h3>
<p><strong>Триггер</strong> — код, который СУБД запускает автоматически при событии (INSERT/UPDATE/DELETE). Удобен для аудита («кто изменил строку»), денормализованных счётчиков, сложных ограничений. Опасен тем, что побочные эффекты скрыты: приложение сделало один UPDATE — сработала цепочка невидимой логики. Используйте точечно и документируйте.</p>
<hr />

<h3>7.8. Где держать логику: БД или приложение</h3>
<figure class="figure">
  <img src="images/l07_06_where_logic.svg" alt="Логика в Java или в СУБД">
  <figcaption>Рис. 6. Современный баланс для Java-сервисов: инварианты и VIEW в БД, оркестрация сценариев — в коде.</figcaption>
</figure>

<p>Практичная эвристика для курса/типичного backend:</p>
<ul>
<li><strong>в БД:</strong> ограничения целостности, индексы, простые VIEW, иногда критичные проверки, которые обязаны выполняться для <em>любого</em> клиента;</li>
<li><strong>в Java:</strong> бизнес-сценарии, интеграции, сложные ветвления, тестируемая доменная логика;</li>
<li><strong>процедуры:</strong> когда есть измеримая выгода (производительность батча, легаси, несколько клиентов одной БД) и команда готова сопровождать SQL-код как продукт.</li>
</ul>
<hr />

<h3>7.9. Связь с Java</h3>
<pre><code>// вызов процедуры через JDBC (идея)
try (CallableStatement cs = conn.prepareCall("{call transfer(?, ?, ?)}")) {
    cs.setLong(1, fromId);
    cs.setLong(2, toId);
    cs.setBigDecimal(3, amount);
    cs.execute();
}</code></pre>
<p>Через JPA можно мапить VIEW как <code>@Immutable</code> entity / <code>@Subselect</code> для чтения. Хранимые процедуры вызывают через <code>@NamedStoredProcedureQuery</code> или нативный SQL. Помните: отладка и миграции процедур требуют той же дисциплины, что и схема (Flyway/Liquibase умеют версионировать и их).</p>
<hr />

<h3>7.10. Углублённый уровень: для Middle/Senior</h3>
<p><strong>1. Updatable views и INSTEAD OF.</strong> Сложные VIEW обновляют через триггеры — мощно, но повышает скрытую связность.</p>
<p><strong>2. Security barrier / row-level security.</strong> VIEW + RLS дают многотенантный доступ ближе к данным.</p>
<p><strong>3. Inlining и performance.</strong> Простые VIEW часто «встраиваются» в план; сложные или с волатильными функциями — нет. Проверяйте EXPLAIN.</p>
<p><strong>4. Idempotent DDL для процедур.</strong> <code>CREATE OR REPLACE</code>, раздельные миграции, запрет ручных правок на проде.</p>
<p><strong>5. Транзакции внутри процедур.</strong> В одних СУБД процедура может COMMIT/ROLLBACK автономно; в других — только в рамках внешней транзакции. Путаница здесь — источник трудноотловимых багов.</p>
<p><strong>6. Логика в БД и микросервисы.</strong> Разделение БД между сервисами делает «толстые» процедуры препятствием независимым деплоям.</p>
<hr />

<h3>7.11. Основные термины этой темы</h3>
<table>
<thead>
<tr><th>Термин</th><th>Значение</th></tr>
</thead>
<tbody>
<tr><td>View</td><td>Именованный сохранённый SELECT (обычно без хранения строк)</td></tr>
<tr><td>Materialized view</td><td>Сохранённый снимок результата с обновлением</td></tr>
<tr><td>Stored procedure</td><td>Процедурный код в СУБД для сценариев</td></tr>
<tr><td>Stored function</td><td>Подпрограмма, возвращающая значение</td></tr>
<tr><td>Trigger</td><td>Автозапуск кода на событие таблицы</td></tr>
<tr><td>CALL / EXECUTE</td><td>Вызов процедуры</td></tr>
<tr><td>Updatable view</td><td>VIEW, допускающий DML</td></tr>
<tr><td>PL/pgSQL, T-SQL, PL/SQL</td><td>Процедурные языки популярных СУБД</td></tr>
</tbody>
</table>
<hr />

<h3>7.12. Краткое резюме</h3>
<ul>
<li>VIEW — именованный запрос для упрощения чтения, безопасности и стабильного контракта.</li>
<li>Обычный VIEW не копирует данные; materialized — копирует и требует REFRESH.</li>
<li>Процедуры/функции переносят сценарии ближе к данным, но привязывают к диалекту.</li>
<li>Триггеры мощны и опасны скрытыми побочными эффектами.</li>
<li>В Java-стеке чаще: ограничения + VIEW в БД, оркестрация — в приложении; процедуры — по явной необходимости.</li>
</ul>

      <div class="next-topic">
        <em>Следующая тема:</em> <strong>NoSQL Databases</strong> — когда документные, key-value и другие модели уместнее классических таблиц, и какие компромиссы они несут.
      </div>
"""

# Fix accidental space in "не Magically" - I wrote "не « Magically»" with a space - let me fix to proper Russian without Magically
BODY = BODY.replace(
    "VIEW не заменяет нормализацию и не « Magically» ускоряет запросы",
    "VIEW не заменяет нормализацию и не ускоряет запросы «сама по себе»",
)

src = SRC.read_text(encoding="utf-8")
head = src[: src.index("<body>")]
head = head.replace(
    "Database Fundamentals — Lesson 1",
    "Views and Stored Procedures — Lesson 7",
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
