# -*- coding: utf-8 -*-
"""Assemble RU lesson M5 L03 Introduction to Multithreading."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "lessons" / "004 Database" / "RU" / "01_database_fundamentals.html"
OUT_DIR = ROOT / "lessons" / "005 Operating Systems Multithreading" / "RU"
OUT = OUT_DIR / "03_introduction_to_multithreading.html"

BODY = r"""
      <h1>Модуль 5: ОС и многопоточность</h1>
      <h2>Введение в многопоточность<br><span style="font-size:20px; font-weight:400; color:var(--ink-soft);">Introduction to Multithreading</span></h2>

<p>Вы уже знаете: процесс — контейнер, поток — линия выполнения внутри него. <strong>Многопоточность</strong> — практика сознательно запускать несколько таких линий в одной программе, чтобы работать быстрее, отзывчивее или обслуживать больше клиентов.</p>
<p>Этот урок — мост от теории ОС к Java: <em>зачем</em> писать многопоточный код, чем он отличается от «просто длинного цикла», как выглядит первый <code>Thread</code>, и какие опасности появляются сразу. Управление жизненным циклом, синхронизация и пулы — в следующих уроках; здесь строим правильную интуицию.</p>
<hr />

<h3>3.1. Зачем вообще несколько потоков</h3>
<figure class="figure">
  <img src="images/l03_01_why.svg" alt="Три цели многопоточности">
  <figcaption>Рис. 1. Три разные мотивации: UI/отзывчивость, пропускная способность, утилизация ядер.</figcaption>
</figure>

<ol>
<li><strong>Отзывчивость.</strong> Пока один поток ждёт ответ БД или читает большой файл, другой может принимать новые запросы или обновлять интерфейс. Без этого программа кажется «зависшей».</li>
<li><strong>Пропускная способность (throughput).</strong> Веб-сервер обрабатывает сотни соединений: удобно (исторически и до сих пор часто) отдавать работу пулу потоков, а не одному гигантскому циклу «принять → обработать → ответить» строго по одному.</li>
<li><strong>Параллельный счёт.</strong> На машине с 8 ядрами тяжёлый CPU-bound алгоритм можно ускорить, разрезав работу на части. Один поток физически не задействует все ядра на полную.</li>
</ol>
<p>Важно не смешивать цели: для ожидания сети нужны другие приёмы, чем для умножения матриц. «Добавим потоков» без диагноза — частая ошибка.</p>
<hr />

<h3>3.2. Один поток: просто, но узко</h3>
<figure class="figure">
  <img src="images/l03_02_sequential.svg" alt="Последовательная обработка">
  <figcaption>Рис. 2. Последовательная модель: следующая задача не начинается, пока не закончилась предыдущая.</figcaption>
</figure>

<p>Однопоточный сервер в учебном виде:</p>
<pre><code>while (true) {
    Socket s = serverSocket.accept(); // ждём клиента
    handle(s);                       // полностью обслуживаем
}</code></pre>
<p>Пока <code>handle</code> думает или ждёт SQL, новые клиенты стоят в очереди ОС на <code>accept</code>. Для демо — нормально. Для нагрузки — мало.</p>
<hr />

<h3>3.3. Несколько потоков: пересечение во времени</h3>
<figure class="figure">
  <img src="images/l03_03_concurrent.svg" alt="Конкурентное выполнение запросов">
  <figcaption>Рис. 3. Пока один поток ждёт I/O, другие могут выполнять полезную работу.</figcaption>
</figure>

<p>Идея многопоточного сервера (упрощённо):</p>
<pre><code>while (true) {
    Socket s = serverSocket.accept();
    new Thread(() -&gt; handle(s)).start(); // опасно без пула — см. ниже
}</code></pre>
<p>Теперь запросы пересекаются во времени. На нескольких ядрах куски CPU-работы могут идти <strong>параллельно</strong>. Даже на одном ядре конкурентность полезна: пока поток A в ожидании сети, планировщик отдаёт CPU потоку B.</p>
<p>Напоминание из урока 2:</p>
<ul>
<li><strong>concurrency</strong> — несколько задач в работе «за период времени»;</li>
<li><strong>parallelism</strong> — действительно одновременно на разных ядрах.</li>
</ul>
<hr />

<h3>3.4. Типичные сценарии в Java</h3>
<table>
<thead>
<tr><th>Сценарий</th><th>Зачем потоки</th></tr>
</thead>
<tbody>
<tr><td>HTTP-сервер / application server</td><td>Много одновременных запросов</td></tr>
<tr><td>Фоновые job'ы</td><td>Не блокировать основной цикл обработки</td></tr>
<tr><td>Параллельная обработка файла/батча</td><td>Ускорить CPU- или I/O-bound работу</td></tr>
<tr><td>UI (Swing/JavaFX, реже в бэкенде)</td><td>Не блокировать поток отрисовки</td></tr>
<tr><td>Асинхронные колбэки / messaging</td><td>Реакция на события без «занятого ожидания»</td></tr>
</tbody>
</table>
<p>В современном Spring-приложении вы часто <em>не</em> создаёте <code>new Thread</code> вручную: контейнер и пулы делают это за вас. Но понимать модель всё равно нужно — иначе не отладить зависания и не настроить размер пула.</p>
<hr />

<h3>3.5. Как запустить поток в Java (минимум)</h3>
<figure class="figure">
  <img src="images/l03_04_java_start.svg" alt="Runnable → Thread → start">
  <figcaption>Рис. 4. Задача описывается отдельно; start() запускает выполнение в новом потоке.</figcaption>
</figure>

<pre><code>Runnable task = () -&gt; {
    System.out.println("Работает " + Thread.currentThread().getName());
};

Thread t = new Thread(task, "worker-1");
t.start();   // не run()!
t.join();    // подождать завершения (когда нужно)</code></pre>

<p><strong>Критично:</strong> вызов <code>t.run()</code> просто выполнит метод в <em>текущем</em> потоке. Именно <code>start()</code> просит JVM создать/запустить новый поток ОС (в типичной модели HotSpot).</p>
<p>Можно наследовать <code>Thread</code> и переопределить <code>run()</code>, но предпочтительнее <code>Runnable</code>/<code>Callable</code>: задача отделена от «транспортного» объекта потока. Ещё лучше для продакшена — пул (<code>ExecutorService</code>), об этом будет урок Thread Pools.</p>
<hr />

<h3>3.6. Цена: сложности, которых не было в однопоточном коде</h3>
<figure class="figure">
  <img src="images/l03_05_dangers.svg" alt="Race visibility deadlock">
  <figcaption>Рис. 5. Три класса проблем, из-за которых многопоточность считают сложной.</figcaption>
</figure>

<ul>
<li><strong>Race condition.</strong> Два потока меняют общие данные без согласования — результат зависит от «кто успел первым». Баги плавающие, на тесте «иногда зелёные».</li>
<li><strong>Visibility.</strong> Запись в поле одним потоком может долго не быть видна другому из-за кэшей CPU и оптимизаций JVM, пока нет правильного happens-before (volatile, lock, concurrent-структуры…).</li>
<li><strong>Deadlock / livelock / starvation.</strong> Потоки мешают друг другу так, что полезная работа останавливается или почти не продвигается.</li>
</ul>
<p>Плюс накладные расходы: память на стеки, переключение контекста, сложность отладки. Многопоточность — инструмент с острой кромкой, не «бесплатное ускорение».</p>
<hr />

<h3>3.7. Антипаттерн: поток на каждый запрос без меры</h3>
<pre><code>// идея, которую нельзя тащить на прод как есть
new Thread(() -&gt; handle(client)).start();</code></pre>
<p>Под всплеском нагрузки можно породить тысячи потоков → исчерпание памяти, thrashing планировщика, отказ сервиса. Правильный путь — <strong>ограниченный пул</strong> и очередь задач. Запомните правило уже сейчас: <em>создание потока ≠ бесплатно; безлимитный start() опасен</em>.</p>
<hr />

<h3>3.8. Когда потоки уместны</h3>
<figure class="figure">
  <img src="images/l03_06_when.svg" alt="Когда использовать потоки">
  <figcaption>Рис. 6. Эвристика: независимые задачи и ожидание I/O — да; микрозадачи и сильная связанность — осторожно.</figcaption>
</figure>

<p>Имеет смысл, если:</p>
<ul>
<li>есть независимые единицы работы;</li>
<li>много времени уходит на ожидание (сеть, диск, БД);</li>
<li>или есть измеримый CPU-bound кусок, который хорошо делится;</li>
<li>вы готовы продумать общие данные и лимиты.</li>
</ul>
<p>Часто <strong>не</strong> нужно:</p>
<ul>
<li>ускорять крошечную операцию (создание потока дороже самой работы);</li>
<li>«параллелить» код с жёсткой последовательной зависимостью;</li>
<li>чинить архитектурную проблему (N+1 к БД) добавлением потоков — станет только хуже.</li>
</ul>
<hr />

<h3>3.9. Связь с тем, что вы уже знаете</h3>
<ul>
<li>ОС планирует потоки на ядрах (уроки 1–2).</li>
<li>Потоки одного JVM делят кучу → гонки (урок 2).</li>
<li>Сервер и БД уже многопоточны «снаружи»; ваш код добавляет ещё один уровень конкуренции.</li>
<li>Транзакции БД и потоки приложения — разные миры: два потока с двумя соединениями могут конфликтовать на строках таблицы.</li>
</ul>
<hr />

<h3>3.10. Углублённый уровень: для Middle/Senior</h3>
<p><strong>1. Amdahl's law.</strong> Ускорение упирается в долю кода, которую нельзя распараллелить.</p>
<p><strong>2. Blocking vs non-blocking.</strong> Классические потоки + блокирующий I/O vs event loop / reactive / virtual threads — разные модели стоимости «ожидания».</p>
<p><strong>3. Thread-per-request vs async.</strong> Проще рассуждать и отлаживать thread-per-request; при огромном C10k иногда выгоднее асинхронность — но сложность растёт.</p>
<p><strong>4. Измеряйте.</strong> JFR, async-profiler, метрики latency/throughput до и после «оптимизации потоками».</p>
<p><strong>5. Loom.</strong> Virtual threads меняют экономику «много блокирующих задач», но не отменяют гонки за общие данные.</p>
<hr />

<h3>3.11. Основные термины этой темы</h3>
<table>
<thead>
<tr><th>Термин</th><th>Значение</th></tr>
</thead>
<tbody>
<tr><td>Multithreading</td><td>Использование нескольких потоков в одной программе</td></tr>
<tr><td>Throughput</td><td>Сколько работы/запросов в единицу времени</td></tr>
<tr><td>Latency</td><td>Задержка одного запроса</td></tr>
<tr><td>Runnable / Callable</td><td>Описание задачи для потока</td></tr>
<tr><td>start() vs run()</td><td>Запуск нового потока vs обычный вызов метода</td></tr>
<tr><td>Race condition</td><td>Гонка при доступе к общим данным</td></tr>
<tr><td>Visibility</td><td>Видимость изменений между потоками</td></tr>
<tr><td>Deadlock</td><td>Взаимная блокировка</td></tr>
<tr><td>Thread pool</td><td>Ограниченный набор рабочих потоков (позже)</td></tr>
</tbody>
</table>
<hr />

<h3>3.12. Краткое резюме</h3>
<ul>
<li>Многопоточность нужна для отзывчивости, пропускной способности и/или параллельного счёта — цели разные.</li>
<li>Несколько потоков позволяют пересекать задачи во времени; на multi-core возможен настоящий параллелизм.</li>
<li>В Java задача — <code>Runnable</code>, запуск — <code>Thread.start()</code> (не <code>run()</code>).</li>
<li>Цена: гонки, видимость, deadlocks, память и сложность отладки.</li>
<li>Безлимитный <code>new Thread().start()</code> на каждый запрос — антипаттерн; дальше — управление потоками и пулы.</li>
</ul>

      <div class="next-topic">
        <em>Следующая тема:</em> <strong>Thread Management</strong> — жизненный цикл потока, приоритеты, прерывания, join/daemon и как аккуратно стартовать и останавливать работу.
      </div>
"""

src = SRC.read_text(encoding="utf-8")
head = src[: src.index("<body>")]
head = head.replace(
    "Database Fundamentals — Lesson 1",
    "Introduction to Multithreading — Lesson 3",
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
