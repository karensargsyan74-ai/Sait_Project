# -*- coding: utf-8 -*-
"""Assemble RU lesson M4 L08 NoSQL Databases from L01 shell."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "lessons" / "004 Database" / "RU" / "01_database_fundamentals.html"
OUT = ROOT / "lessons" / "004 Database" / "RU" / "08_nosql_databases.html"

BODY = r"""
      <h1>Модуль 4: Базы данных</h1>
      <h2>NoSQL-базы данных<br><span style="font-size:20px; font-weight:400; color:var(--ink-soft);">NoSQL Databases</span></h2>

<p>До этого модуля центр тяжести был у реляционной модели: таблицы, SQL, ACID, нормализация. <strong>NoSQL</strong> — зонтичный термин для систем, которые сознательно выбирают <em>другую</em> модель данных и часто другие компромиссы по согласованности и масштабированию.</p>
<p>Цель урока — ориентироваться в семействах (document, key-value, wide-column, graph), понимать CAP/BASE на уровне здравого смысла и уметь сказать, когда NoSQL уместен, а когда Postgres/Oracle остаётся лучшим выбором. «NoSQL» не значит «нет SQL навсегда» и не значит «лучше для всего».</p>
<hr />

<h3>8.1. Откуда взялся NoSQL</h3>
<figure class="figure">
  <img src="images/l08_01_why_nosql.svg" alt="Масштаб, гибкая схема, другие модели">
  <figcaption>Рис. 1. Драйверы интереса к NoSQL: нагрузка, гибкость схемы и задачи, плохо ложащиеся на таблицы.</figcaption>
</figure>

<p>В 2000–2010-х веб-сервисы столкнулись с объёмами и паттернами доступа, где классический «один большой SQL-сервер» становился узким местом: горизонтальное масштабирование, полуструктурированные документы, кэш с миллионами ключей, графовые рекомендации. Появились системы вроде MongoDB, Cassandra, Redis, Neo4j — разные по устройству, объединённые маркетинговым ярлыком <strong>Not Only SQL</strong>.</p>
<hr />

<h3>8.2. Четыре семейства</h3>
<figure class="figure">
  <img src="images/l08_02_four_types.svg" alt="Document Key-Value Wide-column Graph">
  <figcaption>Рис. 2. Четыре базовых семейства; реальные продукты иногда смешивают черты.</figcaption>
</figure>

<table>
<thead>
<tr><th>Семейство</th><th>Единица данных</th><th>Сильные стороны</th><th>Примеры</th></tr>
</thead>
<tbody>
<tr><td><strong>Document</strong></td><td>JSON/BSON-документ</td><td>Гибкая схема, чтение «как объект»</td><td>MongoDB, Couchbase</td></tr>
<tr><td><strong>Key-Value</strong></td><td>ключ → значение</td><td>Простота, скорость, кэш</td><td>Redis, Memcached, DynamoDB*</td></tr>
<tr><td><strong>Wide-column</strong></td><td>строка с гибкими колонками</td><td>Огромный write/scale</td><td>Cassandra, HBase, Scylla</td></tr>
<tr><td><strong>Graph</strong></td><td>узлы и рёбра</td><td>Обходы связей</td><td>Neo4j, Amazon Neptune</td></tr>
</tbody>
</table>
<p><small>* DynamoDB часто относят к key-value с документными возможностями.</small></p>
<hr />

<h3>8.3. Документные хранилища</h3>
<figure class="figure">
  <img src="images/l08_03_document.svg" alt="Пример JSON-документа студента">
  <figcaption>Рис. 3. Документ может вкладывать массивы и вложенные объекты — меньше JOIN при чтении агрегата.</figcaption>
</figure>

<p>Коллекция документов ≈ «таблица», но у разных документов набор полей может отличаться. Это удобно, когда структура эволюционирует или объект естественно вложен (заказ с позициями).</p>
<p><strong>Цена:</strong> дублирование данных вместо нормализации; сложные кросс-агрегатные запросы и строгие связи «как FK» слабее или делаются вручную в приложении. Транзакции между документами исторически были ограничены (сейчас у MongoDB есть multi-document transactions — с оговорками по производительности и шаarding).</p>
<hr />

<h3>8.4. Key-Value</h3>
<figure class="figure">
  <img src="images/l08_04_keyvalue.svg" alt="Ключ и значение">
  <figcaption>Рис. 4. Модель «дай значение по ключу» — основа кэшей и сессий.</figcaption>
</figure>

<p>Redis часто используют <em>рядом</em> с реляционной БД: кэш страниц, rate limit, очереди, pub/sub, временные блокировки. Данные могут быть эфемерными (TTL). Это не замена системе учёта денег — это ускоритель и координатор.</p>
<hr />

<h3>8.5. Wide-column и графы (кратко)</h3>
<p><strong>Wide-column</strong> (Cassandra): проектирование «от запросов» (query-first). Отлично масштабируется запись и чтение по ключу раздела; плохо подходит тем, кто ждёт произвольный SQL и строгий ACID на всём кластере.</p>
<p><strong>Graph:</strong> когда главный вопрос — «кто с кем связан на глубине N» (соцсеть, fraud, зависимости пакетов). В реляционной БД глубокие рекурсивные JOIN возможны, но графовая СУБД заточена под такие обходы.</p>
<hr />

<h3>8.6. ACID, BASE и CAP</h3>
<figure class="figure">
  <img src="images/l08_05_cap.svg" alt="Треугольник CAP">
  <figcaption>Рис. 5. Упрощённый CAP: при сетевом разделении распределённая система выбирает приоритеты.</figcaption>
</figure>

<p>Реляционные СУБД на одном узле дают сильный ACID. Многие NoSQL-кластеры делают упор на <strong>доступность и масштаб</strong>, предлагая <strong>событийную согласованность (eventual consistency)</strong>: «скоро все реплики совпадут», но не «прямо сейчас везде одинаково».</p>
<p><strong>BASE</strong> (Basically Available, Soft state, Eventual consistency) — лозунг, противоположный по духу строгому ACID. На практике спектр шире: у продуктов есть настраиваемые уровни согласованности, кворумы чтения/записи, транзакции в ограниченном объёме.</p>
<p>CAP — учебная рамка, не приговор продукту. Важно понимать: <em>распределённость всегда несёт компромиссы</em>; читайте, что гарантирует ваша СУБД при сбое узла и разрыве сети.</p>
<hr />

<h3>8.7. Когда выбирать что</h3>
<figure class="figure">
  <img src="images/l08_06_when.svg" alt="Реляционная vs NoSQL эвристика">
  <figcaption>Рис. 6. Эвристика выбора; часто в одной системе живут оба мира (polyglot persistence).</figcaption>
</figure>

<ul>
<li>Учёт, платежи, склад с жёсткими инвариантами → реляционная СУБД.</li>
<li>Профиль пользователя как JSON, каталог с частой сменой полей → document.</li>
<li>Кэш, сессии, лимиты → Redis (часто <em>дополнение</em>).</li>
<li>Телеметрия огромного объёма с простыми ключами доступа → wide-column / time-series.</li>
<li>Рекомендации и сеть связей → graph или специализированный поиск (Elasticsearch — отдельная история: поисковый движок, не классический OLTP).</li>
</ul>
<p><strong>Антипаттерн:</strong> выбрать MongoDB «потому что модно», а потом мучительно имитировать сложные JOIN и отчётность, которую SQL делал бы проще.</p>
<hr />

<h3>8.8. Polyglot persistence</h3>
<p>Современные системы часто комбинируют: PostgreSQL как система записи правды, Redis как кэш, Elasticsearch для поиска, S3 для файлов. Это увеличивает сложность эксплуатации (несколько бэкапов, согласованность между хранилищами). Паттерны вроде outbox/CDC помогают синхронизировать без «распределённого 2PC на всё».</p>
<hr />

<h3>8.9. Связь с Java</h3>
<p>Для каждого семейства — свой драйвер/клиент: MongoDB Java Driver / Spring Data MongoDB, Lettuce/Jedis для Redis, DataStax для Cassandra, Neo4j driver. Spring Data унифицирует репозитории, но <em>модель данных</em> всё равно разная: забытый N+1 в Mongo или hot partition в Cassandra — не лечатся аннотациями.</p>
<p>Маппинг «документ ↔ Java-класс» проще, чем ORM к нормализованной схеме, но эволюция схемы документов требует дисциплины версий полей в коде.</p>
<hr />

<h3>8.10. Углублённый уровень: для Middle/Senior</h3>
<p><strong>1. Моделирование от запросов.</strong> В Cassandra/DynamoDB схема = access patterns; «сначала ER, потом запросы» часто ломается.</p>
<p><strong>2. Идемпотентность и версии.</strong> При eventual consistency нужны векторы версий, last-write-wins или CRDT — иначе «потерянные» обновления.</p>
<p><strong>3. Транзакции в документных СУБД.</strong> Есть, но дороже и с лимитами по шардам; не копируйте слепо банковский сценарий «как в Postgres».</p>
<p><strong>4. NewSQL / распределённый SQL.</strong> CockroachDB, Yugabyte, Spanner — пытаются дать SQL+ACID на кластере; это уже следующий виток, не «классический NoSQL».</p>
<p><strong>5. Операционка.</strong> Шардирование, ребаланс, TTL, компактификация — часть модели; без SRE-культуры NoSQL-кластер больнее монолитного Postgres.</p>
<hr />

<h3>8.11. Основные термины этой темы</h3>
<table>
<thead>
<tr><th>Термин</th><th>Значение</th></tr>
</thead>
<tbody>
<tr><td>NoSQL / Not Only SQL</td><td>Системы с нереляционной (или иной) моделью данных</td></tr>
<tr><td>Document store</td><td>Хранение JSON/BSON-документов</td></tr>
<tr><td>Key-value store</td><td>Доступ по ключу к значению</td></tr>
<tr><td>Wide-column store</td><td>Таблица с гибкими колонками / партициями</td></tr>
<tr><td>Graph database</td><td>Узлы и связи как основные сущности</td></tr>
<tr><td>Eventual consistency</td><td>Согласованность «со временем»</td></tr>
<tr><td>BASE</td><td>Доступность и мягкое состояние vs строгий ACID</td></tr>
<tr><td>CAP</td><td>Consistency / Availability / Partition tolerance</td></tr>
<tr><td>Polyglot persistence</td><td>Несколько типов хранилищ в одной системе</td></tr>
<tr><td>Sharding</td><td>Горизонтальное разбиение данных по узлам</td></tr>
</tbody>
</table>
<hr />

<h3>8.12. Краткое резюме</h3>
<ul>
<li>NoSQL — разные модели под масштаб, гибкость схемы и спецзадачи, а не универсальная замена SQL.</li>
<li>Главные семейства: document, key-value, wide-column, graph.</li>
<li>Документы удобны для агрегатов; key-value — для кэша и простого доступа; графы — для связей.</li>
<li>Распределённость несёт компромиссы согласованности (CAP/BASE как ориентир).</li>
<li>Часто лучший ответ — комбинация реляционной БД и специализированных хранилищ.</li>
</ul>

      <div class="next-topic">
        <em>Следующая тема:</em> <strong>Database Management Systems</strong> — что такое СУБД как продукт: роли, каталог, журналы, бэкапы, популярные системы и как выбирать.
      </div>
"""

src = SRC.read_text(encoding="utf-8")
head = src[: src.index("<body>")]
head = head.replace(
    "Database Fundamentals — Lesson 1",
    "NoSQL Databases — Lesson 8",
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
