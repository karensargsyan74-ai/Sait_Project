# -*- coding: utf-8 -*-
"""Assemble RU lesson M4 L06 Indexes from L01 shell."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "lessons" / "004 Database" / "RU" / "01_database_fundamentals.html"
OUT = ROOT / "lessons" / "004 Database" / "RU" / "06_indexes.html"

BODY = r"""
      <h1>Модуль 4: Базы данных</h1>
      <h2>Индексы<br><span style="font-size:20px; font-weight:400; color:var(--ink-soft);">Indexes</span></h2>

<p>Транзакции делают изменения надёжными. Индексы делают <strong>поиск</strong> быстрым. Без индекса СУБД часто вынуждена просматривать большую часть таблицы; с правильным индексом она переходит почти сразу к нужным строкам.</p>
<p>Цель урока — понять, что такое индекс, зачем B-Tree, как работают составные индексы, какую цену платят за запись и когда индекс вреден. Это фундамент для чтения <code>EXPLAIN</code> и споров «почему на проде медленно».</p>
<hr />

<h3>6.1. Проблема: полный перебор</h3>
<figure class="figure">
  <img src="images/l06_01_scan_vs_index.svg" alt="Seq Scan против Index Scan">
  <figcaption>Рис. 1. Seq Scan читает много лишнего; Index Scan идёт по структуре ключей.</figcaption>
</figure>

<pre><code>SELECT * FROM students WHERE email = 'a@ex.com';</code></pre>
<p>Без индекса по <code>email</code> СУБД может проверить каждую строку (sequential scan). На миллионах строк это дорого по I/O и CPU. Индекс превращает поиск в логарифмический (для типичного B-Tree) путь к нужным страницам данных.</p>
<hr />

<h3>6.2. Что такое индекс</h3>
<figure class="figure">
  <img src="images/l06_02_what_index.svg" alt="Индекс отдельно от таблицы">
  <figcaption>Рис. 2. Индекс — вспомогательная структура: упорядоченные ключи и ссылки на строки таблицы.</figcaption>
</figure>

<p>Аналогия — оглавление книги: вы не листаете все страницы, а смотрите указатель. Индекс:</p>
<ul>
<li>хранится <strong>отдельно</strong> от основной кучи/страниц таблицы (детали зависят от СУБД);</li>
<li>содержит значения индексируемых столбцов + указатели на строки (или на другие уровни индекса);</li>
<li>поддерживается СУБД при INSERT/UPDATE/DELETE автоматически.</li>
</ul>
<p>Индекс <em>не заменяет</em> таблицу и не обязан содержать все столбцы (хотя covering-индексы близки к этому).</p>
<hr />

<h3>6.3. B-Tree — рабочая лошадка</h3>
<figure class="figure">
  <img src="images/l06_03_btree.svg" alt="Идея B-Tree">
  <figcaption>Рис. 3. B-Tree держит ключи упорядоченными и сбалансированными — удобно для равенства и диапазонов.</figcaption>
</figure>

<p>В PostgreSQL, MySQL InnoDB, SQL Server и большинстве OLTP-систем индекс по умолчанию — <strong>B-Tree</strong> (или близкий B+Tree). Он хорошо отвечает на:</p>
<ul>
<li><code>=</code>, <code>&lt;</code>, <code>&gt;</code>, <code>BETWEEN</code>;</li>
<li>префиксный <code>LIKE 'abc%'</code> (но не <code>LIKE '%abc'</code>);</li>
<li><code>ORDER BY</code> по ключу индекса (иногда без отдельной сортировки).</li>
</ul>
<p>Другие типы (Hash, GiST, GIN, Bitmap…) нужны для спецзадач: полнотекст, JSON, геоданные. Сначала освойте B-Tree.</p>
<hr />

<h3>6.4. Какие индексы появляются «сами»</h3>
<ul>
<li><strong>PRIMARY KEY</strong> — почти всегда даёт уникальный индекс (и кластеризацию в InnoDB).</li>
<li><strong>UNIQUE</strong> — уникальный индекс для ограничения и быстрого поиска.</li>
<li><strong>FOREIGN KEY</strong> — в некоторых СУБД индекс по FK <em>не</em> создаётся автоматически (PostgreSQL); его часто добавляют вручную, потому что JOIN и каскады по FK любят индекс на стороне «многих».</li>
</ul>
<pre><code>CREATE INDEX idx_students_email ON students (email);
CREATE UNIQUE INDEX idx_students_email_uq ON students (email);
CREATE INDEX idx_students_group ON students (group_id);</code></pre>
<hr />

<h3>6.5. Селективность: не каждый столбец достоин индекса</h3>
<p><strong>Селективность</strong> — насколько хорошо значение отличает строки. <code>email</code> почти уникален — отличный кандидат. Столбец <code>is_active</code>, где 95% строк <code>true</code>, для запроса «все активные» почти не помогает: СУБД всё равно прочитает почти всю таблицу, Seq Scan может быть дешевле.</p>
<p>Правило большого пальца: индексируйте то, чем <em>часто фильтруют или соединяют</em>, и что достаточно избирательно. Редкие запросы на огромном индексе не окупаются.</p>
<hr />

<h3>6.6. Составные индексы</h3>
<figure class="figure">
  <img src="images/l06_04_composite.svg" alt="Левый префикс составного индекса">
  <figcaption>Рис. 4. Индекс (a, b, c) помогает запросам, начинающимся с a; «дырка» слева обычно ломает использование.</figcaption>
</figure>

<pre><code>CREATE INDEX idx_orders_customer_created
  ON orders (customer_id, created_at);</code></pre>
<p>Такой индекс хорош для:</p>
<ul>
<li><code>WHERE customer_id = ?</code>;</li>
<li><code>WHERE customer_id = ? AND created_at &gt;= ?</code>;</li>
<li>сортировки заказов клиента по дате.</li>
</ul>
<p>Запрос только по <code>created_at</code> этот индекс, как правило, <em>не</em> использует эффективно. Порядок столбцов проектируйте под реальные WHERE/JOIN, а не «все поля подряд».</p>
<hr />

<h3>6.7. Цена индексов</h3>
<figure class="figure">
  <img src="images/l06_05_tradeoff.svg" alt="Чтение быстрее запись медленнее">
  <figcaption>Рис. 5. Каждый индекс ускоряет часть SELECT и замедляет изменение данных.</figcaption>
</figure>

<p>При каждой записи СУБД обновляет таблицу <em>и</em> затронутые индексы. Следствия:</p>
<ul>
<li>больше места на диске;</li>
<li>медленнее INSERT/UPDATE/DELETE;</li>
<li>дольше обслуживание (rebuild, vacuum, статистика).</li>
</ul>
<p>«Индекс на каждый столбец» — антипаттерн. Лучше несколько узких индексов под горячие запросы.</p>
<hr />

<h3>6.8. Когда создавать — и когда нет</h3>
<figure class="figure">
  <img src="images/l06_06_when.svg" alt="Когда индекс уместен">
  <figcaption>Рис. 6. Ориентир для решения «нужен ли ещё один индекс».</figcaption>
</figure>

<p>Дополнительно:</p>
<ul>
<li>на очень маленьких таблицах Seq Scan часто быстрее любого индекса;</li>
<li>функции в WHERE (<code>WHERE LOWER(email) = …</code>) могут не использовать обычный индекс — нужен functional/expression index;</li>
<li>ведущий <code>%</code> в <code>LIKE</code> B-Tree не спасает.</li>
</ul>
<hr />

<h3>6.9. EXPLAIN: проверка, а не гадание</h3>
<pre><code>EXPLAIN ANALYZE
SELECT * FROM students WHERE email = 'a@ex.com';</code></pre>
<p>Смотрите, есть ли <code>Index Scan</code> / <code>Index Only Scan</code> или внезапный <code>Seq Scan</code> на большой таблице. Планировщик опирается на <strong>статистику</strong>; устаревшая статистика → плохие планы. После крупных загрузок данных имеет смысл обновить статистику (в PostgreSQL — <code>ANALYZE</code>).</p>
<hr />

<h3>6.10. Связь с Java</h3>
<p>В JPA/Hibernate:</p>
<ul>
<li><code>@Index</code> / <code>@Table(indexes=…)</code> описывают желаемые индексы в DDL;</li>
<li>ленивые коллекции и N+1 часто бьют по БД сильнее, чем «не тот индекс» — смотрите оба слоя;</li>
<li>параметризованные запросы помогают переиспользовать планы; но сам план зависит от селективности значений.</li>
</ul>
<p>Оптимизацию начинайте с медленного SQL и <code>EXPLAIN</code>, а не с перебора аннотаций наугад.</p>
<hr />

<h3>6.11. Углублённый уровень: для Middle/Senior</h3>
<p><strong>1. Covering / Index Only Scan.</strong> Если все нужные столбцы есть в индексе, СУБД может не ходить в кучу таблицы.</p>
<p><strong>2. Partial index.</strong> <code>WHERE deleted_at IS NULL</code> — индекс только по «живым» строкам: меньше размер, выше полезность.</p>
<p><strong>3. Expression index.</strong> Индекс по <code>(LOWER(email))</code> под регистронезависимый поиск.</p>
<p><strong>4. Кластеризация.</strong> В InnoDB данные кластеризованы по PK; вторичные индексы ссылаются на PK. Длинный UUID как PK может раздувать все вторичные индексы.</p>
<p><strong>5. Фрагментация и обслуживание.</strong> Частые обновления ключей → раздувание; периодический rebuild/reindex по политике СУБД.</p>
<p><strong>6. Блокировки при создании.</strong> <code>CREATE INDEX CONCURRENTLY</code> (PostgreSQL) и онлайн-индексы в других СУБД — тема прод-миграций без даунтайма.</p>
<hr />

<h3>6.12. Основные термины этой темы</h3>
<table>
<thead>
<tr><th>Термин</th><th>Значение</th></tr>
</thead>
<tbody>
<tr><td>Index</td><td>Вспомогательная структура для ускорения поиска</td></tr>
<tr><td>B-Tree / B+Tree</td><td>Основной тип индекса в OLTP</td></tr>
<tr><td>Seq Scan / Index Scan</td><td>Полный перебор / поиск по индексу</td></tr>
<tr><td>Selectivity</td><td>Насколько значение отличает строки</td></tr>
<tr><td>Composite index</td><td>Индекс по нескольким столбцам</td></tr>
<tr><td>Leftmost prefix</td><td>Правило использования составного индекса</td></tr>
<tr><td>Covering index</td><td>Индекс, достаточный для ответа без таблицы</td></tr>
<tr><td>EXPLAIN</td><td>План выполнения запроса</td></tr>
<tr><td>Partial / expression index</td><td>Частичный / по выражению</td></tr>
</tbody>
</table>
<hr />

<h3>6.13. Краткое резюме</h3>
<ul>
<li>Индекс ускоряет фильтры, JOIN и часть сортировок ценой места и замедления записи.</li>
<li>B-Tree — базовый выбор для равенства и диапазонов.</li>
<li>Составной индекс работает с левого префикса; порядок столбцов критичен.</li>
<li>Низкая селективность и «индекс на всё» часто вредят.</li>
<li>Решения проверяйте через EXPLAIN на реальных объёмах и статистике.</li>
</ul>

      <div class="next-topic">
        <em>Следующая тема:</em> <strong>Views and Stored Procedures</strong> — представления, процедуры и функции: когда выносить логику в СУБД, а когда оставлять в приложении.
      </div>
"""

src = SRC.read_text(encoding="utf-8")
head = src[: src.index("<body>")]
head = head.replace(
    "Database Fundamentals — Lesson 1",
    "Indexes — Lesson 6",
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
