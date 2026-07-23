# -*- coding: utf-8 -*-
"""Assemble RU tasks for M2 L06 Hash-Based Structures from L05 shell."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "Tasks" / "002 Algorithms & Data Structure" / "RU" / "05_non_linear_data_structures_tasks.html"
OUT = ROOT / "Tasks" / "002 Algorithms & Data Structure" / "RU" / "06_hash_based_structures_tasks.html"

BODY = r"""
      <h1>Модуль 2: Algorithms &amp; Data Structure (задания)</h1>
      <h2>Хеш-структуры<br><span style="font-size:20px;font-weight:400;color:var(--ink-soft);">Hash-Based Structures</span></h2>

      <h3>Вопросы</h3>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 1</div>
            <p class="task-text">Опишите путь ключа в хеш-таблице: от ключа до значения. Что такое корзина (bucket) и зачем нужна хеш-функция? Почему «средний <code>O(1)</code>» — не гарантия каждой операции?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans1">Показать ответ</button>
        <div id="ans1" class="answer" role="region" aria-label="Ответ на вопрос 1">
          <strong>Ответ:</strong> Ключ → <code>hash(k)</code> → индекс в массиве корзин → поиск/вставка в корзине → значение. Корзина — ячейка массива, куда могут попасть несколько ключей. Хеш распределяет ключи по индексам. Средний <code>O(1)</code> предполагает хорошее распределение и умеренный load factor; при плохом хеше или переполнении корзин стоимость растёт (длинные цепочки).
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 2</div>
            <p class="task-text">Что такое коллизия? Как в современном JDK <code>HashMap</code> обрабатывает длинные цепочки в корзине? Почему capacity = 4 и много ключей с одним индексом плохо для <code>get</code>?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans2">Показать ответ</button>
        <div id="ans2" class="answer" role="region" aria-label="Ответ на вопрос 2">
          <strong>Ответ:</strong> Коллизия — разные ключи получили один индекс корзины (это нормально). В JDK — цепочки узлов; при длинной цепочке (и достаточной capacity) корзина может <strong>treeify</strong> — превратиться в дерево, чтобы не деградировать к <code>O(n)</code>. Маленькая capacity + один индекс → все в одной корзине → <code>get</code> линейно смотрит цепочку.
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 3</div>
            <p class="task-text">Что такое load factor? Какой он по умолчанию у <code>HashMap</code>? Зачем задавать initial capacity, если заранее известно примерно число ключей?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans3">Показать ответ</button>
        <div id="ans3" class="answer" role="region" aria-label="Ответ на вопрос 3">
          <strong>Ответ:</strong> Load factor — порог заполненности (size / capacity), при превышении таблица растёт (resize). По умолчанию ≈ <code>0.75</code>: компромисс между памятью и коллизиями. Заранее заданная capacity уменьшает число дорогих resize при прогреве.
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 4</div>
            <p class="task-text">Сформулируйте контракт <code>equals</code>/<code>hashCode</code>. Что будет, если два «равных» по <code>equals</code> объекта имеют разный <code>hashCode</code>? Почему мутабельный ключ после <code>put</code> — ловушка?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans4">Показать ответ</button>
        <div id="ans4" class="answer" role="region" aria-label="Ответ на вопрос 4">
          <strong>Ответ:</strong> Если <code>a.equals(b)</code>, то <code>a.hashCode() == b.hashCode()</code> обязательно; одинаковый хеш не означает равенство. Разный хеш у «равных» ключей → разные корзины → map считает их разными («положил — не нахожу»). Изменили поле, входящее в хеш, после <code>put</code> → ключ ищут в новой корзине, а лежит в старой.
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 5</div>
            <p class="task-text">Когда выбрать <code>HashMap</code>, <code>LinkedHashMap</code>, <code>TreeMap</code>, <code>HashSet</code>? Чем <code>HashSet</code> связан с <code>HashMap</code> внутри?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans5">Показать ответ</button>
        <div id="ans5" class="answer" role="region" aria-label="Ответ на вопрос 5">
          <strong>Ответ:</strong>
          <ul>
            <li><strong>HashMap</strong> — быстрый exact lookup, порядок не нужен;</li>
            <li><strong>LinkedHashMap</strong> — нужен порядок вставки при обходе;</li>
            <li><strong>TreeMap</strong> — нужен sorted order / диапазоны ключей;</li>
            <li><strong>HashSet</strong> — множество уникальных элементов.</li>
          </ul>
          <p style="margin-top:10px;"><code>HashSet</code> внутри — по сути <code>HashMap</code>, где элемент = ключ, значение = заглушка; те же правила <code>equals</code>/<code>hashCode</code>.</p>
        </div>
      </div>

      <h3>Практика — написать код</h3>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 1</div>
            <p class="task-text">Напишите <code>Map&lt;String, Integer&gt; wordCount(String[] words)</code> — частота каждого слова. Используйте <code>HashMap</code> и <code>merge</code> или <code>getOrDefault</code>. Пример: <code>{"a","b","a"}</code> → <code>a→2, b→1</code>.</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans6">Показать ответ</button>
        <div id="ans6" class="answer" role="region" aria-label="Ответ на задание 1">
          <strong>Пример решения:</strong>
<pre><code class="language-java">static Map&lt;String, Integer&gt; wordCount(String[] words) {
    Map&lt;String, Integer&gt; m = new HashMap&lt;&gt;();
    for (String w : words) {
        m.merge(w, 1, Integer::sum);
    }
    return m;
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 2</div>
            <p class="task-text">Напишите <code>boolean hasUniqueChars(String s)</code> — все ли символы в строке уникальны. Используйте <code>HashSet&lt;Character&gt;</code>. Пустая строка — <code>true</code>.</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans7">Показать ответ</button>
        <div id="ans7" class="answer" role="region" aria-label="Ответ на задание 2">
          <strong>Пример решения:</strong>
<pre><code class="language-java">static boolean hasUniqueChars(String s) {
    Set&lt;Character&gt; seen = new HashSet&lt;&gt;();
    for (char c : s.toCharArray()) {
        if (!seen.add(c)) return false;
    }
    return true;
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 3</div>
            <p class="task-text">Дан класс:</p>
<pre><code class="language-java">class UserId {
    final int id;
    UserId(int id) { this.id = id; }
}</code></pre>
            <p class="task-text">Переопределите <code>equals</code> и <code>hashCode</code> так, чтобы два <code>UserId</code> с одинаковым <code>id</code> считались одним ключом в <code>HashMap</code>. Поля только <code>id</code>.</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans8">Показать ответ</button>
        <div id="ans8" class="answer" role="region" aria-label="Ответ на задание 3">
          <strong>Пример решения:</strong>
<pre><code class="language-java">class UserId {
    final int id;
    UserId(int id) { this.id = id; }

    @Override
    public boolean equals(Object o) {
        if (this == o) return true;
        if (!(o instanceof UserId)) return false;
        return id == ((UserId) o).id;
    }

    @Override
    public int hashCode() {
        return Integer.hashCode(id);
    }
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 4</div>
            <p class="task-text">Напишите <code>List&lt;String&gt; firstUniqueOrder(String[] items)</code>: вернуть элементы в порядке <em>первого</em> появления, без дубликатов. Подсказка: <code>LinkedHashSet</code> или <code>LinkedHashMap</code>.</p>
            <p class="task-text">Пример: <code>{"b","a","b","c","a"}</code> → <code>["b","a","c"]</code>.</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans9">Показать ответ</button>
        <div id="ans9" class="answer" role="region" aria-label="Ответ на задание 4">
          <strong>Пример решения:</strong>
<pre><code class="language-java">static List&lt;String&gt; firstUniqueOrder(String[] items) {
    return new ArrayList&lt;&gt;(new LinkedHashSet&lt;&gt;(Arrays.asList(items)));
}</code></pre>
        </div>
      </div>

      <h3>Придумай алгоритм и напиши код</h3>

      <div class="task task-algo">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 5</div>
            <p class="task-text"><strong>Условие:</strong> даны два массива целых. Верните <code>true</code>, если они содержат <strong>один и тот же набор значений с теми же частотами</strong> (анаграммы массивов), иначе <code>false</code>. Порядок не важен. Используйте хеш-таблицу частот (не сортировку — для тренировки map).</p>
            <p class="task-text">Пример: <code>{1,2,2,3}</code> и <code>{3,2,1,2}</code> → <code>true</code>; <code>{1,2}</code> и <code>{1,1,2}</code> → <code>false</code>.</p>
            <p class="task-text">Напишите <code>boolean sameMultiset(int[] a, int[] b)</code>.</p>
          </div>
          <span class="task-badge badge-algo">Алгоритм</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans10">Показать ответ</button>
        <div id="ans10" class="answer" role="region" aria-label="Ответ на задание 5">
          <p><strong>Идея:</strong> посчитать частоты одного массива, вычесть частоты второго; все счётчики должны стать нулём (и длины равны).</p>
<pre><code class="language-java">static boolean sameMultiset(int[] a, int[] b) {
    if (a.length != b.length) return false;
    Map&lt;Integer, Integer&gt; freq = new HashMap&lt;&gt;();
    for (int x : a) freq.merge(x, 1, Integer::sum);
    for (int x : b) {
        Integer c = freq.get(x);
        if (c == null) return false;
        if (c == 1) freq.remove(x);
        else freq.put(x, c - 1);
    }
    return freq.isEmpty();
}</code></pre>
        </div>
      </div>

      <div class="task task-algo">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 6</div>
            <p class="task-text"><strong>Условие:</strong> дан массив целых и целевая сумма <code>target</code>. Найдите <strong>индексы двух разных</strong> элементов, сумма которых равна <code>target</code> (ровно одна пара гарантируется). Нужно среднее <code>O(n)</code>: один проход с <code>HashMap</code> «значение → индекс».</p>
            <p class="task-text">Пример: <code>{2, 7, 11, 15}</code>, <code>target = 9</code> → <code>{0, 1}</code>.</p>
            <p class="task-text">Напишите <code>int[] twoSum(int[] nums, int target)</code>.</p>
          </div>
          <span class="task-badge badge-algo">Алгоритм</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans11">Показать ответ</button>
        <div id="ans11" class="answer" role="region" aria-label="Ответ на задание 6">
          <p><strong>Идея:</strong> для текущего <code>x</code> ищем, встречался ли уже <code>target - x</code>; если да — вернуть пару индексов; иначе запомнить <code>x</code>.</p>
<pre><code class="language-java">static int[] twoSum(int[] nums, int target) {
    Map&lt;Integer, Integer&gt; seen = new HashMap&lt;&gt;();
    for (int i = 0; i &lt; nums.length; i++) {
        int need = target - nums[i];
        if (seen.containsKey(need)) {
            return new int[]{seen.get(need), i};
        }
        seen.put(nums[i], i);
    }
    throw new IllegalArgumentException("no pair");
}</code></pre>
        </div>
      </div>

      <div class="task task-algo">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 7</div>
            <p class="task-text"><strong>Условие:</strong> дан массив строк. Сгруппируйте <strong>анаграммы</strong>: слова из одних и тех же букв (без учёта порядка) попадают в одну группу. Верните список групп (порядок групп и слов внутри не важен для проверки идеи).</p>
            <p class="task-text">Пример: <code>{"eat","tea","tan","ate","nat","bat"}</code> → группы вроде <code>{eat,tea,ate}</code>, <code>{tan,nat}</code>, <code>{bat}</code>.</p>
            <p class="task-text">Напишите <code>List&lt;List&lt;String&gt;&gt; groupAnagrams(String[] words)</code>. Ключ в map — например отсортированная строка букв.</p>
          </div>
          <span class="task-badge badge-algo">Алгоритм</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans12">Показать ответ</button>
        <div id="ans12" class="answer" role="region" aria-label="Ответ на задание 7">
          <p><strong>Идея:</strong> канонический ключ анаграммы = буквы в отсортированном порядке; все слова с одним ключом — одна группа в <code>HashMap</code>.</p>
<pre><code class="language-java">static List&lt;List&lt;String&gt;&gt; groupAnagrams(String[] words) {
    Map&lt;String, List&lt;String&gt;&gt; groups = new HashMap&lt;&gt;();
    for (String w : words) {
        char[] cs = w.toCharArray();
        Arrays.sort(cs);
        String key = new String(cs);
        groups.computeIfAbsent(key, k -&gt; new ArrayList&lt;&gt;()).add(w);
    }
    return new ArrayList&lt;&gt;(groups.values());
}</code></pre>
        </div>
      </div>
"""

src = SRC.read_text(encoding="utf-8")
head = src[: src.index("<body>")]
top_and_open = src[src.index("<body>") : src.index('<div class="lesson-card">') + len('<div class="lesson-card">')]
script = src[src.index("  <script>") :]

html = (
    head.replace("Задания — Нелинейные структуры данных", "Задания — Хеш-структуры")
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
