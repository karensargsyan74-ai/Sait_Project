# -*- coding: utf-8 -*-
"""Assemble RU lesson M4 L09 Database Management Systems from L01 shell."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "lessons" / "004 Database" / "RU" / "01_database_fundamentals.html"
OUT = ROOT / "lessons" / "004 Database" / "RU" / "09_database_management_systems.html"

BODY = r"""
      <h1>Модуль 4: Базы данных</h1>
      <h2>Системы управления базами данных<br><span style="font-size:20px; font-weight:400; color:var(--ink-soft);">Database Management Systems</span></h2>

<p>Мы прошли путь от «зачем БД» до SQL, моделирования, транзакций, индексов, VIEW/процедур и NoSQL. Заключительный урок модуля смотрит на <strong>СУБД как продукт и систему</strong>: из каких частей она состоит, чем отличаются популярные движки, как обеспечивают надёжность и по каким критериям их выбирают в Java-проектах.</p>
<p>База данных — это данные. СУБД — программа (и экосистема), которая эти данные хранит, защищает, обслуживает запросы и даёт инструменты администраторам и разработчикам.</p>
<hr />

<h3>9.1. СУБД: повторение с высоты модуля</h3>
<p>СУБД отвечает за:</p>
<ul>
<li>хранение и извлечение данных;</li>
<li>язык запросов (чаще SQL) и оптимизацию планов;</li>
<li>целостность, транзакции, конкурентный доступ;</li>
<li>безопасность (пользователи, роли, шифрование);</li>
<li>резервное копирование, восстановление, репликацию;</li>
<li>каталог метаданных (схемы, статистика, права).</li>
</ul>
<p>Разработчик видит JDBC URL и SQL. Под капотом — сложный сервер с процессами, памятью и файлами на диске.</p>
<hr />

<h3>9.2. Архитектура: основные слои</h3>
<figure class="figure">
  <img src="images/l09_01_dbms_layers.svg" alt="Слои СУБД">
  <figcaption>Рис. 1. Упрощённая вертикаль: клиент → запросы → память → диск и журнал.</figcaption>
</figure>

<p><strong>Буферный пул</strong> держит страницы данных в RAM: повторные чтения дешевле. <strong>Фоновые процессы</strong> пишут грязные страницы, собирают мусор версий (vacuum), создают чекпоинты. Понимание «СУБД живёт памятью и журналом» помогает читать метрики и не удивляться, почему после рестарта «всё медленно прогревается».</p>
<hr />

<h3>9.3. Путь запроса</h3>
<figure class="figure">
  <img src="images/l09_02_query_path.svg" alt="Parse plan execute">
  <figcaption>Рис. 2. SQL проходит разбор, оптимизацию и исполнение — отсюда роль статистики и EXPLAIN.</figcaption>
</figure>

<p>Оптимизатор оценивает стоимость вариантов (какой индекс, в каком порядке JOIN). Плохая статистика → плохой план → «внезапно» медленный запрос после роста таблицы. Отсюда привычка: при инцидентах смотреть план, а не только Java-стек.</p>
<hr />

<h3>9.4. Журнал и прочность</h3>
<figure class="figure">
  <img src="images/l09_03_wal.svg" alt="WAL и COMMIT">
  <figcaption>Рис. 3. Идея write-ahead log: сначала журнал, потом (асинхронно) страницы данных — основа Durability.</figcaption>
</figure>

<p>Разные СУБД называют механизм по-разному (WAL, redo log), смысл общий: после COMMIT система может восстановить состояние, даже если страницы данных ещё не все сброшены на диск. Отсюда требования к надёжному хранилищу журнала и настройки синхронности (сколько ждать fsync).</p>
<hr />

<h3>9.5. Каталог и администрирование</h3>
<p>В системных схемах (<code>information_schema</code>, <code>pg_catalog</code>…) СУБД хранит описания таблиц, индексов, прав, статистики. DBA и инструменты миграций читают этот каталог. Права: роли, GRANT/REVOKE, иногда row-level security. Разделение учёток приложения (минимальные права) и админа — базовая гигиена.</p>
<hr />

<h3>9.6. Ландшафт популярных СУБД</h3>
<figure class="figure">
  <img src="images/l09_04_landscape.svg" alt="Популярные СУБД">
  <figcaption>Рис. 4. Ориентиры рынка; выбор зависит от контекста, а не от «рейтинга на сайте».</figcaption>
</figure>

<table>
<thead>
<tr><th>СУБД</th><th>Краткая характеристика</th></tr>
</thead>
<tbody>
<tr><td><strong>PostgreSQL</strong></td><td>Мощный открытый SQL, расширения, JSON, зрелая экосистема для Java</td></tr>
<tr><td><strong>MySQL / MariaDB</strong></td><td>Классика веб-стека; InnoDB даёт транзакции и FK</td></tr>
<tr><td><strong>SQL Server</strong></td><td>Сильна в экосистеме Microsoft, BI, .NET; есть Linux/контейнеры</td></tr>
<tr><td><strong>Oracle</strong></td><td>Enterprise-функции, стоимость лицензий, крупный legacy</td></tr>
<tr><td><strong>SQLite</strong></td><td>Встраиваемая БД в файле: мобильные, тесты, локальные утилиты</td></tr>
<tr><td><strong>Managed (RDS, Cloud SQL…)</strong></td><td>Тот же движок, но бэкапы/патчи/HA часто «из коробки»</td></tr>
</tbody>
</table>
<p>NoSQL-системы из урока 8 — тоже СУБД своего класса; здесь акцент на классических серверах, с которыми Java-разработчик сталкивается чаще всего в CRUD/OLTP.</p>
<hr />

<h3>9.7. Бэкапы и высокая доступность</h3>
<figure class="figure">
  <img src="images/l09_05_backup_ha.svg" alt="Backup и HA">
  <figcaption>Рис. 5. Два столпа эксплуатации: уметь восстановиться и переживать отказ узла.</figcaption>
</figure>

<ul>
<li><strong>Backup:</strong> логический (dump) и/или физический; инкременты; point-in-time recovery по журналу.</li>
<li><strong>Правило:</strong> бэкап без регулярного теста restore почти бесполезен.</li>
<li><strong>Репликация:</strong> standby для failover; read-replica для чтения (с лагом).</li>
<li><strong>RPO/RTO:</strong> сколько данных можно потерять и как быстро поднять сервис — требования бизнеса, не «настройки по умолчанию».</li>
</ul>
<hr />

<h3>9.8. Роли: разработчик и DBA</h3>
<p>В небольших командах роли смешиваются. Условно:</p>
<ul>
<li><strong>разработчик:</strong> схема (миграции), запросы, индексы под use case, транзакции в коде;</li>
<li><strong>DBA / платформа:</strong> железо/облако, патчи, бэкапы, репликация, мониторинг, capacity.</li>
</ul>
<p>Конфликт «новые индексы vs нагрузка записи» решается совместно: метрики, EXPLAIN, нагрузка на staging.</p>
<hr />

<h3>9.9. Как выбирать СУБД</h3>
<figure class="figure">
  <img src="images/l09_06_choose.svg" alt="Чеклист выбора СУБД">
  <figcaption>Рис. 6. Чеклист: модель данных, нагрузка, операционка, экосистема, ограничения.</figcaption>
</figure>

<p>Для типичного backend на Java разумный default — <strong>PostgreSQL</strong> (или managed-эквивалент): SQL, транзакции, JSON при необходимости, понятный найм и документация. Менять движок «потому что статья в блоге» дорого: драйверы, SQL-диалект, операции, навыки команды.</p>
<hr />

<h3>9.10. Java и эксплуатация рядом</h3>
<pre><code>jdbc:postgresql://host:5432/mydb
jdbc:mysql://host:3306/mydb</code></pre>
<p>Пул соединений (HikariCP), таймауты, миграции (Flyway/Liquibase), наблюдаемость (медленные запросы, deadlocks) — часть работы с СУБД не менее важная, чем знание SELECT. СУБД в Docker для разработки ≠ прод: объёмы, WAL, бэкапы и параметры памяти другие.</p>
<hr />

<h3>9.11. Углублённый уровень: для Middle/Senior</h3>
<p><strong>1. Shared-nothing vs shared-storage</strong> кластеры, quorum, split-brain.</p>
<p><strong>2. Синхронная vs асинхронная репликация</strong> — компромисс latency и RPO.</p>
<p><strong>3. Connection storms</strong> при рестарте приложения; PgBouncer и лимиты <code>max_connections</code>.</p>
<p><strong>4. Мультитенантность:</strong> схема на тенанта vs row-level vs отдельные БД.</p>
<p><strong>5. Стоимость облака:</strong> IOPS, storage class, egress; «маленький инстанс» с огромным диском и случайным I/O.</p>
<p><strong>6. Смена major-версии</strong> СУБД — проект с регрессионными тестами планов запросов.</p>
<hr />

<h3>9.12. Основные термины этой темы</h3>
<table>
<thead>
<tr><th>Термин</th><th>Значение</th></tr>
</thead>
<tbody>
<tr><td>DBMS / СУБД</td><td>Система управления базами данных</td></tr>
<tr><td>Query optimizer</td><td>Компонент выбора плана выполнения</td></tr>
<tr><td>Buffer pool</td><td>Кэш страниц данных в памяти</td></tr>
<tr><td>WAL / redo log</td><td>Журнал для прочности и восстановления</td></tr>
<tr><td>Catalog / information_schema</td><td>Метаданные объектов БД</td></tr>
<tr><td>Backup / PITR</td><td>Резервная копия / восстановление на момент времени</td></tr>
<tr><td>Replication / failover</td><td>Копии узлов / переключение при отказе</td></tr>
<tr><td>RPO / RTO</td><td>Допустимая потеря данных / время восстановления</td></tr>
<tr><td>Managed database</td><td>СУБД как облачный сервис</td></tr>
</tbody>
</table>
<hr />

<h3>9.13. Краткое резюме модуля 4</h3>
<ul>
<li>СУБД хранит данные и даёт язык, целостность, транзакции и инструменты эксплуатации.</li>
<li>Внутри: разбор SQL, оптимизатор, буферы, журнал, фоновые процессы.</li>
<li>Популярные движки отличаются экосистемой и моделью лицензирования; для Java часто стартуют с PostgreSQL.</li>
<li>Надёжность = проверенные бэкапы + продуманная репликация/HA под RPO/RTO.</li>
<li>Выбор СУБД — инженерное и организационное решение, не только «фичи из маркетинга».</li>
</ul>
<p>Модуль «Базы данных» связал модель и SQL с тем, как это живёт в реальных системах. Дальше — соседние темы курса: ОС и многопоточность (как процессы делят ресурсы) и, параллельно в практике, углубление JDBC/JPA на выбранной СУБД.</p>

      <div class="next-topic">
        <em>Следующий модуль:</em> <strong>Operating Systems &amp; Multithreading</strong> — процессы, потоки и то, как программа делит время CPU и память на фоне работы с БД и сетью.
      </div>
"""

src = SRC.read_text(encoding="utf-8")
head = src[: src.index("<body>")]
head = head.replace(
    "Database Fundamentals — Lesson 1",
    "Database Management Systems — Lesson 9",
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
