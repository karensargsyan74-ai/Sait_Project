# -*- coding: utf-8 -*-
"""Assemble RU lesson M4 L05 Transactions from L01 shell."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "lessons" / "004 Database" / "RU" / "01_database_fundamentals.html"
OUT = ROOT / "lessons" / "004 Database" / "RU" / "05_transactions.html"

BODY = r"""
      <h1>Модуль 4: Базы данных</h1>
      <h2>Транзакции<br><span style="font-size:20px; font-weight:400; color:var(--ink-soft);">Transactions</span></h2>

<p>Модель данных и SQL описывают <em>что</em> хранить и <em>как</em> читать/писать. Транзакции отвечают на другой вопрос: как сделать так, чтобы несколько шагов выглядели как <strong>одна надёжная операция</strong> — даже при сбое, параллельных пользователях и перезапуске сервера.</p>
<p>Цель урока — понять ACID, COMMIT/ROLLBACK, уровни изоляции и типичные аномалии параллелизма, а также как это выглядит в JDBC/Spring. Без этого легко получить «пропавшие деньги», двойные списания или отчёты, которые сами себе противоречат.</p>
<hr />

<h3>5.1. Зачем нужна транзакция</h3>
<figure class="figure">
  <img src="images/l05_01_unit_of_work.svg" alt="Перевод как единица работы">
  <figcaption>Рис. 1. Классический пример: перевод средств — два UPDATE, которые должны быть атомарны.</figcaption>
</figure>

<p>Представьте перевод 100 с счёта A на счёт B:</p>
<ol>
<li>списать 100 у A;</li>
<li>зачислить 100 на B.</li>
</ol>
<p>Если после шага 1 процесс упал, без транзакции деньги «исчезли». Если шаг 2 выполнился дважды из-за повтора запроса — появились лишние. Транзакция объединяет шаги в <strong>единицу работы (unit of work)</strong>: либо все подтверждены, либо система возвращается к исходному согласованному состоянию.</p>
<hr />

<h3>5.2. ACID</h3>
<figure class="figure">
  <img src="images/l05_02_acid.svg" alt="Свойства ACID">
  <figcaption>Рис. 2. Atomicity, Consistency, Isolation, Durability — ориентир качества транзакционной СУБД.</figcaption>
</figure>

<table>
<thead>
<tr><th>Свойство</th><th>Смысл на практике</th></tr>
</thead>
<tbody>
<tr><td><strong>Atomicity</strong></td><td>Все изменения транзакции принимаются целиком или откатываются целиком</td></tr>
<tr><td><strong>Consistency</strong></td><td>После COMMIT данные удовлетворяют ограничениям (PK, FK, CHECK…) и инвариантам, которые вы заложили</td></tr>
<tr><td><strong>Isolation</strong></td><td>Параллельные транзакции не должны «ломать» друг другу семантику (степень защиты задаётся уровнем изоляции)</td></tr>
<tr><td><strong>Durability</strong></td><td>Подтверждённый COMMIT не должен пропасть из-за сбоя питания/процесса (журнал/WAL и т.п.)</td></tr>
</tbody>
</table>
<p><strong>Важно:</strong> Consistency в ACID — не «бизнес всегда прав», а «СУБД не оставит базу в состоянии, нарушающем объявленные правила». Бизнес-инварианты («сумма балансов не меняется») вы обеспечиваете <em>логикой транзакции</em> + ограничениями.</p>
<hr />

<h3>5.3. BEGIN, COMMIT, ROLLBACK</h3>
<figure class="figure">
  <img src="images/l05_03_commit_rollback.svg" alt="COMMIT и ROLLBACK">
  <figcaption>Рис. 3. Успех фиксируется COMMIT; ошибка или явная отмена — ROLLBACK.</figcaption>
</figure>

<pre><code>BEGIN;                          -- старт транзакции (диалектно)
UPDATE accounts SET balance = balance - 100 WHERE id = 1;
UPDATE accounts SET balance = balance + 100 WHERE id = 2;
COMMIT;                         -- зафиксировать

-- или при проблеме:
ROLLBACK;                       -- отменить все шаги с BEGIN</code></pre>

<p>В многих клиентах по умолчанию включён <strong>autocommit</strong>: каждый оператор — своя крошечная транзакция. Для составной бизнес-операции autocommit выключают и явно управляют границей транзакции.</p>
<p><strong>Savepoint</strong> — частичная точка отката внутри длинной транзакции: можно отменить кусок, не откатывая всё с самого начала. Полезно редко; злоупотребление усложняет код.</p>
<hr />

<h3>5.4. Что видно другим до COMMIT</h3>
<p>Пока транзакция не зафиксирована, её изменения — «черновик». Видят ли их другие сессии — зависит от <strong>уровня изоляции</strong> и реализации СУБД. На строгих уровнях чужие незакоммиченные данные не читают (нет dirty read). После COMMIT изменения становятся частью общего состояния (с оговорками кэшей приложения и реплик — об этом в углублённом блоке).</p>
<hr />

<h3>5.5. Аномалии параллелизма</h3>
<figure class="figure">
  <img src="images/l05_04_anomalies.svg" alt="Dirty read, non-repeatable read, phantom">
  <figcaption>Рис. 4. Три классические аномалии, от которых защищают уровни изоляции.</figcaption>
</figure>

<ul>
<li><strong>Dirty read</strong> — прочитали данные, которые другая транзакция ещё может откатить.</li>
<li><strong>Non-repeatable read</strong> — в рамках одной вашей транзакции повторное чтение той же строки дало другое значение (кто-то успел закоммитить UPDATE).</li>
<li><strong>Phantom read</strong> — повторный SELECT по условию вернул другой <em>набор</em> строк (появились/исчезли строки из-за чужого INSERT/DELETE).</li>
</ul>
<p>Есть и более тонкие эффекты (write skew и др.) — их ловят самые строгие режимы или явные блокировки/ограничения.</p>
<hr />

<h3>5.6. Уровни изоляции</h3>
<figure class="figure">
  <img src="images/l05_05_isolation.svg" alt="Уровни изоляции SQL">
  <figcaption>Рис. 5. Чем строже уровень, тем меньше сюрпризов от параллелизма — и тем выше цена.</figcaption>
</figure>

<table>
<thead>
<tr><th>Уровень</th><th>Типичная защита</th><th>Комментарий</th></tr>
</thead>
<tbody>
<tr><td>READ UNCOMMITTED</td><td>почти ничего</td><td>на практике почти не используют</td></tr>
<tr><td>READ COMMITTED</td><td>нет dirty read</td><td>частый default (PostgreSQL, Oracle…)</td></tr>
<tr><td>REPEATABLE READ</td><td>+ стабильнее повтор строк</td><td>default в MySQL InnoDB; нюансы фантомов зависят от СУБД</td></tr>
<tr><td>SERIALIZABLE</td><td>максимально «как по очереди»</td><td>больше конфликтов, возможны сериализационные ошибки → retry</td></tr>
</tbody>
</table>
<p>Выбор уровня — компромисс <strong>корректность ↔ пропускная способность</strong>. Для перевода денег часто достаточно READ COMMITTED + правильные UPDATE/проверки баланса; для сложной аналитики «снимок на момент» — выше. Не ставьте SERIALIZABLE «на всякий случай» без измерения — можно получить лавину отказов.</p>
<hr />

<h3>5.7. Блокировки и взаимоблокировки (обзор)</h3>
<p>СУБД защищает изоляцию через <strong>блокировки</strong> (locks) и/или <strong>версионность строк (MVCC)</strong>. Блокировки бывают разделяемые (чтение) и исключительные (запись). Если транзакция A ждёт ресурс B, а B ждёт A — получается <strong>deadlock</strong>. СУБД обычно убивает одну из транзакций; приложение должно быть готово к повтору.</p>
<p>Практические советы:</p>
<ul>
<li>держите транзакции <strong>короткими</strong>;</li>
<li>берите блокировки в <strong>одинаковом порядке</strong> (сначала счёт с меньшим id и т.п.);</li>
<li>не держите открытую транзакцию, пока ждёте пользователя или HTTP-ответ снаружи.</li>
</ul>
<hr />

<h3>5.8. Транзакции в Java</h3>
<figure class="figure">
  <img src="images/l05_06_java_tx.svg" alt="JDBC commit rollback">
  <figcaption>Рис. 6. В JDBC граница транзакции — на Connection; в Spring часто декларативно через @Transactional.</figcaption>
</figure>

<pre><code>conn.setAutoCommit(false);
try {
    // несколько PreparedStatement.executeUpdate()
    conn.commit();
} catch (SQLException e) {
    conn.rollback();
    throw e;
} finally {
    conn.setAutoCommit(true);
}</code></pre>

<p>В Spring типичный стиль:</p>
<pre><code>@Transactional
public void transfer(long fromId, long toId, BigDecimal amount) {
    // вызовы репозиториев — одна транзакция на метод (по умолчанию)
}</code></pre>
<p>Нюансы, которые ломают новичков: вызов <code>@Transactional</code>-метода из того же класса <em>мимо прокси</em> не открывает транзакцию; checked-исключения по умолчанию могут не откатывать — смотрите настройки <code>rollbackFor</code>. Граница транзакции должна совпадать с границей <em>бизнес-операции</em>, а не с каждым мелким SQL.</p>
<hr />

<h3>5.9. Углублённый уровень: для Middle/Senior</h3>
<p><strong>1. MVCC.</strong> PostgreSQL и другие дают читателям снимок, не блокируя писателей так агрессивно, как чистые lock-based системы. Отсюда вакуум/очистка старых версий и сюрпризы вроде long-running транзакций, мешающих очистке.</p>
<p><strong>2. Optimistic vs pessimistic locking.</strong> Версия строки (<code>@Version</code>) и повтор при конфликте vs <code>SELECT … FOR UPDATE</code>. Выбор зависит от частоты конфликтов.</p>
<p><strong>3. Идемпотентность.</strong> Повтор HTTP-запроса не должен дважды провести платёж: ключ идемпотентности, уникальные ограничения, «сначала запись намерения».</p>
<p><strong>4. Outbox / саги.</strong> Между БД и очередью нет общей ACID-транзакции «бесплатно». Паттерн transactional outbox или саги компенсируют распределённость.</p>
<p><strong>5. XA / 2PC.</strong> Распределённые транзакции между двумя ресурсами тяжелы и хрупки; в микросервисах чаще избегают, чем внедряют.</p>
<p><strong>6. Read replicas.</strong> Чтение с реплики может отставать (replication lag) — это уже не классическая изоляция одной primary-БД.</p>
<hr />

<h3>5.10. Основные термины этой темы</h3>
<table>
<thead>
<tr><th>Термин</th><th>Значение</th></tr>
</thead>
<tbody>
<tr><td>Transaction</td><td>Логическая единица работы над данными</td></tr>
<tr><td>ACID</td><td>Atomicity, Consistency, Isolation, Durability</td></tr>
<tr><td>COMMIT / ROLLBACK</td><td>Зафиксировать / откатить изменения</td></tr>
<tr><td>Autocommit</td><td>Каждый оператор — отдельная транзакция</td></tr>
<tr><td>Isolation level</td><td>Степень изоляции параллельных транзакций</td></tr>
<tr><td>Dirty / non-repeatable / phantom</td><td>Аномалии параллельного доступа</td></tr>
<tr><td>Lock / deadlock</td><td>Блокировка / взаимная блокировка</td></tr>
<tr><td>MVCC</td><td>Многоверсионный контроль конкуренции</td></tr>
<tr><td>@Transactional</td><td>Декларативная транзакция (Spring и аналоги)</td></tr>
</tbody>
</table>
<hr />

<h3>5.11. Краткое резюме</h3>
<ul>
<li>Транзакция делает несколько шагов одной атомарной операцией.</li>
<li>ACID — целевые свойства надёжной работы с данными.</li>
<li>COMMIT фиксирует, ROLLBACK отменяет; без явной границы легко получить частичные обновления.</li>
<li>Уровни изоляции ограничивают dirty / non-repeatable / phantom ценой производительности.</li>
<li>Держите транзакции короткими; готовьтесь к deadlock и retry.</li>
<li>В Java управляйте границей через JDBC или @Transactional так, чтобы она совпадала с бизнес-операцией.</li>
</ul>

      <div class="next-topic">
        <em>Следующая тема:</em> <strong>Indexes</strong> — как СУБД ускоряет поиск: B-Tree,选择性чность, цена записи и когда индекс вредит.
      </div>
"""

src = SRC.read_text(encoding="utf-8")
head = src[: src.index("<body>")]
head = head.replace(
    "Database Fundamentals — Lesson 1",
    "Transactions — Lesson 5",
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
