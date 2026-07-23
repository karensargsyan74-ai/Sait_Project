# -*- coding: utf-8 -*-
"""Assemble RU tasks for M2 L05 Non-Linear Data Structures from L04 shell."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "Tasks" / "002 Algorithms & Data Structure" / "RU" / "04_linear_data_structures_tasks.html"
OUT = ROOT / "Tasks" / "002 Algorithms & Data Structure" / "RU" / "05_non_linear_data_structures_tasks.html"

BODY = r"""
      <h1>Модуль 2: Algorithms &amp; Data Structure (задания)</h1>
      <h2>Нелинейные структуры данных<br><span style="font-size:20px;font-weight:400;color:var(--ink-soft);">Non-Linear Data Structures</span></h2>

      <h3>Вопросы</h3>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 1</div>
            <p class="task-text">Чем нелинейные структуры отличаются от линейных? Назовите два больших семейства из урока и объясните, почему дерево считают частным случаем графа, но на практике изучают отдельно.</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans1">Показать ответ</button>
        <div id="ans1" class="answer" role="region" aria-label="Ответ на вопрос 1">
          <strong>Ответ:</strong> В линейных у каждого элемента (кроме концов) один «предыдущий» и один «следующий». В нелинейных возможны ветвления: у узла несколько соседей/детей.
          <p style="margin-top:10px;">Семейства: <strong>деревья</strong> и <strong>графы</strong> (куча — дерево по форме, часто массив по хранению). Дерево = связный ациклический граф (часто с корнем). Отдельно удобно: для деревьев — обходы и BST, для графов — BFS/DFS, циклы, кратчайшие пути.</p>
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 2</div>
            <p class="task-text">Перечислите четыре классических обхода бинарного дерева (pre / in / post / level-order). Для каждого укажите порядок «узел / дети» и одно типичное применение. Какой обход на BST даёт отсортированные ключи?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans2">Показать ответ</button>
        <div id="ans2" class="answer" role="region" aria-label="Ответ на вопрос 2">
          <strong>Ответ:</strong>
          <ul>
            <li><strong>Pre-order</strong> — узел → лево → право (копирование структуры, префикс);</li>
            <li><strong>In-order</strong> — лево → узел → право (<strong>на BST — отсортированный порядок</strong>);</li>
            <li><strong>Post-order</strong> — лево → право → узел (удаление снизу вверх, вычисление поддеревьев);</li>
            <li><strong>Level-order (BFS)</strong> — по уровням, очередь (слой за слоем).</li>
          </ul>
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 3</div>
            <p class="task-text">Почему поиск и вставка в BST стоят <code>O(h)</code>, а не всегда <code>O(log n)</code>? Что происходит с вырожденным деревом (как цепочка)? Какую структуру в Java берут, когда нужен упорядоченный словарь с гарантией <code>O(log n)</code>?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans3">Показать ответ</button>
        <div id="ans3" class="answer" role="region" aria-label="Ответ на вопрос 3">
          <strong>Ответ:</strong> На каждом шаге отбрасывается одно поддерево, но глубина пути = высота <code>h</code>. В сбалансированном случае <code>h ≈ log n</code>; если вставлять ключи по возрастанию без балансировки, дерево становится цепочкой и <code>h = n</code> → операции <code>O(n)</code>. В Java: <code>TreeMap</code> / <code>TreeSet</code> (красно-чёрное дерево) — гарантия <code>O(log n)</code>.
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 4</div>
            <p class="task-text">Чем куча (heap) отличается от BST по назначению? Как min-heap и max-heap хранят «приоритет»? Какой класс Java используют для кучи по умолчанию и как получить max-heap?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans4">Показать ответ</button>
        <div id="ans4" class="answer" role="region" aria-label="Ответ на вопрос 4">
          <strong>Ответ:</strong> Куча быстро отвечает «какой сейчас минимум/максимум приоритета» (<code>peek</code>/<code>poll</code> ~ <code>O(log n)</code> на извлечение), но <em>не</em> даёт быстрый поиск произвольного ключа как BST. Min-heap: родитель ≤ дети; max-heap: родитель ≥ дети. В Java — <code>PriorityQueue</code> (по умолчанию min-heap); для max-heap — <code>Comparator.reverseOrder()</code> или свой компаратор.
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 5</div>
            <p class="task-text">Когда выбирать списки смежности, а когда матрицу? Чем BFS отличается от DFS по структуре данных и типичной задаче? Почему на общем графе с циклами обязательно множество <code>visited</code>/<code>seen</code>?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans5">Показать ответ</button>
        <div id="ans5" class="answer" role="region" aria-label="Ответ на вопрос 5">
          <strong>Ответ:</strong>
          <ul>
            <li><strong>Списки</strong> — разреженный граф, обходы по соседям; <strong>матрица</strong> — плотный граф или частые проверки «есть ли ребро?».</li>
            <li><strong>BFS</strong> — очередь, кратчайший путь при единичных весах; <strong>DFS</strong> — стек/рекурсия, «уйти вглубь», топосорт/компоненты.</li>
            <li>Без <code>visited</code> на цикле обход зациклится. В чистом дереве циклов нет — там visited иногда опускают.</li>
          </ul>
        </div>
      </div>

      <h3>Практика — написать код</h3>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 1</div>
            <p class="task-text">Дан класс узла бинарного дерева:</p>
<pre><code class="language-java">class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int v) { val = v; }
}</code></pre>
            <p class="task-text">Напишите <code>void inorder(TreeNode root, List&lt;Integer&gt; out)</code> — in-order обход, ключи добавлять в <code>out</code>. Для BST-дерева <code>8</code> с детьми <code>3</code> и <code>10</code>, у <code>3</code> дети <code>1</code> и <code>6</code>, ожидайте <code>[1, 3, 6, 8, 10]</code>.</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans6">Показать ответ</button>
        <div id="ans6" class="answer" role="region" aria-label="Ответ на задание 1">
          <strong>Пример решения:</strong>
<pre><code class="language-java">static void inorder(TreeNode root, List&lt;Integer&gt; out) {
    if (root == null) return;
    inorder(root.left, out);
    out.add(root.val);
    inorder(root.right, out);
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 2</div>
            <p class="task-text">Напишите <code>TreeNode searchBST(TreeNode root, int x)</code> — поиск в BST: вернуть узел с ключом <code>x</code> или <code>null</code>. Сложность должна быть <code>O(h)</code>, без полного обхода всего дерева.</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans7">Показать ответ</button>
        <div id="ans7" class="answer" role="region" aria-label="Ответ на задание 2">
          <strong>Пример решения:</strong>
<pre><code class="language-java">static TreeNode searchBST(TreeNode root, int x) {
    TreeNode cur = root;
    while (cur != null) {
        if (x == cur.val) return cur;
        cur = (x &lt; cur.val) ? cur.left : cur.right;
    }
    return null;
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 3</div>
            <p class="task-text">Напишите <code>List&lt;Integer&gt; levelOrder(TreeNode root)</code> — level-order (BFS) значения узлов слева направо. Используйте очередь (<code>ArrayDeque</code>).</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans8">Показать ответ</button>
        <div id="ans8" class="answer" role="region" aria-label="Ответ на задание 3">
          <strong>Пример решения:</strong>
<pre><code class="language-java">static List&lt;Integer&gt; levelOrder(TreeNode root) {
    List&lt;Integer&gt; res = new ArrayList&lt;&gt;();
    if (root == null) return res;
    Queue&lt;TreeNode&gt; q = new ArrayDeque&lt;&gt;();
    q.offer(root);
    while (!q.isEmpty()) {
        TreeNode n = q.poll();
        res.add(n.val);
        if (n.left != null) q.offer(n.left);
        if (n.right != null) q.offer(n.right);
    }
    return res;
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 4</div>
            <p class="task-text">Используя <code>PriorityQueue&lt;Integer&gt;</code>, напишите метод <code>int[] topKSmallest(int[] a, int k)</code>: вернуть <code>k</code> наименьших элементов массива в <em>возрастающем</em> порядке. Можно создать кучу из всех элементов и <code>poll</code> <code>k</code> раз (для учебного размера <code>n</code> этого достаточно).</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans9">Показать ответ</button>
        <div id="ans9" class="answer" role="region" aria-label="Ответ на задание 4">
          <strong>Пример решения:</strong>
<pre><code class="language-java">static int[] topKSmallest(int[] a, int k) {
    PriorityQueue&lt;Integer&gt; pq = new PriorityQueue&lt;&gt;();
    for (int x : a) pq.offer(x);
    int[] ans = new int[k];
    for (int i = 0; i &lt; k; i++) ans[i] = pq.poll();
    return ans;
}</code></pre>
        </div>
      </div>

      <h3>Придумай алгоритм и напиши код</h3>

      <div class="task task-algo">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 5</div>
            <p class="task-text"><strong>Условие:</strong> проверить, является ли бинарное дерево <strong>корректным BST</strong>: для каждого узла все ключи слева строго меньше, справа — строго больше (без дубликатов). Напишите <code>boolean isValidBST(TreeNode root)</code>.</p>
            <p class="task-text">Подсказка: передавайте допустимый интервал <code>(low, high)</code> при спуске, либо собирайте in-order и проверяйте строгое возрастание.</p>
          </div>
          <span class="task-badge badge-algo">Алгоритм</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans10">Показать ответ</button>
        <div id="ans10" class="answer" role="region" aria-label="Ответ на задание 5">
          <p><strong>Идея:</strong> у каждого узла ключ должен лежать строго внутри диапазона родителя; левому ребёнку сужаем <code>high</code>, правому — <code>low</code>.</p>
<pre><code class="language-java">static boolean isValidBST(TreeNode root) {
    return valid(root, null, null);
}

static boolean valid(TreeNode n, Integer low, Integer high) {
    if (n == null) return true;
    if (low != null &amp;&amp; n.val &lt;= low) return false;
    if (high != null &amp;&amp; n.val &gt;= high) return false;
    return valid(n.left, low, n.val) &amp;&amp; valid(n.right, n.val, high);
}</code></pre>
        </div>
      </div>

      <div class="task task-algo">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 6</div>
            <p class="task-text"><strong>Условие:</strong> граф задан списками смежности <code>List&lt;List&lt;Integer&gt;&gt; g</code> (неориентированный, вершины <code>0..n-1</code>). Найдите длину кратчайшего пути (число рёбер) от <code>start</code> до <code>target</code>. Если путь недостижим — верните <code>-1</code>. Используйте BFS.</p>
            <p class="task-text">Напишите <code>int shortestPath(List&lt;List&lt;Integer&gt;&gt; g, int start, int target)</code>.</p>
          </div>
          <span class="task-badge badge-algo">Алгоритм</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans11">Показать ответ</button>
        <div id="ans11" class="answer" role="region" aria-label="Ответ на задание 6">
          <p><strong>Идея:</strong> BFS даёт минимальное число рёбер в невзвешенном графе; храните дистанцию в массиве или вместе с вершиной в очереди.</p>
<pre><code class="language-java">static int shortestPath(List&lt;List&lt;Integer&gt;&gt; g, int start, int target) {
    if (start == target) return 0;
    int n = g.size();
    boolean[] seen = new boolean[n];
    Queue&lt;int[]&gt; q = new ArrayDeque&lt;&gt;(); // {vertex, dist}
    q.offer(new int[]{start, 0});
    seen[start] = true;
    while (!q.isEmpty()) {
        int[] cur = q.poll();
        for (int v : g.get(cur[0])) {
            if (seen[v]) continue;
            if (v == target) return cur[1] + 1;
            seen[v] = true;
            q.offer(new int[]{v, cur[1] + 1});
        }
    }
    return -1;
}</code></pre>
        </div>
      </div>

      <div class="task task-algo">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 7</div>
            <p class="task-text"><strong>Условие:</strong> неориентированный граф списками смежности. Проверьте, есть ли в нём <strong>цикл</strong>. Напишите <code>boolean hasCycle(List&lt;List&lt;Integer&gt;&gt; g)</code>.</p>
            <p class="task-text">Идея: DFS/BFS с пометкой «откуда пришли» — сосед, отличный от родителя и уже visited, означает цикл. Граф может быть несвязным: запускайте обход из каждой непосещённой вершины.</p>
          </div>
          <span class="task-badge badge-algo">Алгоритм</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans12">Показать ответ</button>
        <div id="ans12" class="answer" role="region" aria-label="Ответ на задание 7">
          <p><strong>Идея:</strong> при обходе не считайте ребро «назад к родителю» циклом; любой другой повторный вход в visited — цикл.</p>
<pre><code class="language-java">static boolean hasCycle(List&lt;List&lt;Integer&gt;&gt; g) {
    int n = g.size();
    boolean[] seen = new boolean[n];
    for (int i = 0; i &lt; n; i++) {
        if (!seen[i] &amp;&amp; dfsCycle(g, i, -1, seen)) return true;
    }
    return false;
}

static boolean dfsCycle(List&lt;List&lt;Integer&gt;&gt; g, int u, int parent, boolean[] seen) {
    seen[u] = true;
    for (int v : g.get(u)) {
        if (v == parent) continue;
        if (seen[v]) return true;
        if (dfsCycle(g, v, u, seen)) return true;
    }
    return false;
}</code></pre>
        </div>
      </div>
"""

src = SRC.read_text(encoding="utf-8")
head = src[: src.index("<body>")]
top_and_open = src[src.index("<body>") : src.index('<div class="lesson-card">') + len('<div class="lesson-card">')]
script = src[src.index("  <script>") :]

html = (
    head.replace("Задания — Линейные структуры данных", "Задания — Нелинейные структуры данных")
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
