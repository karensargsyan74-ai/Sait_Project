# -*- coding: utf-8 -*-
"""Assemble RU lesson M5 L08 Thread Pools."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "lessons" / "004 Database" / "RU" / "01_database_fundamentals.html"
OUT_DIR = ROOT / "lessons" / "005 Operating Systems Multithreading" / "RU"
OUT = OUT_DIR / "08_thread_pools.html"

BODY = r"""
      <h1>Модуль 5: ОС и многопоточность</h1>
      <h2>Пулы потоков<br><span style="font-size:20px; font-weight:400; color:var(--ink-soft);">Thread Pools</span></h2>

<p>Создавать <code>new Thread</code> на каждую мелкую задачу — дорого и опасно под нагрузкой. <strong>Пул потоков</strong> держит ограниченный набор рабочих потоков и очередь задач: потоки переиспользуются, параллелизм контролируется, перегрузка обрабатывается политикой отказа.</p>
<p>Цель урока — понять устройство <code>ThreadPoolExecutor</code>, фабрики <code>Executors</code>, выбор размера пула, rejection policies и корректный shutdown. Современные фреймворки (и virtual threads) — в следующем уроке; база — здесь.</p>
<hr />

<h3>8.1. Зачем нужен пул</h3>
<figure class="figure">
  <img src="images/l08_01_why_pool.svg" alt="Без пула и с пулом">
  <figcaption>Рис. 1. Пул ограничивает число потоков и ставит задачи в очередь вместо бесконечного порождения Thread.</figcaption>
</figure>

<p>Плюсы пула:</p>
<ul>
<li>переиспользование потоков (нет thrashing на создание/уничтожение);</li>
<li>верхняя граница параллелизма → предсказуемее CPU и память;</li>
<li>очередь сглаживает пики;</li>
<li>единая точка мониторинга и остановки.</li>
</ul>
<hr />

<h3>8.2. Как устроен ThreadPoolExecutor</h3>
<figure class="figure">
  <img src="images/l08_02_architecture.svg" alt="submit очередь workers">
  <figcaption>Рис. 2. Задачи приходят через submit, ждут в очереди, исполняются workers.</figcaption>
</figure>

<p>Ключевые параметры:</p>
<ul>
<li><strong>corePoolSize</strong> — базовое число потоков;</li>
<li><strong>maximumPoolSize</strong> — потолок при росте нагрузки (зависит от типа очереди);</li>
<li><strong>keepAliveTime</strong> — как долго лишний поток может простаивать;</li>
<li><strong>workQueue</strong> — куда класть задачи;</li>
<li><strong>threadFactory</strong> — имена, daemon, UncaughtExceptionHandler;</li>
<li><strong>RejectedExecutionHandler</strong> — что делать, когда принять нельзя.</li>
</ul>
<p>Упрощённая логика: если потоков &lt; core — создать; иначе в очередь; если очередь полна и потоков &lt; max — создать ещё; иначе — reject.</p>
<hr />

<h3>8.3. Фабрики Executors</h3>
<figure class="figure">
  <img src="images/l08_03_factory.svg" alt="Типы Executors">
  <figcaption>Рис. 3. Готовые фабрики удобны для старта; в проде часто конфигурируют ThreadPoolExecutor явно.</figcaption>
</figure>

<pre><code>ExecutorService fixed = Executors.newFixedThreadPool(8);
ExecutorService cached = Executors.newCachedThreadPool(); // осторожно: может разрастись
ExecutorService single = Executors.newSingleThreadExecutor();
ScheduledExecutorService sched = Executors.newScheduledThreadPool(2);

fixed.submit(() -&gt; doWork());
Future&lt;Integer&gt; f = fixed.submit(() -&gt; compute());</code></pre>

<p><strong>Ловушка:</strong> <code>newFixedThreadPool</code> использует <em>неограниченную</em> очередь — при завале задач растёт память, а не число потоков. Для продакшена часто задают <code>ArrayBlockingQueue</code> фиксированной ёмкости и явную rejection policy.</p>
<hr />

<h3>8.4. Политики отказа</h3>
<figure class="figure">
  <img src="images/l08_04_rejection.svg" alt="Rejection policies">
  <figcaption>Рис. 4. Четыре стандартных политики, когда пул и очередь не принимают задачу.</figcaption>
</figure>

<table>
<thead>
<tr><th>Политика</th><th>Поведение</th></tr>
</thead>
<tbody>
<tr><td>AbortPolicy (default)</td><td><code>RejectedExecutionException</code></td></tr>
<tr><td>CallerRunsPolicy</td><td>Задачу выполняет вызывающий поток (естественный backpressure)</td></tr>
<tr><td>DiscardPolicy</td><td>Тихо выбросить задачу</td></tr>
<tr><td>DiscardOldestPolicy</td><td>Выкинуть самую старую в очереди и попробовать снова</td></tr>
</tbody>
</table>
<p>Выбор — продуктовое решение: лучше явный отказ клиенту, чем молчаливая потеря работы.</p>
<hr />

<h3>8.5. Как выбирать размер</h3>
<figure class="figure">
  <img src="images/l08_05_sizing.svg" alt="CPU-bound vs I/O-bound">
  <figcaption>Рис. 5. Для CPU-bound держитесь около числа ядер; для I/O-bound потоков обычно больше.</figcaption>
</figure>

<p>Ориентиры (не догма):</p>
<ul>
<li><strong>CPU-bound:</strong> ≈ <code>Runtime.getRuntime().availableProcessors()</code> (иногда N+1);</li>
<li><strong>I/O-bound:</strong> больше N, потому что потоки часто ждут; формула вида <code>N * (1 + wait/compute)</code> — грубая оценка;</li>
<li>учитывайте лимиты контейнера (CPU quota) и другие пулы на той же JVM (HTTP, DB, scheduler).</li>
</ul>
<p>Смотрите длину очереди, latency, CPU utilization. Слишком большой пул → context switch и память; слишком маленький → простаивающие ядра и растущая очередь.</p>
<hr />

<h3>8.6. Future, invokeAll, таймауты</h3>
<pre><code>Future&lt;String&gt; future = pool.submit(() -&gt; fetch());
String value = future.get(2, TimeUnit.SECONDS); // с таймаутом

List&lt;Future&lt;Integer&gt;&gt; all = pool.invokeAll(tasks, 5, TimeUnit.SECONDS);</code></pre>
<p><code>get()</code> без таймаута может зависнуть навсегда. Отмена: <code>future.cancel(true)</code> шлёт interrupt — задача должна его уважать (урок про Thread Management).</p>
<hr />

<h3>8.7. Корректное завершение</h3>
<figure class="figure">
  <img src="images/l08_06_shutdown.svg" alt="shutdown await shutdownNow">
  <figcaption>Рис. 6. Сначала мягкая остановка, ожидание, затем принудительный interrupt при необходимости.</figcaption>
</figure>

<pre><code>pool.shutdown();
if (!pool.awaitTermination(30, TimeUnit.SECONDS)) {
    pool.shutdownNow();
    pool.awaitTermination(10, TimeUnit.SECONDS);
}</code></pre>
<p>Не бросайте пул «как есть» при остановке Spring-контекста — user-потоки удержат JVM или оставят висящие задачи.</p>
<hr />

<h3>8.8. Практические правила</h3>
<ol>
<li>Именуйте потоки через ThreadFactory — иначе дампы бесполезны.</li>
<li>Разные типы работы — разные пулы (изолируйте CPU от блокирующего I/O).</li>
<li>Ограничивайте очередь; решайте заранее, что делать при переполнении.</li>
<li>Не блокируйте поток пула долгим ожиданием без нужды (особенно common ForkJoinPool).</li>
<li>Логируйте/метрируйте reject, размер очереди, active threads.</li>
</ol>
<hr />

<h3>8.9. Углублённый уровень: для Middle/Senior</h3>
<p><strong>1. Hand-off и SynchronousQueue.</strong> У cached-пула очередь «без хранения» — задача сразу отдаётся потоку или создаётся новый.</p>
<p><strong>2. saturation management.</strong> CallerRuns замедляет продюсера — встроенный backpressure.</p>
<p><strong>3. afterExecute / beforeExecute.</strong> Хуки ThreadPoolExecutor для MDC, таймингов, очистки ThreadLocal.</p>
<p><strong>4. Отдельный пул для blocking I/O</strong> рядом с virtual threads / reactive — чтобы не смешивать модели бездумно.</p>
<p><strong>5. Tomcat/Jetty connector threads</strong> — тоже пул: его размер связан с latency сервиса и пулом БД (не делайте оба «по 500» без расчёта).</p>
<hr />

<h3>8.10. Основные термины этой темы</h3>
<table>
<thead>
<tr><th>Термин</th><th>Значение</th></tr>
</thead>
<tbody>
<tr><td>Thread pool</td><td>Набор рабочих потоков + очередь задач</td></tr>
<tr><td>Executor / ExecutorService</td><td>Абстракция запуска задач</td></tr>
<tr><td>ThreadPoolExecutor</td><td>Основная реализация пула в JDK</td></tr>
<tr><td>core / max pool size</td><td>Базовый и максимальный размер</td></tr>
<tr><td>Work queue</td><td>Очередь ожидающих задач</td></tr>
<tr><td>Rejection policy</td><td>Поведение при переполнении</td></tr>
<tr><td>Future</td><td>Результат асинхронной задачи</td></tr>
<tr><td>shutdown / shutdownNow</td><td>Мягкая / принудительная остановка</td></tr>
</tbody>
</table>
<hr />

<h3>8.11. Краткое резюме</h3>
<ul>
<li>Пул переиспользует потоки и ограничивает параллелизм — вместо бесконечного <code>new Thread</code>.</li>
<li>ThreadPoolExecutor = workers + очередь + политика отказа.</li>
<li>Фабрики Executors удобны, но unbounded queue у fixed — риск; в проде часто явная конфигурация.</li>
<li>Размер пула зависит от CPU vs I/O и проверяется метриками.</li>
<li>Остановка: shutdown → awaitTermination → при необходимости shutdownNow.</li>
</ul>

      <div class="next-topic">
        <em>Следующая тема:</em> <strong>Modern Frameworks for Multithreading</strong> — CompletableFuture, параллельные фреймворки, virtual threads и как выбирать модель в современном Java.
      </div>
"""

src = SRC.read_text(encoding="utf-8")
head = src[: src.index("<body>")]
head = head.replace(
    "Database Fundamentals — Lesson 1",
    "Thread Pools — Lesson 8",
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
