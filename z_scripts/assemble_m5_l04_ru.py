# -*- coding: utf-8 -*-
"""Assemble RU lesson M5 L04 Thread Management."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "lessons" / "004 Database" / "RU" / "01_database_fundamentals.html"
OUT_DIR = ROOT / "lessons" / "005 Operating Systems Multithreading" / "RU"
OUT = OUT_DIR / "04_thread_management.html"

BODY = r"""
      <h1>Модуль 5: ОС и многопоточность</h1>
      <h2>Управление потоками<br><span style="font-size:20px; font-weight:400; color:var(--ink-soft);">Thread Management</span></h2>

<p>В уроке 3 мы поняли, зачем нужна многопоточность и как запустить поток через <code>start()</code>. Теперь — <strong>управление</strong>: жизненный цикл, ожидание завершения, кооперативная отмена, daemon-потоки, приоритеты и обработка необработанных исключений.</p>
<p>Цель урока — чтобы вы уверенно управляли потоками в Java: корректно стартовали, останавливали, ждали и не оставляли «зомби»-работу после завершения приложения.</p>
<hr />

<h3>4.1. Жизненный цикл Thread в Java</h3>
<figure class="figure">
  <img src="images/l04_01_lifecycle.svg" alt="Жизненный цикл Thread">
  <figcaption>Рис. 1. Состояния java.lang.Thread: от NEW до TERMINATED.</figcaption>
</figure>

<table>
<thead>
<tr><th>Состояние</th><th>Смысл</th><th>Как попасть</th></tr>
</thead>
<tbody>
<tr><td><strong>NEW</strong></td><td>Объект создан, ещё не запущен</td><td><code>new Thread(...)</code></td></tr>
<tr><td><strong>RUNNABLE</strong></td><td>Готов к работе или реально исполняется</td><td><code>start()</code>; выход из wait/sleep</td></tr>
<tr><td><strong>BLOCKED</strong></td><td>Ждёт монитор (<code>synchronized</code>)</td><td>конкуренция за lock</td></tr>
<tr><td><strong>WAITING</strong></td><td>Ждёт без таймаута</td><td><code>wait()</code>, <code>join()</code>, <code>LockSupport.park()</code></td></tr>
<tr><td><strong>TIMED_WAITING</strong></td><td>Ждёт с таймаутом</td><td><code>sleep</code>, <code>join(ms)</code>, <code>wait(ms)</code></td></tr>
<tr><td><strong>TERMINATED</strong></td><td>Метод <code>run()</code> завершился</td><td>нормальный выход или необработанное исключение</td></tr>
</tbody>
</table>
<p>Повторный <code>start()</code> после TERMINATED бросает <code>IllegalThreadStateException</code> — поток одноразовый.</p>
<hr />

<h3>4.2. Именование и приоритеты</h3>
<pre><code>Thread t = new Thread(task, "payment-worker-3");
t.setPriority(Thread.NORM_PRIORITY); // 1..10, по умолчанию 5</code></pre>
<p><strong>Имена</strong> критичны для дампов и логов: в <code>jstack</code> вы сразу видите, что делает поток. Приоритеты в Java — лишь подсказка планировщику ОС; на современных системах эффект слабый и непредсказуемый. Не стройте корректность на приоритетах.</p>
<hr />

<h3>4.3. join: дождаться результата</h3>
<figure class="figure">
  <img src="images/l04_04_join.svg" alt="join ожидание потоков">
  <figcaption>Рис. 2. main запускает workers и через join ждёт их завершения.</figcaption>
</figure>

<pre><code>Thread t1 = new Thread(task1, "worker-1");
Thread t2 = new Thread(task2, "worker-2");
t1.start();
t2.start();
t1.join();
t2.join();
// здесь оба worker'а гарантированно закончили</code></pre>
<p><code>join()</code> переводит вызывающий поток в WAITING/TIMED_WAITING, пока целевой не станет TERMINATED. Это чище, чем крутить цикл с <code>isAlive()</code>.</p>
<hr />

<h3>4.4. interrupt: кооперативная отмена</h3>
<figure class="figure">
  <img src="images/l04_02_interrupt.svg" alt="Механизм interrupt">
  <figcaption>Рис. 3. interrupt() ставит флаг; рабочий поток сам решает, когда остановиться.</figcaption>
</figure>

<figure class="figure">
  <img src="images/l04_05_interrupt_loop.svg" alt="Цикл с проверкой interrupt">
  <figcaption>Рис. 4. Рабочий цикл должен периодически проверять флаг прерывания.</figcaption>
</figure>

<p>В Java нет безопасного «убить поток прямо сейчас» (<code>Thread.stop()</code> устарел и опасен). Правильный способ — <strong>кооперативная отмена</strong>:</p>
<pre><code>Thread worker = new Thread(() -&gt; {
    try {
        while (!Thread.currentThread().isInterrupted()) {
            doChunk();
            Thread.sleep(100); // может бросить InterruptedException
        }
    } catch (InterruptedException e) {
        Thread.currentThread().interrupt(); // восстановить флаг
        // освободить ресурсы и выйти
    }
}, "worker");
worker.start();
// ... позже
worker.interrupt();</code></pre>

<p>Правила:</p>
<ul>
<li>блокирующие методы (<code>sleep</code>, <code>wait</code>, <code>join</code>, некоторые I/O) бросают <code>InterruptedException</code> и <em>сбрасывают</em> флаг;</li>
<li>после catch обычно делают <code>Thread.currentThread().interrupt()</code>, чтобы вышестоящий код тоже увидел отмену;</li>
<li>не глотайте <code>InterruptedException</code> пустым <code>catch</code> — это ломает отмену.</li>
</ul>
<hr />

<h3>4.5. Daemon threads</h3>
<figure class="figure">
  <img src="images/l04_03_daemon.svg" alt="User и daemon threads">
  <figcaption>Рис. 5. User-потоки держат JVM; daemon завершаются вместе с ней.</figcaption>
</figure>

<pre><code>Thread bg = new Thread(monitorTask, "metrics-monitor");
bg.setDaemon(true); // ДО start()
bg.start();</code></pre>
<p>JVM завершается, когда не осталось живых <strong>user</strong>-потоков. Daemon удобны для фонового мониторинга, но не для записи важных данных: при выходе JVM они обрываются без гарантии корректного завершения.</p>
<hr />

<h3>4.6. UncaughtExceptionHandler</h3>
<figure class="figure">
  <img src="images/l04_06_uncaught.svg" alt="UncaughtExceptionHandler">
  <figcaption>Рис. 6. Handler ловит необработанное исключение потока для лога и алерта.</figcaption>
</figure>

<pre><code>t.setUncaughtExceptionHandler((thread, ex) -&gt; {
    System.err.println("Упал поток " + thread.getName() + ": " + ex);
    // метрика / алерт
});
t.start();</code></pre>
<p>Без handler'а исключение в рабочем потоке часто заканчивается записью в stderr и смертью только этого потока — легко пропустить в проде. Для пулов смотрите также <code>afterExecute</code> у <code>ThreadPoolExecutor</code>.</p>
<hr />

<h3>4.7. sleep, yield и приоритеты</h3>
<ul>
<li><code>Thread.sleep(ms)</code> — добровольно отдать CPU на время (TIMED_WAITING); прерывается через interrupt.</li>
<li><code>Thread.yield()</code> — подсказка планировщику «могу уступить»; на практике почти не используют.</li>
<li><code>setPriority</code> — подсказка ОС; не опирайтесь на неё для корректности.</li>
</ul>
<hr />

<h3>4.8. Углублённый уровень: для Middle/Senior</h3>
<p><strong>1. InterruptedException как контракт.</strong> Метод, ловящий interrupt, должен либо пробросить его, либо восстановить флаг. Иначе отмена «теряется».</p>
<p><strong>2. ThreadLocal.</strong> Данные «на поток» (контекст запроса, MDC логов). Обязательно <code>remove()</code> в пулах — иначе утечка между задачами.</p>
<p><strong>3. InheritableThreadLocal.</strong> Копирует значение в дочерний поток при создании; с пулами и virtual threads поведение нужно проверять явно.</p>
<p><strong>4. Остановка сервиса.</strong> На shutdown: interrupt workers → awaitTermination → при необходимости shutdownNow. Не оставляйте user-потоки после остановки контекста Spring.</p>
<p><strong>5. UncaughtExceptionHandler по умолчанию.</strong> <code>Thread.setDefaultUncaughtExceptionHandler</code> — единая точка для всего приложения.</p>
<hr />

<h3>4.9. Основные термины этой темы</h3>
<table>
<thead>
<tr><th>Термин</th><th>Значение</th></tr>
</thead>
<tbody>
<tr><td>NEW / RUNNABLE / TERMINATED</td><td>Базовые состояния жизненного цикла</td></tr>
<tr><td>BLOCKED / WAITING / TIMED_WAITING</td><td>Состояния ожидания</td></tr>
<tr><td>interrupt</td><td>Кооперативный запрос на отмену</td></tr>
<tr><td>InterruptedException</td><td>Сигнал отмены из блокирующего метода</td></tr>
<tr><td>join</td><td>Ожидание завершения другого потока</td></tr>
<tr><td>daemon thread</td><td>Фоновый поток, не удерживающий JVM</td></tr>
<tr><td>UncaughtExceptionHandler</td><td>Обработчик необработанных исключений потока</td></tr>
<tr><td>ThreadLocal</td><td>Данные, привязанные к конкретному потоку</td></tr>
</tbody>
</table>
<hr />

<h3>4.10. Краткое резюме</h3>
<ul>
<li>Поток проходит NEW → RUNNABLE ↔ WAITING/BLOCKED → TERMINATED; повторный start() запрещён.</li>
<li>Имена потоков обязательны для диагностики; приоритеты — лишь подсказка.</li>
<li>join ждёт завершения без busy-wait.</li>
<li>interrupt — кооперативная отмена: проверяйте флаг и не глотайте InterruptedException.</li>
<li>Daemon не держат JVM; важные задачи оставляйте user-потоками.</li>
<li>Ставьте UncaughtExceptionHandler, чтобы ошибки workers не терялись.</li>
</ul>

      <div class="next-topic">
        <em>Следующая тема:</em> <strong>Synchronization</strong> — synchronized, wait/notify, volatile, атомики и как безопасно делить данные между потоками.
      </div>
"""

src = SRC.read_text(encoding="utf-8")
head = src[: src.index("<body>")]
head = head.replace(
    "Database Fundamentals — Lesson 1",
    "Thread Management — Lesson 4",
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
