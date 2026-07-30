# -*- coding: utf-8 -*-
"""Assemble RU lesson M5 L06 Parallel Programming."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "lessons" / "004 Database" / "RU" / "01_database_fundamentals.html"
OUT_DIR = ROOT / "lessons" / "005 Operating Systems Multithreading" / "RU"
OUT = OUT_DIR / "06_parallel_programming.html"

BODY = r"""
      <h1>Модуль 5: ОС и многопоточность</h1>
      <h2>Параллельное программирование<br><span style="font-size:20px; font-weight:400; color:var(--ink-soft);">Parallel Programming</span></h2>

<p>Синхронизация учит <em>безопасно</em> делить данные. Параллельное программирование отвечает на другой вопрос: как <strong>разложить работу по ядрам</strong>, чтобы wall-clock время реально упало. Не каждая конкурентная программа параллельна — и не каждый параллельный код быстрее однопоточного.</p>
<p>Цель урока — отличить data/task parallelism, понять закон Амдала, освоить Fork/Join и parallel streams в Java, и знать, когда параллелизм не окупается.</p>
<hr />

<h3>6.1. Конкурентность ≠ параллелизм</h3>
<figure class="figure">
  <img src="images/l06_01_seq_vs_par.svg" alt="Последовательно vs параллельно">
  <figcaption>Рис. 1. Параллелизм сокращает время, только если независимые куски реально бегут на разных ядрах.</figcaption>
</figure>

<ul>
<li><strong>Concurrency</strong> — структура программы: много задач в полёте (часто с ожиданием I/O).</li>
<li><strong>Parallelism</strong> — исполнение: несколько ядер считают одновременно.</li>
</ul>
<p>Сервер с пулом потоков, где все ждут БД, может быть хорошо concurrent, но почти не parallel по CPU. Наоборот, умножение матриц на 8 ядрах — классический parallelism.</p>
<hr />

<h3>6.2. Закон Амдала</h3>
<figure class="figure">
  <img src="images/l06_02_amdahl.svg" alt="Закон Амдала">
  <figcaption>Рис. 2. Последовательная доля работы жёстко ограничивает максимальное ускорение.</figcaption>
</figure>

<p>Если доля кода, которую нельзя распараллелить, равна <em>S</em>, то ускорение на <em>N</em> процессорах:</p>
<pre><code>Speedup ≤ 1 / (S + (1 − S) / N)</code></pre>
<p>При S = 20% даже бесконечное число ядер даёт не больше ~5×. Вывод: сначала уберите последовательные узкие места (общий замок, один поток на merge), потом наращивайте параллелизм.</p>
<hr />

<h3>6.3. Data-parallel и task-parallel</h3>
<figure class="figure">
  <img src="images/l06_05_data_vs_task.svg" alt="Data vs task parallel">
  <figcaption>Рис. 3. Одна операция на кусках данных vs разные независимые задачи сразу.</figcaption>
</figure>

<ul>
<li><strong>Data-parallel:</strong> один алгоритм, много элементов (массив, список) — идеально для Fork/Join и parallelStream.</li>
<li><strong>Task-parallel:</strong> разные подзадачи (загрузить профиль + посчитать рейтинг + собрать отчёт) — чаще <code>CompletableFuture</code> / отдельные задачи в пуле.</li>
</ul>
<p>Общий принцип: минимум общих записей между кусками. Чем больше независимости, тем меньше синхронизации и тем лучше масштабирование.</p>
<hr />

<h3>6.4. Fork/Join</h3>
<figure class="figure">
  <img src="images/l06_03_forkjoin.svg" alt="Дерево Fork Join">
  <figcaption>Рис. 4. Рекурсивное разбиение до порога, затем join результатов; пул ворует работу (work-stealing).</figcaption>
</figure>

<pre><code>class SumTask extends RecursiveTask&lt;Long&gt; {
    final int[] a; final int lo, hi;
    static final int THRESHOLD = 10_000;

    protected Long compute() {
        if (hi - lo &lt;= THRESHOLD) {
            long s = 0;
            for (int i = lo; i &lt; hi; i++) s += a[i];
            return s;
        }
        int mid = (lo + hi) &gt;&gt;&gt; 1;
        SumTask left = new SumTask(a, lo, mid);
        SumTask right = new SumTask(a, mid, hi);
        left.fork();                 // асинхронно в пул
        long r = right.compute();    // текущий поток считает правую
        return left.join() + r;
    }
}

long sum = new ForkJoinPool().invoke(new SumTask(array, 0, array.length));</code></pre>

<p><code>ForkJoinPool</code> использует <strong>work-stealing</strong>: простаивающий worker забирает задачи у занятого — это держит ядра загруженными. Порог разбиения критичен: слишком мелкие leaf-задачи убивают выигрыш overhead'ом.</p>
<hr />

<h3>6.5. Parallel streams</h3>
<figure class="figure">
  <img src="images/l06_04_parallel_stream.svg" alt="parallelStream map reduce">
  <figcaption>Рис. 5. parallelStream режет источник на chunks и считает через общий ForkJoinPool.</figcaption>
</figure>

<pre><code>long sum = Arrays.stream(data)
    .parallel()
    .filter(x -&gt; x &gt; 0)
    .mapToLong(x -&gt; x * x)
    .sum();</code></pre>

<p>Удобно для data-parallel над массивами/списками. Подводные камни:</p>
<ul>
<li>по умолчанию — <strong>общий</strong> <code>ForkJoinPool.commonPool()</code> (осторожно в серверах и библиотеках);</li>
<li>порядок элементов не гарантирован (если нужен — <code>forEachOrdered</code> / sequential);</li>
<li>side effects (запись в общую <code>ArrayList</code>) — почти всегда ошибка;</li>
<li>на маленьких данных часто медленнее обычного stream.</li>
</ul>
<hr />

<h3>6.6. Когда параллелизм не ускоряет</h3>
<figure class="figure">
  <img src="images/l06_06_overhead.svg" alt="Когда параллелизм не помогает">
  <figcaption>Рис. 6. Мелкие задачи, общий замок и нехватка ядер съедают выигрыш.</figcaption>
</figure>

<ul>
<li>задачи слишком мелкие относительно стоимости fork/join;</li>
<li>все потоки бьются за один synchronized / одну строку БД;</li>
<li>в контейнере лимит CPU = 1 ядро — «параллельный» код только добавляет overhead;</li>
<li>работа упирается в память/диск, а не в CPU.</li>
</ul>
<p>Правило: сначала профиль, потом параллель. Сравнивайте wall-clock на реалистичных данных.</p>
<hr />

<h3>6.7. Практические советы для Java</h3>
<ol>
<li>Для тяжёлых data-parallel задач — Fork/Join или parallel stream с осознанным порогом.</li>
<li>Для набора разных async-задач — <code>CompletableFuture</code> + свой пул, не обязательно commonPool.</li>
<li>Избегайте разделяемых mutable-структур; предпочитайте локальные аккумуляторы и reduce.</li>
<li>Не смешивайте длинный блокирующий I/O с ForkJoinPool.commonPool() — можете «съесть» пул всего приложения.</li>
<li>Размер параллелизма ≈ числу доступных ядер (с поправкой на другую нагрузку на машине).</li>
</ol>
<hr />

<h3>6.8. Углублённый уровень: для Middle/Senior</h3>
<p><strong>1. Work-stealing vs очередь.</strong> F/J ворует с хвоста чужой deque — хорошо для рекурсивных задач; для смешанного blocking I/O лучше обычный ThreadPoolExecutor.</p>
<p><strong>2. Common pool и <code>parallelism</code>.</strong> Свойство <code>java.util.concurrent.ForkJoinPool.common.parallelism</code>; в библиотеках иногда создают отдельный пул.</p>
<p><strong>3. False sharing и NUMA</strong> снова важны на больших массивах и счётчиках.</p>
<p><strong>4. Vector API / GPU.</strong> Иногда «параллелизм» — это SIMD или offload, а не больше Java-потоков.</p>
<p><strong>5. Детерминизм.</strong> Параллельный reduce требует ассоциативности; иначе результат «плавает».</p>
<hr />

<h3>6.9. Основные термины этой темы</h3>
<table>
<thead>
<tr><th>Термин</th><th>Значение</th></tr>
</thead>
<tbody>
<tr><td>Parallelism</td><td>Одновременное исполнение на нескольких ядрах</td></tr>
<tr><td>Data / task parallelism</td><td>Деление данных / деление разных задач</td></tr>
<tr><td>Amdahl's law</td><td>Предел ускорения из-за последовательной доли</td></tr>
<tr><td>Fork/Join</td><td>Рекурсивное разбиение задач + work-stealing</td></tr>
<tr><td>Work-stealing</td><td>Простой worker забирает задачи у занятого</td></tr>
<tr><td>RecursiveTask / RecursiveAction</td><td>Задача F/J с результатом / без</td></tr>
<tr><td>parallelStream</td><td>Параллельный поток данных над commonPool</td></tr>
<tr><td>Reduce</td><td>Свёртка частичных результатов</td></tr>
</tbody>
</table>
<hr />

<h3>6.10. Краткое резюме</h3>
<ul>
<li>Параллелизм ускоряет CPU-bound независимую работу; конкурентность шире и часто про I/O.</li>
<li>Закон Амдала ограничивает выигрыш последовательной долей.</li>
<li>Fork/Join и parallel streams — основные инструменты data-parallel в Java.</li>
<li>Мелкие задачи, общие замки и лимит в 1 CPU сводят ускорение на нет.</li>
<li>Измеряйте; не блокируйте commonPool долгим I/O.</li>
</ul>

      <div class="next-topic">
        <em>Следующая тема:</em> <strong>Concurrency Control</strong> — управление конкурентным доступом: стратегии, уровни изоляции идей на уровне приложения, livelock/starvation и дисциплина координации потоков.
      </div>
"""

src = SRC.read_text(encoding="utf-8")
head = src[: src.index("<body>")]
head = head.replace(
    "Database Fundamentals — Lesson 1",
    "Parallel Programming — Lesson 6",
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
