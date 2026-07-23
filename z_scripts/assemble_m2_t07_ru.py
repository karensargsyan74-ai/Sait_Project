# -*- coding: utf-8 -*-
"""Assemble RU tasks for M2 L07 Data structure in Java from L06 shell."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "Tasks" / "002 Algorithms & Data Structure" / "RU" / "06_hash_based_structures_tasks.html"
OUT = ROOT / "Tasks" / "002 Algorithms & Data Structure" / "RU" / "07_data_structure_in_java_tasks.html"

BODY = r"""
      <h1>Модуль 2: Algorithms &amp; Data Structure (задания)</h1>
      <h2>Структуры данных в Java<br><span style="font-size:20px;font-weight:400;color:var(--ink-soft);">Data structure in Java</span></h2>

      <h3>Вопросы</h3>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 1</div>
            <p class="task-text">Зачем в Java объявлять переменную типом интерфейса (<code>List</code>, <code>Map</code>), а создавать конкретной реализацией? Приведите корректный пример объявления для списка и для словаря.</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans1">Показать ответ</button>
        <div id="ans1" class="answer" role="region" aria-label="Ответ на вопрос 1">
          <strong>Ответ:</strong> Код зависит от <em>контракта</em> операций, а не от конкретной реализации — проще менять класс (тесты, производительность) без переписывания API. Пример: <code>List&lt;String&gt; names = new ArrayList&lt;&gt;();</code>, <code>Map&lt;String, Integer&gt; scores = new HashMap&lt;&gt;();</code>.
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 2</div>
            <p class="task-text">Назовите четыре основных «семейства» в Collections Framework из урока (<code>List</code>, <code>Set</code>, <code>Queue</code>/<code>Deque</code>, <code>Map</code>) и для каждого — одну типичную реализацию и главную идею контракта. Почему <code>Map</code> не является наследником <code>Collection</code>?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans2">Показать ответ</button>
        <div id="ans2" class="answer" role="region" aria-label="Ответ на вопрос 2">
          <strong>Ответ:</strong>
          <ul>
            <li><strong>List</strong> — порядок + индекс (<code>ArrayList</code>);</li>
            <li><strong>Set</strong> — уникальность (<code>HashSet</code>);</li>
            <li><strong>Queue/Deque</strong> — FIFO/LIFO (<code>ArrayDeque</code>);</li>
            <li><strong>Map</strong> — ключ → значение (<code>HashMap</code>).</li>
          </ul>
          <p style="margin-top:10px;"><code>Map</code> хранит пары, а не «просто элементы», поэтому стоит отдельно от иерархии <code>Collection</code>.</p>
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 3</div>
            <p class="task-text">Составьте «дерево решений на 30 секунд»: когда <code>HashMap</code> vs <code>LinkedHashMap</code> vs <code>TreeMap</code>; когда <code>ArrayList</code>; когда <code>ArrayDeque</code>; когда <code>PriorityQueue</code>.</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans3">Показать ответ</button>
        <div id="ans3" class="answer" role="region" aria-label="Ответ на вопрос 3">
          <strong>Ответ:</strong> Нужны пары ключ–значение → Map: порядок ключей → <code>TreeMap</code>; порядок вставки → <code>LinkedHashMap</code>; иначе → <code>HashMap</code>. Последовательность с индексом → <code>ArrayList</code>. Стек/очередь → <code>ArrayDeque</code>. Всегда минимум/максимум приоритета → <code>PriorityQueue</code>.
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 4</div>
            <p class="task-text">Чем опасен <code>Arrays.asList(...)</code> для новичка? Чем <code>List.of</code> отличается от обычного <code>ArrayList</code>? Что такое fail-fast итератор?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans4">Показать ответ</button>
        <div id="ans4" class="answer" role="region" aria-label="Ответ на вопрос 4">
          <strong>Ответ:</strong> <code>Arrays.asList</code> — список фиксированного размера поверх массива: <code>add</code>/<code>remove</code> бросят исключение (нужен <code>new ArrayList&lt;&gt;(...)</code>). <code>List.of</code> — неизменяемая фабрика (часто без <code>null</code>). Fail-fast: изменение структуры коллекции во время for-each «мимо» итератора → <code>ConcurrentModificationException</code>.
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 5</div>
            <p class="task-text">Как <code>Collections.sort</code> / <code>list.sort</code> и <code>Collections.binarySearch</code> связывают Collections Framework с алгоритмами модулей 1–3? Какое обязательное условие у binary search на списке?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans5">Показать ответ</button>
        <div id="ans5" class="answer" role="region" aria-label="Ответ на вопрос 5">
          <strong>Ответ:</strong> Структуры хранят данные; <code>Collections</code>/<code>Arrays</code> дают готовые сортировку и поиск поверх них (как уроки про sorting/searching). <code>binarySearch</code> требует <strong>отсортированный</strong> список — иначе результат бессмысленный, без ошибки компиляции.
        </div>
      </div>

      <h3>Практика — написать код</h3>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 1</div>
            <p class="task-text">Напишите метод <code>List&lt;String&gt; sortedCopy(List&lt;String&gt; src)</code>: вернуть <em>новый</em> список с теми же элементами в натуральном порядке сортировки, не меняя исходный. Используйте <code>ArrayList</code> + <code>sort</code>.</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans6">Показать ответ</button>
        <div id="ans6" class="answer" role="region" aria-label="Ответ на задание 1">
          <strong>Пример решения:</strong>
<pre><code class="language-java">static List&lt;String&gt; sortedCopy(List&lt;String&gt; src) {
    List&lt;String&gt; copy = new ArrayList&lt;&gt;(src);
    copy.sort(null); // natural order
    return copy;
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 2</div>
            <p class="task-text">Напишите <code>Set&lt;Integer&gt; intersection(Set&lt;Integer&gt; a, Set&lt;Integer&gt; b)</code> — новое множество общих элементов, не изменяя <code>a</code> и <code>b</code>.</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans7">Показать ответ</button>
        <div id="ans7" class="answer" role="region" aria-label="Ответ на задание 2">
          <strong>Пример решения:</strong>
<pre><code class="language-java">static Set&lt;Integer&gt; intersection(Set&lt;Integer&gt; a, Set&lt;Integer&gt; b) {
    Set&lt;Integer&gt; r = new HashSet&lt;&gt;(a);
    r.retainAll(b);
    return r;
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 3</div>
            <p class="task-text">Используя только <code>Deque&lt;Integer&gt;</code> на <code>ArrayDeque</code>, напишите <code>void push(Deque&lt;Integer&gt; st, int x)</code> и <code>int pop(Deque&lt;Integer&gt; st)</code> в дисциплине стека (LIFO). Не используйте класс <code>Stack</code>.</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans8">Показать ответ</button>
        <div id="ans8" class="answer" role="region" aria-label="Ответ на задание 3">
          <strong>Пример решения:</strong>
<pre><code class="language-java">static void push(Deque&lt;Integer&gt; st, int x) {
    st.push(x); // или addFirst / addLast — главное согласованно
}

static int pop(Deque&lt;Integer&gt; st) {
    return st.pop();
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 4</div>
            <p class="task-text">Дан отсортированный <code>List&lt;Integer&gt;</code>. Напишите <code>int indexOfSorted(List&lt;Integer&gt; list, int key)</code> через <code>Collections.binarySearch</code>: если найден — вернуть индекс; если нет — вернуть <code>-1</code> (не сырой отрицательный insertion point).</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans9">Показать ответ</button>
        <div id="ans9" class="answer" role="region" aria-label="Ответ на задание 4">
          <strong>Пример решения:</strong>
<pre><code class="language-java">static int indexOfSorted(List&lt;Integer&gt; list, int key) {
    int i = Collections.binarySearch(list, key);
    return i &gt;= 0 ? i : -1;
}</code></pre>
        </div>
      </div>

      <h3>Придумай алгоритм и напиши код</h3>

      <div class="task task-algo">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 5</div>
            <p class="task-text"><strong>Условие:</strong> реализовать простой «кэш с порядком вставки»: класс с методами <code>void put(String k, String v)</code>, <code>String get(String k)</code>, <code>List&lt;String&gt; keysInOrder()</code>. Внутри — <code>LinkedHashMap</code> (порядок вставки при обходе).</p>
          </div>
          <span class="task-badge badge-algo">Алгоритм</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans10">Показать ответ</button>
        <div id="ans10" class="answer" role="region" aria-label="Ответ на задание 5">
          <p><strong>Идея:</strong> <code>LinkedHashMap</code> совмещает быстрый lookup и предсказуемый порядок ключей при итерации.</p>
<pre><code class="language-java">class InsertOrderCache {
    private final Map&lt;String, String&gt; map = new LinkedHashMap&lt;&gt;();

    void put(String k, String v) { map.put(k, v); }

    String get(String k) { return map.get(k); }

    List&lt;String&gt; keysInOrder() {
        return new ArrayList&lt;&gt;(map.keySet());
    }
}</code></pre>
        </div>
      </div>

      <div class="task task-algo">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 6</div>
            <p class="task-text"><strong>Условие:</strong> дан <code>List&lt;String&gt;</code> (могут быть дубликаты и <code>null</code> не рассматриваем). Верните список элементов, которые встречаются <strong>больше одного раза</strong>, в порядке <em>первого</em> появления дубликата как «уже видели». Используйте комбинацию структур (например <code>HashSet</code> + <code>LinkedHashSet</code>).</p>
            <p class="task-text">Пример: <code>["a","b","a","c","b","a"]</code> → <code>["a","b"]</code>.</p>
            <p class="task-text">Напишите <code>List&lt;String&gt; duplicatesInOrder(List&lt;String&gt; list)</code>.</p>
          </div>
          <span class="task-badge badge-algo">Алгоритм</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans11">Показать ответ</button>
        <div id="ans11" class="answer" role="region" aria-label="Ответ на задание 6">
          <p><strong>Идея:</strong> <code>seen</code> — что уже встречали; <code>dups</code> — LinkedHashSet для уникальных дубликатов в порядке первого повторного появления.</p>
<pre><code class="language-java">static List&lt;String&gt; duplicatesInOrder(List&lt;String&gt; list) {
    Set&lt;String&gt; seen = new HashSet&lt;&gt;();
    Set&lt;String&gt; dups = new LinkedHashSet&lt;&gt;();
    for (String s : list) {
        if (!seen.add(s)) dups.add(s);
    }
    return new ArrayList&lt;&gt;(dups);
}</code></pre>
        </div>
      </div>

      <div class="task task-algo">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 7</div>
            <p class="task-text"><strong>Условие:</strong> смоделируйте очередь задач с приоритетом: чем <em>меньше</em> число приоритета, тем раньше выполнить. Класс с <code>void offer(String task, int priority)</code> и <code>String poll()</code> (вернуть задачу или <code>null</code>, если пусто). Внутри — <code>PriorityQueue</code> с компаратором по приоритету.</p>
          </div>
          <span class="task-badge badge-algo">Алгоритм</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans12">Показать ответ</button>
        <div id="ans12" class="answer" role="region" aria-label="Ответ на задание 7">
          <p><strong>Идея:</strong> хранить пары (task, priority); голова кучи — минимальный приоритет.</p>
<pre><code class="language-java">class PriorityTasks {
    private static class Item {
        final String task;
        final int priority;
        Item(String task, int priority) {
            this.task = task;
            this.priority = priority;
        }
    }

    private final PriorityQueue&lt;Item&gt; pq =
        new PriorityQueue&lt;&gt;(Comparator.comparingInt(i -&gt; i.priority));

    void offer(String task, int priority) {
        pq.offer(new Item(task, priority));
    }

    String poll() {
        Item it = pq.poll();
        return it == null ? null : it.task;
    }
}</code></pre>
        </div>
      </div>
"""

src = SRC.read_text(encoding="utf-8")
head = src[: src.index("<body>")]
top_and_open = src[src.index("<body>") : src.index('<div class="lesson-card">') + len('<div class="lesson-card">')]
script = src[src.index("  <script>") :]

html = (
    head.replace("Задания — Хеш-структуры", "Задания — Структуры данных в Java")
    + top_and_open
    + "\n"
    + BODY.rstrip()
    + "\n    </div>\n  </div>\n\n"
    + script
)

if "\ufffd" in html:
    raise SystemExit("U+FFFD in output")
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(html, encoding="utf-8")
print(f"Wrote {OUT.relative_to(ROOT)} chars={len(html)} tasks={html.count('class=\"task ')}")
