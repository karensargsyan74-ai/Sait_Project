# -*- coding: utf-8 -*-
"""Assemble RU lesson M5 L02 Processes and Threads."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "lessons" / "004 Database" / "RU" / "01_database_fundamentals.html"
OUT_DIR = ROOT / "lessons" / "005 Operating Systems Multithreading" / "RU"
OUT = OUT_DIR / "02_processes_and_threads.html"

BODY = r"""
      <h1>Модуль 5: ОС и многопоточность</h1>
      <h2>Процессы и потоки<br><span style="font-size:20px; font-weight:400; color:var(--ink-soft);">Processes and Threads</span></h2>

<p>В уроке 1 ОС предстала как дирижёр ресурсов. Теперь — главные «музыканты», которыми она дирижирует: <strong>процессы</strong> и <strong>потоки</strong>. Без этого различия трудно понять, почему Java-сервер «один процесс», но внутри него десятки потоков обрабатывают запросы, и почему гонки данных появляются именно у потоков, а не «между разными программами» автоматически.</p>
<p>Цель урока — чётко разделить процесс и поток, понять адресное пространство, стек, переключение контекста и состояния выполнения — простым языком, но без упрощений до вреда.</p>
<hr />

<h3>2.1. Что такое процесс</h3>
<figure class="figure">
  <img src="images/l02_01_process.svg" alt="Процесс как контейнер">
  <figcaption>Рис. 1. Процесс — изолированный контейнер: память, ресурсы ОС и хотя бы один поток исполнения.</figcaption>
</figure>

<p><strong>Процесс (process)</strong> — экземпляр выполняющейся программы с точки зрения ОС. У него есть:</p>
<ul>
<li><strong>PID</strong> — идентификатор процесса;</li>
<li><strong>адресное пространство</strong> — «своя» виртуальная память (код, данные, куча, стеки потоков);</li>
<li><strong>ресурсы ОС</strong> — открытые файлы, сокеты, права пользователя;</li>
<li><strong>хотя бы один поток</strong>, который реально исполняет инструкции на CPU.</li>
</ul>
<p>Когда вы запускаете <code>java -jar app.jar</code>, ОС создаёт процесс JVM. IntelliJ — другой процесс. PostgreSQL — ещё один. Они не видят память друг друга напрямую: это основа стабильности и безопасности.</p>
<hr />

<h3>2.2. Что такое поток</h3>
<p><strong>Поток (thread)</strong> — единица исполнения внутри процесса: последовательность инструкций со своим счётчиком команд и своим <strong>стеком</strong> (локальные переменные, вызовы методов).</p>
<p>Важная идея:</p>
<ul>
<li>процесс отвечает на вопрос «<em>какая программа</em> и с какими ресурсами?»;</li>
<li>поток отвечает на вопрос «<em>какая линия выполнения</em> сейчас идёт внутри этой программы?».</li>
</ul>
<p>Один процесс может иметь много потоков. Тогда они <strong>делят</strong> адресное пространство и многие ресурсы процесса, но у каждого — свой стек и своё текущее место в коде.</p>
<hr />

<h3>2.3. Процесс и поток рядом</h3>
<figure class="figure">
  <img src="images/l02_02_vs.svg" alt="Сравнение процесса и потока">
  <figcaption>Рис. 2. Процесс тяжелее и изолированнее; поток легче и делит память — удобно и опасно одновременно.</figcaption>
</figure>

<table>
<thead>
<tr><th></th><th>Процесс</th><th>Поток</th></tr>
</thead>
<tbody>
<tr><td>Память</td><td>Своя, изолированная</td><td>Общая внутри процесса</td></tr>
<tr><td>Создание</td><td>Дороже</td><td>Дешевле</td></tr>
<tr><td>Обмен данными</td><td>IPC (сокеты, pipes, файлы…)</td><td>Общие объекты в памяти</td></tr>
<tr><td>Падение</td><td>Обычно не роняет другие процессы</td><td>Ошибка в потоке может убить весь процесс (например, необработанный Error в JVM)</td></tr>
<tr><td>Синхронизация</td><td>Между процессами сложнее</td><td>Критична: гонки, deadlocks</td></tr>
</tbody>
</table>
<hr />

<h3>2.4. Общая память потоков — откуда берутся гонки</h3>
<figure class="figure">
  <img src="images/l02_03_threads_share.svg" alt="Потоки делят кучу">
  <figcaption>Рис. 3. Стек у потока свой; объекты в куче — общие. Два потока могут читать/писать один объект одновременно.</figcaption>
</figure>

<p>Пример смысла (пока без Java-синтаксиса синхронизации — ей посвящён отдельный урок):</p>
<ul>
<li>поток A читает счётчик <code>orders = 10</code>;</li>
<li>поток B тоже читает <code>10</code>;</li>
<li>оба прибавляют 1 и пишут <code>11</code>;</li>
<li>ожидали <code>12</code>, получили <code>11</code> — классическая <strong>гонка данных (race condition)</strong>.</li>
</ul>
<p>Между разными процессами такая гонка по одной переменной Java «сама» не возникает: у них разные адресные пространства. Между потоками одного JVM — возникает постоянно, если не позаботиться.</p>
<hr />

<h3>2.5. Что планирует ОС: потоки на ядрах CPU</h3>
<p>Современный процессор имеет несколько <strong>ядер</strong>. На одном ядре в каждый момент исполняется один поток (упрощая гиперпоточность). Планировщик ОС быстро переключает потоки, создавая иллюзию одновременности даже на одном ядре.</p>
<p><strong>Параллелизм</strong> — действительно одновременно на разных ядрах. <strong>Конкурентность (concurrency)</strong> — прогресс нескольких задач во времени, даже если ядро одно (через переключения). В разговорах эти слова часто путают; для инженера полезно держать оба смысла.</p>
<hr />

<h3>2.6. Переключение контекста</h3>
<figure class="figure">
  <img src="images/l02_04_context_switch.svg" alt="Context switch">
  <figcaption>Рис. 4. Чтобы сменить поток на ядре, ОС сохраняет состояние одного и загружает состояние другого.</figcaption>
</figure>

<p><strong>Контекст</strong> — минимум того, что нужно, чтобы потом продолжить поток «как будто не прерывали»: регистры CPU, указатель стека, счётчик команд и связанные структуры ядра.</p>
<p>Переключение не бесплатно: кэш процессора «остывает», тратится время ядра. Поэтому «создать 50 000 потоков на всякий случай» — плохая идея: память на стеки + постоянные переключения съедают пользу.</p>
<hr />

<h3>2.7. Состояния выполнения</h3>
<figure class="figure">
  <img src="images/l02_05_states.svg" alt="Ready Running Blocked">
  <figcaption>Рис. 5. Поток то готов к CPU, то бежит, то ждёт событие (диск, сеть, монитор).</figcaption>
</figure>

<p>Упрощённая модель:</p>
<ul>
<li><strong>Ready</strong> — может бежать, ждёт своей очереди на ядро;</li>
<li><strong>Running</strong> — прямо сейчас на CPU;</li>
<li><strong>Blocked / Waiting</strong> — ждёт I/O, блокировку, таймер, сообщение;</li>
<li><strong>Terminated</strong> — завершён.</li>
</ul>
<p>В Java у <code>Thread.State</code> имена чуть другие (<code>RUNNABLE</code>, <code>BLOCKED</code>, <code>WAITING</code>, <code>TIMED_WAITING</code>…), но карта та же: либо готов/бежит, либо ждёт, либо мёртв.</p>
<p>Важный нюанс: поток в <code>BLOCKED</code> на замке <em>не</em> делает полезной работы и не освобождает ядро «магически лучше» — он просто не runnable, пока не получит монитор. Поток, ждущий сеть, тоже не крутит CPU (если модель блокирующая) — ядро может отдать время другим.</p>
<hr />

<h3>2.8. Как процессы общаются (IPC), если память разная</h3>
<p>Между процессами данные передают через механизмы ОС:</p>
<ul>
<li>файлы и memory-mapped files;</li>
<li>pipes / очереди;</li>
<li>сокеты (даже на одной машине — localhost);</li>
<li>сигналы (Unix);</li>
<li>shared memory (осознанно выделенная общая область).</li>
</ul>
<p>В микросервисах «общение процессов» часто = сеть + БД. Внутри одного сервиса Java обычно остаётся в модели <strong>много потоков — один процесс</strong>.</p>
<hr />

<h3>2.9. Процессы и потоки в мире Java</h3>
<figure class="figure">
  <img src="images/l02_06_java_jvm.svg" alt="JVM процесс с потоками">
  <figcaption>Рис. 6. Типичная HotSpot JVM — один процесс ОС с пользовательскими и служебными потоками.</figcaption>
</figure>

<p>Практические соответствия:</p>
<ul>
<li>запуск приложения → <strong>один процесс</strong> JVM (если вы сами не стартуете ещё JVM);</li>
<li><code>new Thread(...).start()</code> → обычно новый <strong>native thread</strong> ОС;</li>
<li>Tomcat/Jetty/Netty worker'ы → пул потоков внутри того же процесса;</li>
<li>GC, JIT, signal dispatcher → служебные потоки JVM.</li>
</ul>
<pre><code>// идея: главный поток + ещё один
Thread t = new Thread(() -&gt; {
    System.out.println("hello from " + Thread.currentThread().getName());
});
t.start();
t.join();</code></pre>
<p><code>ProcessBuilder</code> / <code>Runtime.exec</code> создают <em>другой</em> процесс ОС (например, запуск утилиты) — это уже не поток внутри JVM.</p>
<hr />

<h3>2.10. Зачем разработчику это различать</h3>
<ul>
<li><strong>Масштабирование:</strong> несколько процессов (несколько инстансов сервиса) vs больше потоков в одном — разные лимиты памяти, разные отказоустойчивости.</li>
<li><strong>Отладка:</strong> «висит процесс» vs «один поток в deadlock» — разные инструменты (<code>jstack</code>, дампы потоков).</li>
<li><strong>Ресурсы:</strong> каждый поток ест стек (часто порядка МБ порядка величины — зависит от настроек); тысячи потоков = гигабайты и давление на планировщик.</li>
<li><strong>Безопасность данных:</strong> общие объекты → нужна синхронизация (следующий блок модуля).</li>
</ul>
<hr />

<h3>2.11. Углублённый уровень: для Middle/Senior</h3>
<p><strong>1. User-level vs kernel-level threads.</strong> Исторически были «зелёные» потоки в user space; современная HotSpot на Linux/Windows обычно 1:1 с потоками ОС. Virtual threads (Project Loom) снова меняют картину: много лёгких Java-потоков на меньшем числе carrier threads.</p>
<p><strong>2. fork и copy-on-write (Unix).</strong> Создание процесса может быть дешевле, чем кажется, за счёт отложенного копирования страниц — но после <code>fork</code> в многопоточной программе есть тонкости.</p>
<p><strong>3. CPU affinity и NUMA.</strong> Привязка потоков к ядрам и локальность памяти на больших серверах влияют на latency.</p>
<p><strong>4. Контейнеры.</strong> PID 1 внутри контейнера, лимиты CPU quota — процесс «видит» меньше, чем весь хост.</p>
<p><strong>5. Дампы.</strong> <code>jcmd Thread.print</code>, async-profiler — мост между Java-стеками и тем, что реально планирует ОС.</p>
<hr />

<h3>2.12. Основные термины этой темы</h3>
<table>
<thead>
<tr><th>Термин</th><th>Значение</th></tr>
</thead>
<tbody>
<tr><td>Process</td><td>Изолированный экземпляр программы с ресурсами ОС</td></tr>
<tr><td>Thread</td><td>Линия выполнения внутри процесса</td></tr>
<tr><td>Address space</td><td>Виртуальная память процесса</td></tr>
<tr><td>Stack / Heap</td><td>Стек потока / общая куча процесса (в JVM)</td></tr>
<tr><td>Context switch</td><td>Переключение CPU между потоками/процессами</td></tr>
<tr><td>Scheduler</td><td>Планировщик ОС</td></tr>
<tr><td>Race condition</td><td>Гонка из-за одновременного доступа к данным</td></tr>
<tr><td>IPC</td><td>Межпроцессное взаимодействие</td></tr>
<tr><td>Concurrency / Parallelism</td><td>Совместность во времени / реальное одновременное исполнение</td></tr>
<tr><td>PID</td><td>Идентификатор процесса</td></tr>
</tbody>
</table>
<hr />

<h3>2.13. Краткое резюме</h3>
<ul>
<li>Процесс — изолированный контейнер программы; поток — исполнение внутри него.</li>
<li>Потоки одного процесса делят кучу и легко обмениваются данными — и легко устраивают гонки.</li>
<li>ОС планирует потоки на ядрах; переключение контекста имеет цену.</li>
<li>Состояния Ready / Running / Blocked объясняют, почему «много потоков» ≠ «много полезной работы».</li>
<li>JVM — обычно один процесс с множеством потоков; <code>Thread</code> в Java связан с потоками ОС (с оговоркой про virtual threads).</li>
</ul>

      <div class="next-topic">
        <em>Следующая тема:</em> <strong>Introduction to Multithreading</strong> — зачем писать многопоточный код в Java, какие задачи он решает и какие опасности появляются сразу.
      </div>
"""

src = SRC.read_text(encoding="utf-8")
head = src[: src.index("<body>")]
head = head.replace(
    "Database Fundamentals — Lesson 1",
    "Processes and Threads — Lesson 2",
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
