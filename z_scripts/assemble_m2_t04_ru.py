# -*- coding: utf-8 -*-
"""Assemble RU tasks for M2 L04 Linear Data Structures from L03 shell."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "Tasks" / "002 Algorithms & Data Structure" / "RU" / "03_divide_and_conquer_algorithms_tasks.html"
OUT = ROOT / "Tasks" / "002 Algorithms & Data Structure" / "RU" / "04_linear_data_structures_tasks.html"

BODY = r"""
      <h1>Модуль 2: Algorithms &amp; Data Structure (задания)</h1>
      <h2>Линейные структуры данных<br><span style="font-size:20px;font-weight:400;color:var(--ink-soft);">Linear Data Structures</span></h2>

      <h3>Вопросы</h3>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 1</div>
            <p class="task-text">Что означает «линейная» структура данных? Перечислите основные виды из урока (массив, динамический массив, связный список, стек, очередь, дек) и для каждого укажите одну характерную операцию или дисциплину доступа.</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans1">Показать ответ</button>
        <div id="ans1" class="answer" role="region" aria-label="Ответ на вопрос 1">
          <strong>Ответ:</strong> Элементы упорядочены в последовательность: у каждого (кроме концов) есть предыдущий и следующий по позиции/ссылке.
          <ul>
            <li><strong>Массив</strong> — доступ по индексу <code>O(1)</code>;</li>
            <li><strong>ArrayList</strong> — рост в конец (амортизированно <code>O(1)</code>);</li>
            <li><strong>LinkedList</strong> — вставка/удаление на концах при известном узле;</li>
            <li><strong>Стек</strong> — LIFO (<code>push</code>/<code>pop</code>);</li>
            <li><strong>Очередь</strong> — FIFO (<code>offer</code>/<code>poll</code>);</li>
            <li><strong>Дек</strong> — операции с обоих концов.</li>
          </ul>
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 2</div>
            <p class="task-text">Почему <code>add</code> в конец у <code>ArrayList</code> считают амортизированно <code>O(1)</code>, хотя иногда происходит resize за <code>O(n)</code>? Чем capacity отличается от size?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans2">Показать ответ</button>
        <div id="ans2" class="answer" role="region" aria-label="Ответ на вопрос 2">
          <strong>Ответ:</strong> Внутри — обычный массив. Когда места нет, выделяют больший массив и копируют элементы (<code>O(n)</code>), но это редко. На серии из <code>n</code> добавлений суммарная стоимость копирований линейна → среднее на операцию <code>O(1)</code>. <strong>size</strong> — сколько элементов реально занято; <strong>capacity</strong> — длина внутреннего массива (запас под будущие <code>add</code>).
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 3</div>
            <p class="task-text">Почему у <code>LinkedList</code> доступ по индексу <code>get(i)</code> — <code>O(n)</code>? Почему вызов <code>add(i, x)</code> тоже обычно <code>O(n)</code>, хотя «вставка по ссылке» дешёвая?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans3">Показать ответ</button>
        <div id="ans3" class="answer" role="region" aria-label="Ответ на вопрос 3">
          <strong>Ответ:</strong> Нет формулы адреса: чтобы найти i-й узел, нужно пройти ссылки. Сама вставка после <em>уже известного</em> узла — <code>O(1)</code>, но <code>add(i, x)</code> сначала ищет этот узел → поиск доминирует и даёт <code>O(n)</code>. Выигрыш появляется при работе через итератор, когда позиция уже есть.
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 4</div>
            <p class="task-text">Объясните разницу LIFO и FIFO. Приведите по одному «бытовому» и по одному «программному» примеру для стека и для очереди. Какую структуру в современном Java предпочитают вместо устаревшего класса <code>Stack</code>?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans4">Показать ответ</button>
        <div id="ans4" class="answer" role="region" aria-label="Ответ на вопрос 4">
          <strong>Ответ:</strong>
          <ul>
            <li><strong>LIFO (стек):</strong> стопка тарелок; проверка скобок / DFS / call stack.</li>
            <li><strong>FIFO (очередь):</strong> очередь в кассу; очередь задач / BFS / буфер сообщений.</li>
          </ul>
          <p style="margin-top:10px;">Вместо <code>Stack</code> — <code>ArrayDeque</code> (как стек через <code>push</code>/<code>pop</code> или <code>addLast</code>/<code>removeLast</code>).</p>
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 5</div>
            <p class="task-text">Когда разумно выбрать <code>ArrayList</code>, а когда сырой массив или <code>ArrayDeque</code>? Почему на практике <code>ArrayList</code> часто быстрее <code>LinkedList</code> даже там, где Big O «на стороне» списка?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans5">Показать ответ</button>
        <div id="ans5" class="answer" role="region" aria-label="Ответ на вопрос 5">
          <strong>Ответ:</strong>
          <ul>
            <li><strong>ArrayList</strong> — частый доступ по индексу, рост в конец;</li>
            <li><strong>сырой массив</strong> — фиксированный размер, примитивы без boxing;</li>
            <li><strong>ArrayDeque</strong> — стек / очередь / дек в однопоточном коде.</li>
          </ul>
          <p style="margin-top:10px;"><code>LinkedList</code> прыгает по куче (cache miss) и создаёт много мелких узлов (давление на GC). Contiguous-массив дружит с кэшем CPU — поэтому <code>ArrayList</code> часто выигрывает на реальных данных.</p>
        </div>
      </div>

      <h3>Практика — написать код</h3>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 1</div>
            <p class="task-text">Реализуйте стек целых чисел на массиве: методы <code>void push(int x)</code>, <code>int pop()</code>, <code>int peek()</code>, <code>boolean isEmpty()</code>. При переполнении внутреннего массива увеличьте capacity (например, в 2 раза). Проверьте: push 1,2,3 → peek → 3; pop → 3; pop → 2.</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans6">Показать ответ</button>
        <div id="ans6" class="answer" role="region" aria-label="Ответ на задание 1">
          <strong>Пример решения:</strong>
<pre><code class="language-java">class IntStack {
    private int[] a = new int[4];
    private int size = 0;

    void push(int x) {
        if (size == a.length) {
            int[] b = new int[a.length * 2];
            System.arraycopy(a, 0, b, 0, size);
            a = b;
        }
        a[size++] = x;
    }

    int pop() {
        if (size == 0) throw new IllegalStateException("empty");
        return a[--size];
    }

    int peek() {
        if (size == 0) throw new IllegalStateException("empty");
        return a[size - 1];
    }

    boolean isEmpty() { return size == 0; }
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 2</div>
            <p class="task-text">Используя <code>Queue&lt;String&gt;</code> на базе <code>ArrayDeque</code>, смоделируйте обслуживание: в очередь поступают <code>"A"</code>, <code>"B"</code>, <code>"C"</code>. Пока очередь не пуста — <code>poll</code> и печатайте элемент. Какой порядок вывода и почему?</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans7">Показать ответ</button>
        <div id="ans7" class="answer" role="region" aria-label="Ответ на задание 2">
          <strong>Пример решения:</strong>
<pre><code class="language-java">Queue&lt;String&gt; q = new ArrayDeque&lt;&gt;();
q.offer("A");
q.offer("B");
q.offer("C");
while (!q.isEmpty()) {
    System.out.println(q.poll());
}
// A, затем B, затем C — FIFO</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 3</div>
            <p class="task-text">Напишите метод <code>void reverse(Deque&lt;Integer&gt; stack)</code>, который разворачивает стек <em>на месте</em>, используя только одну дополнительную очередь (<code>Queue</code>) или второй стек (на ваш выбор). Покажите вариант с очередью.</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans8">Показать ответ</button>
        <div id="ans8" class="answer" role="region" aria-label="Ответ на задание 3">
          <strong>Пример решения</strong> (стек = <code>ArrayDeque</code>, верх — <code>peekLast</code>/<code>pollLast</code>):
<pre><code class="language-java">static void reverse(Deque&lt;Integer&gt; stack) {
    Queue&lt;Integer&gt; q = new ArrayDeque&lt;&gt;();
    while (!stack.isEmpty()) q.offer(stack.pollLast());
    while (!q.isEmpty()) stack.addLast(q.poll());
}</code></pre>
          <p style="margin-top:10px;">Идея: вынимая с вершины в очередь (FIFO), затем возвращая в стек, меняем порядок.</p>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 4</div>
            <p class="task-text">Дан <code>ArrayList&lt;Integer&gt;</code>. Напишите <code>int removeAllValue(List&lt;Integer&gt; list, int x)</code> — удалить все вхождения <code>x</code> и вернуть, сколько удалили. Не создавайте новый список: работайте с тем же (можно через итератор или аккуратный сдвиг).</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans9">Показать ответ</button>
        <div id="ans9" class="answer" role="region" aria-label="Ответ на задание 4">
          <strong>Пример решения</strong> (двух указателей — без «дыр» и лишних сдвигов):
<pre><code class="language-java">static int removeAllValue(List&lt;Integer&gt; list, int x) {
    int w = 0;
    for (int r = 0; r &lt; list.size(); r++) {
        if (!list.get(r).equals(x)) {
            list.set(w++, list.get(r));
        }
    }
    int removed = list.size() - w;
    while (list.size() &gt; w) list.remove(list.size() - 1);
    return removed;
}</code></pre>
        </div>
      </div>

      <h3>Придумай алгоритм и напиши код</h3>

      <div class="task task-algo">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 5</div>
            <p class="task-text"><strong>Условие:</strong> проверить, правильно ли расставлены скобки в строке, содержащей только <code>()[]{}</code>. Пустая строка — корректна. Используйте стек.</p>
            <p class="task-text">Примеры: <code>"([]){}"</code> → <code>true</code>; <code>"([)]"</code> → <code>false</code>; <code>"((("</code> → <code>false</code>.</p>
            <p class="task-text">Напишите <code>boolean isBalanced(String s)</code>.</p>
          </div>
          <span class="task-badge badge-algo">Алгоритм</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans10">Показать ответ</button>
        <div id="ans10" class="answer" role="region" aria-label="Ответ на задание 5">
          <p><strong>Идея:</strong> открывающая → push; закрывающая → pop и сверка пары; в конце стек должен быть пуст.</p>
<pre><code class="language-java">static boolean isBalanced(String s) {
    Deque&lt;Character&gt; st = new ArrayDeque&lt;&gt;();
    for (char c : s.toCharArray()) {
        if (c == '(' || c == '[' || c == '{') {
            st.push(c);
        } else {
            if (st.isEmpty()) return false;
            char o = st.pop();
            if (c == ')' &amp;&amp; o != '(') return false;
            if (c == ']' &amp;&amp; o != '[') return false;
            if (c == '}' &amp;&amp; o != '{') return false;
        }
    }
    return st.isEmpty();
}</code></pre>
        </div>
      </div>

      <div class="task task-algo">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 6</div>
            <p class="task-text"><strong>Условие:</strong> «история браузера» — две операции: переход на URL и «назад». Реализуйте класс с методами <code>void visit(String url)</code>, <code>String back()</code>, <code>String current()</code>. При <code>visit</code> текущая страница уходит в стек «назад»; <code>back</code> возвращает предыдущую (если есть). Достаточно одного стека назад + поля current.</p>
          </div>
          <span class="task-badge badge-algo">Алгоритм</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans11">Показать ответ</button>
        <div id="ans11" class="answer" role="region" aria-label="Ответ на задание 6">
          <p><strong>Идея:</strong> LIFO стека естественно моделирует «последняя посещённая до текущей».</p>
<pre><code class="language-java">class BrowserHistory {
    private final Deque&lt;String&gt; back = new ArrayDeque&lt;&gt;();
    private String current;

    void visit(String url) {
        if (current != null) back.push(current);
        current = url;
    }

    String back() {
        if (back.isEmpty()) return current;
        current = back.pop();
        return current;
    }

    String current() { return current; }
}</code></pre>
        </div>
      </div>

      <div class="task task-algo">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 7</div>
            <p class="task-text"><strong>Условие:</strong> дан массив целых <code>temps</code> — дневные температуры. Для каждого дня найти, через сколько дней станет <em>строго теплее</em>; если такого дня нет — <code>0</code>. Нужен алгоритм лучше наивного <code>O(n²)</code>: используйте стек индексов (классическая задача «next greater»).</p>
            <p class="task-text">Пример: <code>{73, 74, 75, 71, 69, 72, 76, 73}</code> → <code>{1, 1, 4, 2, 1, 1, 0, 0}</code>.</p>
            <p class="task-text">Напишите <code>int[] dailyTemperatures(int[] temps)</code>.</p>
          </div>
          <span class="task-badge badge-algo">Алгоритм</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans12">Показать ответ</button>
        <div id="ans12" class="answer" role="region" aria-label="Ответ на задание 7">
          <p><strong>Идея:</strong> монотонный убывающий стек индексов: пока текущая температура выше вершины — закрываем ожидание и пишем разницу дней.</p>
<pre><code class="language-java">static int[] dailyTemperatures(int[] temps) {
    int n = temps.length;
    int[] ans = new int[n];
    Deque&lt;Integer&gt; st = new ArrayDeque&lt;&gt;(); // индексы
    for (int i = 0; i &lt; n; i++) {
        while (!st.isEmpty() &amp;&amp; temps[i] &gt; temps[st.peek()]) {
            int j = st.pop();
            ans[j] = i - j;
        }
        st.push(i);
    }
    return ans;
}</code></pre>
        </div>
      </div>
"""

src = SRC.read_text(encoding="utf-8")
head = src[: src.index("<body>")]
# keep RU topbar + page shell from L03, replace lesson-card inner
top_and_open = src[src.index("<body>") : src.index('<div class="lesson-card">') + len('<div class="lesson-card">')]
script = src[src.index("  <script>") :]

html = (
    head.replace("Задания — Разделяй и властвуй", "Задания — Линейные структуры данных")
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
