# -*- coding: utf-8 -*-
"""Assemble RU lesson M5 L05 Synchronization."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "lessons" / "004 Database" / "RU" / "01_database_fundamentals.html"
OUT_DIR = ROOT / "lessons" / "005 Operating Systems Multithreading" / "RU"
OUT = OUT_DIR / "05_synchronization.html"

BODY = r"""
      <h1>Модуль 5: ОС и многопоточность</h1>
      <h2>Синхронизация<br><span style="font-size:20px; font-weight:400; color:var(--ink-soft);">Synchronization</span></h2>

<p>Многопоточность даёт скорость и отзывчивость, но общая память порождает гонки. <strong>Синхронизация</strong> — набор правил и инструментов, чтобы потоки согласовывали доступ к общим данным: кто пишет, кто читает, в каком порядке видны изменения.</p>
<p>Цель урока — понять мониторы <code>synchronized</code>, <code>wait</code>/<code>notify</code>, <code>volatile</code>, атомики и базовые замки из <code>java.util.concurrent</code>, а также как не устроить deadlock. Пулы и параллельные фреймворки — позже; здесь — безопасность данных.</p>
<hr />

<h3>5.1. Зачем нужна синхронизация</h3>
<figure class="figure">
  <img src="images/l05_01_race.svg" alt="Гонка данных на счётчике">
  <figcaption>Рис. 1. Без синхронизации два потока могут «потерять» обновление счётчика.</figcaption>
</figure>

<p>Операция <code>counter++</code> — не одна инструкция, а read → add → write. Два потока могут переплестись и затереть чужой результат. Синхронизация делает критическую секцию <strong>атомарной с точки зрения других потоков</strong> (взаимное исключение) и/или гарантирует <strong>видимость</strong> записей.</p>
<hr />

<h3>5.2. synchronized: монитор объекта</h3>
<figure class="figure">
  <img src="images/l05_02_synchronized.svg" alt="Один поток владеет монитором">
  <figcaption>Рис. 2. В критическую секцию входит только владелец монитора; остальные в BLOCKED.</figcaption>
</figure>

<pre><code>public class Counter {
    private int value;

    public synchronized void inc() {
        value++;
    }

    public synchronized int get() {
        return value;
    }
}

// или блок:
synchronized (lock) {
    // критическая секция
}</code></pre>

<p>У каждого объекта Java есть <strong>intrinsic lock (монитор)</strong>. <code>synchronized</code> на методе экземпляра берёт монитор <code>this</code>; на <code>static</code> — монитор <code>Class</code>. Замок реентерабелен: тот же поток может войти повторно.</p>
<p>Правило: синхронизируйте <em>все</em> доступы к общим изменяемым данным на <em>одном и том же</em> замке. Иначе защиты нет.</p>
<hr />

<h3>5.3. wait / notify: ожидание условия</h3>
<figure class="figure">
  <img src="images/l05_03_wait_notify.svg" alt="Producer Consumer wait notify">
  <figcaption>Рис. 3. Consumer ждёт условие через wait; Producer будит через notify/notifyAll.</figcaption>
</figure>

<pre><code>synchronized (queue) {
    while (queue.isEmpty()) {
        queue.wait();          // отпустить монитор и ждать
    }
    item = queue.remove(0);
}

synchronized (queue) {
    queue.add(item);
    queue.notifyAll();         // разбудить ждущих
}</code></pre>

<p>Ключевые правила:</p>
<ul>
<li><code>wait</code>/<code>notify</code> вызывают только держа монитор того же объекта;</li>
<li>условие всегда в <code>while</code>, не в <code>if</code> (ложные пробуждения, несколько ждущих);</li>
<li>предпочитайте <code>notifyAll</code>, пока не уверены, что <code>notify</code> безопасен;</li>
<li>на практике чаще берут <code>BlockingQueue</code> — тот же паттерн, уже готовый.</li>
</ul>
<hr />

<h3>5.4. volatile: видимость без взаимного исключения</h3>
<figure class="figure">
  <img src="images/l05_04_volatile.svg" alt="volatile видимость">
  <figcaption>Рис. 4. volatile обеспечивает видимость флага; для counter++ этого мало.</figcaption>
</figure>

<pre><code>private volatile boolean running = true;

// поток-worker
while (running) {
    doWork();
}

// управляющий поток
running = false; // worker увидит остановку</code></pre>

<p><code>volatile</code> гарантирует, что чтение видит последнюю запись этого поля. Это <strong>не</strong> делает <code>i++</code> атомарным. Для счётчиков — <code>AtomicInteger</code> или <code>synchronized</code>.</p>
<hr />

<h3>5.5. Атомики и явные замки (обзор)</h3>
<figure class="figure">
  <img src="images/l05_06_toolkit.svg" alt="Инструменты синхронизации">
  <figcaption>Рис. 5. От простого synchronized до concurrent-коллекций — выбирайте минимально достаточное.</figcaption>
</figure>

<pre><code>AtomicInteger counter = new AtomicInteger();
counter.incrementAndGet(); // атомарно через CAS

ReentrantLock lock = new ReentrantLock();
lock.lock();
try {
    // критическая секция
} finally {
    lock.unlock();
}</code></pre>

<p><strong>Atomic*</strong> — для простых независимых обновлений без тяжёлой критической секции. <strong>ReentrantLock</strong> — когда нужны tryLock, timed lock, несколько Condition, справедливость (fairness). Для большинства случаев начинайте с <code>synchronized</code>.</p>
<hr />

<h3>5.6. Deadlock</h3>
<figure class="figure">
  <img src="images/l05_05_deadlock.svg" alt="Круговое ожидание замков">
  <figcaption>Рис. 6. Классический deadlock: A держит Lock1 и ждёт Lock2; B — наоборот.</figcaption>
</figure>

<p>Четыре условия (все сразу): взаимное исключение, удержание и ожидание, отсутствие вытеснения, круговое ожидание. Практика:</p>
<ul>
<li>захватывайте замки в <strong>одном глобальном порядке</strong>;</li>
<li>уменьшайте вложенность;</li>
<li>используйте <code>tryLock</code> с таймаутом и откатом;</li>
<li>не вызывайте чужой неизвестный код, держа замок.</li>
</ul>
<hr />

<h3>5.7. Коллекции и очереди</h3>
<p>Несинхронизированные <code>ArrayList</code>/<code>HashMap</code> из нескольких потоков — путь к порче структуры. Варианты:</p>
<ul>
<li><code>Collections.synchronizedList</code> — грубая синхронизация;</li>
<li><code>ConcurrentHashMap</code>, <code>CopyOnWriteArrayList</code> — лучше под concurrent-чтение/запись;</li>
<li><code>BlockingQueue</code> — готовый producer/consumer без ручного wait/notify.</li>
</ul>
<hr />

<h3>5.8. Практические правила</h3>
<ol>
<li>Минимизируйте общую изменяемую память — лучше иммутабельность и локальный state.</li>
<li>Один замок — одна чёткая ответственность; документируйте инвариант.</li>
<li>Держите критические секции короткими; не делайте I/O под замком.</li>
<li>Предпочитайте готовые concurrent-утилиты самописным схемам.</li>
<li>Тестируйте под нагрузкой: гонки редко ловятся «счастливым» single-thread тестом.</li>
</ol>
<hr />

<h3>5.9. Углублённый уровень: для Middle/Senior</h3>
<p><strong>1. JMM (Java Memory Model).</strong> happens-before: unlock→lock того же монитора, запись volatile→чтение, старт потока, join и т.д.</p>
<p><strong>2. Double-checked locking.</strong> Классическая ошибка без <code>volatile</code> на поле singleton; с Java 5+ корректный вариант возможен, но часто проще holder idiom.</p>
<p><strong>3. StampedLock, ReadWriteLock.</strong> Много читателей / редкий писатель — другие компромиссы, чем один mutex.</p>
<p><strong>4. Lock-free и ABA.</strong> CAS не панацея; нужна правильная модель (AtomicStampedReference и др.).</p>
<p><strong>5. False sharing.</strong> Соседние поля на одной cache line → ложная конкуренция между ядрами; иногда помогает padding/@Contended.</p>
<p><strong>6. Диагностика.</strong> Thread dump показывает BLOCKED на каком мониторе; jstack / Mission Control.</p>
<hr />

<h3>5.10. Основные термины этой темы</h3>
<table>
<thead>
<tr><th>Термин</th><th>Значение</th></tr>
</thead>
<tbody>
<tr><td>Critical section</td><td>Участок кода с эксклюзивным доступом к общим данным</td></tr>
<tr><td>Monitor / intrinsic lock</td><td>Встроенный замок объекта в Java</td></tr>
<tr><td>synchronized</td><td>Взаимное исключение + happens-before</td></tr>
<tr><td>wait / notify</td><td>Ожидание/сигнал условия на мониторе</td></tr>
<tr><td>volatile</td><td>Видимость записи поля между потоками</td></tr>
<tr><td>CAS / AtomicInteger</td><td>Атомарное сравнение-и-обмен без тяжёлого lock</td></tr>
<tr><td>ReentrantLock</td><td>Явный реентерабельный замок</td></tr>
<tr><td>happens-before</td><td>Гарантия порядка и видимости в JMM</td></tr>
<tr><td>Deadlock</td><td>Круговое ожидание замков</td></tr>
</tbody>
</table>
<hr />

<h3>5.11. Краткое резюме</h3>
<ul>
<li>Общие изменяемые данные требуют синхронизации или иммутабельности.</li>
<li><code>synchronized</code> даёт взаимное исключение и видимость через монитор.</li>
<li><code>wait</code>/<code>notify</code> — ожидание условия; на практике часто <code>BlockingQueue</code>.</li>
<li><code>volatile</code> — видимость, не атомарность составных операций.</li>
<li>Atomics и Lock — когда нужен CAS или гибкий замок; deadlock лечат порядком захвата и короткими секциями.</li>
</ul>

      <div class="next-topic">
        <em>Следующая тема:</em> <strong>Parallel Programming</strong> — как раскладывать работу по ядрам: Fork/Join, параллельные потоки данных и границы ускорения.
      </div>
"""

src = SRC.read_text(encoding="utf-8")
head = src[: src.index("<body>")]
head = head.replace(
    "Database Fundamentals — Lesson 1",
    "Synchronization — Lesson 5",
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
