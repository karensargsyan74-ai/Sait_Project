# -*- coding: utf-8 -*-
"""Assemble RU lesson M5 L09 Modern Frameworks for Multithreading."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "lessons" / "004 Database" / "RU" / "01_database_fundamentals.html"
OUT_DIR = ROOT / "lessons" / "005 Operating Systems Multithreading" / "RU"
OUT = OUT_DIR / "09_modern_frameworks_for_multithreading.html"

BODY = r"""
      <h1>Модуль 5: ОС и многопоточность</h1>
      <h2>Современные фреймворки многопоточности<br><span style="font-size:20px; font-weight:400; color:var(--ink-soft);">Modern Frameworks for Multithreading</span></h2>

<p>Классические <code>Thread</code>, синхронизация и <code>ThreadPoolExecutor</code> — фундамент. В продакшене поверх них строят <strong>композиции асинхронных задач</strong>, <strong>реактивные потоки</strong> и (с Java 21) <strong>virtual threads</strong>. Этот урок — карта инструментов и правила выбора, а не полный курс по Reactor или Loom.</p>
<p>Цель: понимать, чем отличаются CompletableFuture, reactive libraries и virtual threads; когда какой стиль уместен; какие ловушки типичны при миграции.</p>
<hr />

<h3>9.1. Ландшафт инструментов</h3>
<figure class="figure">
  <img src="images/l09_01_landscape.svg" alt="Ландшафт concurrency в Java">
  <figcaption>Рис. 1. Четыре уровня абстракции: от Executor до virtual threads.</figcaption>
</figure>

<p>Кратко по слоям:</p>
<ul>
<li><strong>java.util.concurrent</strong> — пулы, Future, locks, concurrent collections (уроки 5–8);</li>
<li><strong>CompletableFuture</strong> — композиция асинхронных стадий в JDK;</li>
<li><strong>Reactive Streams</strong> (Reactor, RxJava) — потоки событий + backpressure;</li>
<li><strong>Virtual Threads + Structured Concurrency</strong> — «много блокирующего I/O» без реактивного переписывания.</li>
</ul>
<p>Фреймворки приложений (Spring <code>@Async</code>, WebFlux, Vert.x) опираются на эти модели — важно знать, <em>какую</em> модель вы берёте.</p>
<hr />

<h3>9.2. CompletableFuture: асинхронная композиция</h3>
<figure class="figure">
  <img src="images/l09_02_completable.svg" alt="Конвейер CompletableFuture">
  <figcaption>Рис. 2. Цепочка стадий вместо ручного управления Future и callback.</figcaption>
</figure>

<pre><code>CompletableFuture&lt;User&gt; user = CompletableFuture.supplyAsync(() -&gt; loadUser(id), pool);
CompletableFuture&lt;Order&gt; order = CompletableFuture.supplyAsync(() -&gt; loadOrder(id), pool);

CompletableFuture&lt;String&gt; view = user.thenCombine(order, (u, o) -&gt; render(u, o))
    .exceptionally(ex -&gt; "fallback");

String html = view.join(); // или get с таймаутом</code></pre>

<p>Полезные методы:</p>
<ul>
<li><code>thenApply</code> / <code>thenCompose</code> — преобразование и «flatMap» Future;</li>
<li><code>thenCombine</code> / <code>allOf</code> / <code>anyOf</code> — параллельные ветки;</li>
<li><code>exceptionally</code> / <code>handle</code> / <code>whenComplete</code> — ошибки и side-effects;</li>
<li><code>*Async</code>-варианты — явно указать Executor (не полагайтесь всегда на common ForkJoinPool).</li>
</ul>
<p><strong>Ловушка:</strong> <code>join()</code>/<code>get()</code> на потоке HTTP-пула блокирует worker. Либо virtual threads, либо не блокируйте platform-пул долгим ожиданием.</p>
<hr />

<h3>9.3. Parallel streams и ForkJoinPool</h3>
<p>Параллельные стримы (<code>list.parallelStream()</code>) используют <strong>common ForkJoinPool</strong>. Это удобно для CPU-bound по данным, но:</p>
<ul>
<li>общий пул делят все части JVM — долгий блокирующий I/O внутри parallel stream вреден;</li>
<li>порядок, side-effects и небезопасные shared-мутации ломают результат;</li>
<li>для контролируемого параллелизма чаще явный <code>ForkJoinPool</code> / свой Executor + CompletableFuture.</li>
</ul>
<p>Связь с уроком про Parallel Programming: фреймворк «из коробки» не отменяет необходимость понимать work-stealing и гранулярность задач.</p>
<hr />

<h3>9.4. Virtual threads (Project Loom)</h3>
<figure class="figure">
  <img src="images/l09_03_virtual.svg" alt="Platform vs Virtual threads">
  <figcaption>Рис. 3. Virtual thread — лёгкая сущность JVM; при блокировке I/O она снимается с carrier OS-потока.</figcaption>
</figure>

<pre><code>try (var executor = Executors.newVirtualThreadPerTaskExecutor()) {
    Future&lt;String&gt; f = executor.submit(() -&gt; fetchRemote());
    return f.get();
}

Thread.startVirtualThread(() -&gt; handleRequest(req));</code></pre>

<p>Идея: писать <em>синхронный</em> код (удобно читать и отлаживать), а масштабировать тысячи одновременных ожиданий I/O. Carrier threads — небольшой пул platform-потоков под капотом.</p>
<p>Ограничения и нюансы:</p>
<ul>
<li>долгий <strong>CPU-bound</strong> на миллионе virtual threads не ускорит ядра — нужен ограниченный пул;</li>
<li><strong>pinning</strong>: долгий код внутри <code>synchronized</code> / native может удержать carrier (в новых JDK ситуация улучшается — следите за релиз-нотами);</li>
<li>ThreadLocal в огромном числе VT — риск по памяти; смотрите Scoped Values;</li>
<li>пулы БД / connection limits остаются узким местом — VT не увеличивают число сокетов к Postgres.</li>
</ul>
<hr />

<h3>9.5. Reactive Streams и библиотеки</h3>
<figure class="figure">
  <img src="images/l09_04_reactive.svg" alt="Reactive Streams">
  <figcaption>Рис. 4. Publisher, операторы и Subscriber с явным request(n) — backpressure.</figcaption>
</figure>

<p><strong>Reactive Streams</strong> — спецификация (Publisher, Subscriber, Subscription, Processor). Реализации: <strong>Project Reactor</strong> (Spring WebFlux), <strong>RxJava</strong>, JDK <code>java.util.concurrent.Flow</code>.</p>
<pre><code>// идея на Reactor (псевдокод стиля)
Mono&lt;User&gt; user = userClient.findById(id);
Flux&lt;Item&gt; items = catalog.stream(id);
return user.zipWith(items.collectList(), this::dto);</code></pre>
<p>Когда reactive оправдан:</p>
<ul>
<li>сквозной non-blocking стек (сеть, драйвер БД, клиент);</li>
<li>streaming / backpressure / fan-out событий;</li>
<li>команда готова жить в операторном стиле и сложной отладке стектрейсов.</li>
</ul>
<p>Когда часто избыточен: классический CRUD на JDBC + Servlet, где с Java 21 проще virtual threads.</p>
<hr />

<h3>9.6. Structured Concurrency</h3>
<figure class="figure">
  <img src="images/l09_06_structured.svg" alt="Structured Concurrency">
  <figcaption>Рис. 5. Подзадачи живут внутри scope: общий join и отмена.</figcaption>
</figure>

<p>Проблема «fire-and-forget»: родитель закончил работу, а дочерние потоки ещё бегут или висят. <strong>Structured Concurrency</strong> (API в JDK развивается: <code>StructuredTaskScope</code>) связывает жизнь подзадач с блоком кода:</p>
<ul>
<li>fork нескольких задач;</li>
<li>дождаться всех / первой успешной / политики отмены;</li>
<li>при ошибке — отменить остальных.</li>
</ul>
<p>Хорошо сочетается с virtual threads: много коротких VT внутри одного понятного scope.</p>
<hr />

<h3>9.7. Как выбирать модель</h3>
<figure class="figure">
  <img src="images/l09_05_choose.svg" alt="Выбор модели concurrency">
  <figcaption>Рис. 6. Пул, virtual threads и reactive — разные ответы на разные нагрузки.</figcaption>
</figure>

<table>
<thead>
<tr><th>Сценарий</th><th>Частый выбор</th></tr>
</thead>
<tbody>
<tr><td>CPU-bound расчёт, batch</td><td>Ограниченный ThreadPool / ForkJoin, CompletableFuture</td></tr>
<tr><td>Много блокирующего I/O, привычный код</td><td>Virtual threads (Java 21+)</td></tr>
<tr><td>Streaming, backpressure, уже WebFlux</td><td>Reactive (Reactor)</td></tr>
<tr><td>Фон, периодические задачи</td><td>ScheduledExecutor / Spring TaskScheduler</td></tr>
<tr><td>Смешение моделей «на всякий случай»</td><td>Избегать: сложность отладки растёт быстрее пользы</td></tr>
</tbody>
</table>
<hr />

<h3>9.8. Экосистема приложений (кратко)</h3>
<ul>
<li><strong>Spring MVC + @Async</strong> — делегирует в ваш TaskExecutor (пул); с VT можно подставить virtual-thread executor.</li>
<li><strong>Spring WebFlux</strong> — Reactor на event-loop; блокирующий JDBC внутри — антипаттерн (нужен boundedElastic или отдельный пул / R2DBC).</li>
<li><strong>Servlet containers (Tomcat 10.1+ / Java 21)</strong> — режим virtual threads для запросов.</li>
<li><strong>Vert.x / Netty</strong> — event-loop модель; похожие правила: не блокировать loop.</li>
</ul>
<hr />

<h3>9.9. Углублённый уровень: для Middle/Senior</h3>
<p><strong>1. Context propagation.</strong> MDC, tracing (OpenTelemetry), security context — в CF/Reactor/VT нужно явно прокидывать или использовать библиотеки context.</p>
<p><strong>2. Таймауты end-to-end.</strong> <code>orTimeout</code> у CompletableFuture, <code>timeout</code> у Mono, deadlines в StructuredTaskScope — иначе «хвосты» latency.</p>
<p><strong>3. Cancellation.</strong> Interrupt, dispose подписки, close scope — одна семантика «стоп» на всю цепочку.</p>
<p><strong>4. Observability.</strong> Метрики активных VT, длина очередей пулов, reactor schedulers — без этого «современный стек» слеп.</p>
<p><strong>5. Миграция.</strong> Сначала уберите блокировки с event-loop / common pool; затем VT или reactive — не наоборот.</p>
<hr />

<h3>9.10. Основные термины этой темы</h3>
<table>
<thead>
<tr><th>Термин</th><th>Значение</th></tr>
</thead>
<tbody>
<tr><td>CompletableFuture</td><td>Композируемый асинхронный результат в JDK</td></tr>
<tr><td>Virtual thread</td><td>Лёгкий поток JVM, монтируемый на carrier</td></tr>
<tr><td>Carrier thread</td><td>Platform-поток, исполняющий код VT</td></tr>
<tr><td>Reactive Streams</td><td>Спецификация потоков с backpressure</td></tr>
<tr><td>Backpressure</td><td>Потребитель ограничивает темп производителя</td></tr>
<tr><td>Project Reactor / RxJava</td><td>Библиотеки реактивных потоков</td></tr>
<tr><td>Structured Concurrency</td><td>Подзадачи вложены в scope родителя</td></tr>
<tr><td>Pinning</td><td>VT удерживает carrier (например, в synchronized)</td></tr>
</tbody>
</table>
<hr />

<h3>9.11. Краткое резюме</h3>
<ul>
<li>Современный Java даёт несколько моделей: пулы + CF, reactive, virtual threads.</li>
<li>CompletableFuture — композиция асинхронных шагов; следите за Executor и блокировками.</li>
<li>Virtual threads упрощают высоконагруженный блокирующий I/O; CPU-bound и лимиты ресурсов остаются.</li>
<li>Reactive силён при streaming и сквозном non-blocking; иначе часто избыточен.</li>
<li>Structured Concurrency наводит порядок на «роях» подзадач; выбирайте одну доминирующую модель на сервис.</li>
</ul>

      <div class="next-topic">
        <em>Модуль 5 завершён.</em> Далее по курсу — <strong>Design Patterns</strong>: введение в паттерны проектирования и их роль в архитектуре Java-приложений.
      </div>
"""

src = SRC.read_text(encoding="utf-8")
head = src[: src.index("<body>")]
head = head.replace(
    "Database Fundamentals — Lesson 1",
    "Modern Frameworks for Multithreading — Lesson 9",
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
