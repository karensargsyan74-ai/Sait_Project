# -*- coding: utf-8 -*-
"""Assemble RU lesson M5 L07 Concurrency Control."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "lessons" / "004 Database" / "RU" / "01_database_fundamentals.html"
OUT_DIR = ROOT / "lessons" / "005 Operating Systems Multithreading" / "RU"
OUT = OUT_DIR / "07_concurrency_control.html"

BODY = r"""
      <h1>Модуль 5: ОС и многопоточность</h1>
      <h2>Управление конкурентным доступом<br><span style="font-size:20px; font-weight:400; color:var(--ink-soft);">Concurrency Control</span></h2>

<p>В уроке про синхронизацию мы научились защищать критические секции. <strong>Concurrency control</strong> — более широкий взгляд: как организовать совместную работу потоков так, чтобы система оставалась корректной <em>и</em> живой — без голодания, livelock и бесконечных retry.</p>
<p>Цель урока — стратегии (пессимизм/оптимизм), координаторы (<code>Latch</code>, <code>Barrier</code>, <code>Semaphore</code>), starvation/livelock и практические правила выбора механизма. Пулы потоков и современные фреймворки — следующие темы.</p>
<hr />

<h3>7.1. Что контролируем</h3>
<p>Конкурентный доступ — это не только «поставить synchronized». Это набор решений:</p>
<ul>
<li>нужно ли вообще разделять изменяемые данные;</li>
<li>блокировать заранее или проверять конфликт потом;</li>
<li>сколько участников могут быть «внутри» ресурса одновременно;</li>
<li>как стартовать/финишировать фазы параллельного алгоритма;</li>
<li>что делать при повторяющихся конфликтах (backoff, abort, очередь).</li>
</ul>
<hr />

<h3>7.2. Пессимистичный и оптимистичный контроль</h3>
<figure class="figure">
  <img src="images/l07_01_pes_opt.svg" alt="Pessimistic vs optimistic">
  <figcaption>Рис. 1. Lock заранее vs работа + проверка версии/CAS с повтором.</figcaption>
</figure>

<table>
<thead>
<tr><th>Подход</th><th>Идея</th><th>Когда уместен</th></tr>
</thead>
<tbody>
<tr><td><strong>Pessimistic</strong></td><td>Сначала замок, потом изменение</td><td>Частые конфликты, сложный инвариант</td></tr>
<tr><td><strong>Optimistic</strong></td><td>Изменение без замка, commit если версия та же</td><td>Редкие конфликты, короткие обновления</td></tr>
</tbody>
</table>
<p>В Java: пессимизм — <code>synchronized</code>/<code>ReentrantLock</code>; оптимизм — <code>Atomic*</code>, <code>compareAndSet</code>, иногда version-поле вручную. В БД та же идея: <code>SELECT FOR UPDATE</code> vs version column / optimistic locking в JPA.</p>
<hr />

<h3>7.3. Starvation</h3>
<figure class="figure">
  <img src="images/l07_02_starvation.svg" alt="Starvation">
  <figcaption>Рис. 2. Низкоприоритетный или «неудачливый» поток почти не получает ресурс.</figcaption>
</figure>

<p><strong>Starvation</strong> — поток формально жив, но практически не прогрессирует: замки всегда забирают другие, fair-очередь не включена, писатели голодают при сплошных читателях (или наоборот).</p>
<p>Митигации: fair <code>ReentrantLock(true)</code> (цена — throughput), ограничение времени удержания замка, отдельные квоты, избегание бесконечного предпочтения одной роли.</p>
<hr />

<h3>7.4. Livelock</h3>
<figure class="figure">
  <img src="images/l07_03_livelock.svg" alt="Livelock">
  <figcaption>Рис. 3. Потоки активно уступают друг другу и крутятся без полезного результата.</figcaption>
</figure>

<p>В отличие от deadlock, при livelock потоки <em>не спят навсегда</em> — они постоянно меняют состояние, но система не движется вперёд (два человека в коридоре всё время шагают в одну сторону).</p>
<p>Типичный рецепт: случайная задержка (exponential backoff + jitter), лимит попыток, затем эскалация к пессимистичному замку или отказ с ошибкой.</p>
<hr />

<h3>7.5. Координация без «бизнесового» замка</h3>
<figure class="figure">
  <img src="images/l07_04_latch_barrier.svg" alt="Latch и Barrier">
  <figcaption>Рис. 4. Latch — одноразовый «открой ворота»; Barrier — встреча N потоков в фазе.</figcaption>
</figure>

<pre><code>CountDownLatch ready = new CountDownLatch(workers);
CountDownLatch start = new CountDownLatch(1);

// каждый worker:
ready.countDown();
start.await();
doWork();

// main:
ready.await();   // все на старте
start.countDown(); // сигнал «поехали»</code></pre>

<pre><code>CyclicBarrier barrier = new CyclicBarrier(4, () -&gt; mergePhase());
// каждый поток:
computePart();
barrier.await(); // ждём остальных, затем следующая фаза</code></pre>

<p><code>Phaser</code> обобщает барьеры на динамическое число участников. Не используйте эти примитивы там, где достаточно очереди задач — они для явной синхронизации фаз.</p>
<hr />

<h3>7.6. Semaphore: лимит одновременности</h3>
<figure class="figure">
  <img src="images/l07_05_semaphore.svg" alt="Semaphore permits">
  <figcaption>Рис. 5. Только N потоков держат permit; остальные ждут acquire.</figcaption>
</figure>

<pre><code>Semaphore dbPermits = new Semaphore(10); // не больше 10 одновременных
dbPermits.acquire();
try {
    queryDatabase();
} finally {
    dbPermits.release();
}</code></pre>

<p>Семафор не «владеет» данными как монитор объекта — он ограничивает <em>число</em> участников. Удобно для пула соединений, ограничения параллельных загрузок, простого rate limiting (с оговорками).</p>
<hr />

<h3>7.7. Стратегии: от простого к сложному</h3>
<figure class="figure">
  <img src="images/l07_06_strategies.svg" alt="Стратегии concurrency control">
  <figcaption>Рис. 6. Изоляция state → иммутабельность → координация → квоты.</figcaption>
</figure>

<ol>
<li><strong>Уберите shared mutable state</strong> — thread-local, message passing, очередь задач.</li>
<li><strong>Иммутабельность</strong> — новая версия объекта вместо правки на месте.</li>
<li><strong>Готовые concurrent-структуры</strong> — <code>ConcurrentHashMap</code>, <code>BlockingQueue</code>.</li>
<li><strong>Узкий замок / атомик</strong> — только вокруг инварианта.</li>
<li><strong>Ограничение конкуренции</strong> — семафор, размер пула, bulkhead.</li>
</ol>
<p>Чем раньше в списке остановитесь — тем проще жизнь.</p>
<hr />

<h3>7.8. Concurrency control и базы данных</h3>
<p>Идеи рифмуются с модулем БД:</p>
<ul>
<li>пессимистичные / оптимистичные блокировки строк;</li>
<li>уровни изоляции ↔ насколько «страшно» видеть чужие незавершённые эффекты;</li>
<li>deadlock detection в СУБД ↔ порядок захвата замков в Java.</li>
</ul>
<p>Частая ошибка: долгая бизнес-логика в Java, держа открытой транзакцию БД и замок в куче — расширяете окно конфликтов сразу в двух мирах.</p>
<hr />

<h3>7.9. Углублённый уровень: для Middle/Senior</h3>
<p><strong>1. Fairness vs throughput.</strong> Честные замки снижают starvation, но увеличивают накладные расходы.</p>
<p><strong>2. Priority inversion.</strong> Низкий приоритет держит замок, нужный высокому — лечится наследованием приоритета / осторожным дизайном (в Java приоритеты слабые).</p>
<p><strong>3. StampedLock / optimistic read.</strong> Короткий optimistic read с валидацией stamp; при сомнении — pessimistic read lock.</p>
<p><strong>4. Confinement.</strong> Данные живут в одном потоке (UI thread, actor, Netty event loop) — контроль через дисциплину, не через lock.</p>
<p><strong>5. Backpressure.</strong> Ограниченные очереди и отказ/блокировка производителя — тоже concurrency control на уровне системы.</p>
<hr />

<h3>7.10. Основные термины этой темы</h3>
<table>
<thead>
<tr><th>Термин</th><th>Значение</th></tr>
</thead>
<tbody>
<tr><td>Concurrency control</td><td>Управление корректным совместным доступом</td></tr>
<tr><td>Pessimistic / optimistic locking</td><td>Замок заранее / проверка конфликта потом</td></tr>
<tr><td>Starvation</td><td>Поток систематически не получает ресурс</td></tr>
<tr><td>Livelock</td><td>Активная работа без прогресса</td></tr>
<tr><td>CountDownLatch</td><td>Одноразовый барьер по счётчику событий</td></tr>
<tr><td>CyclicBarrier / Phaser</td><td>Синхронизация фаз между потоками</td></tr>
<tr><td>Semaphore</td><td>Ограничение числа одновременных доступов</td></tr>
<tr><td>Backoff</td><td>Пауза/jitter перед повтором при конфликте</td></tr>
<tr><td>Thread confinement</td><td>Данные принадлежат одному потоку</td></tr>
</tbody>
</table>
<hr />

<h3>7.11. Краткое резюме</h3>
<ul>
<li>Concurrency control — шире, чем один synchronized: стратегии, квоты, координация фаз.</li>
<li>Пессимизм и оптимизм выбирают по частоте конфликтов.</li>
<li>Starvation и livelock — «система жива, но толку мало»; нужны fairness, backoff, лимиты.</li>
<li>Latch/Barrier/Semaphore — готовые координаторы; семафор ограничивает параллелизм ресурса.</li>
<li>Лучший контроль — меньше разделяемого изменяемого состояния.</li>
</ul>

      <div class="next-topic">
        <em>Следующая тема:</em> <strong>Thread Pools</strong> — зачем пул вместо new Thread, очереди задач, размеры пула и типовые политики отказа.
      </div>
"""

src = SRC.read_text(encoding="utf-8")
head = src[: src.index("<body>")]
head = head.replace(
    "Database Fundamentals — Lesson 1",
    "Concurrency Control — Lesson 7",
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
