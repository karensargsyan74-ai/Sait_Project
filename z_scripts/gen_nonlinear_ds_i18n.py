# -*- coding: utf-8 -*-
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "lessons" / "002 Algorithms & Data Structure"
RU = (BASE / "RU" / "05_non_linear_data_structures.html").read_text(encoding="utf-8")
head = RU[: RU.index("</head>") + len("</head>")]
script = RU[RU.index("  <script>"):].replace(
    "        if (targetLang !== 'RU') return;\n        ",
    "        ",
)

EN_BODY = r'''
<body>
  <div class="topbar">
    <a class="logo" href="../../../index.html?lang=EN" aria-label="Open home page">
      <div class="icon">J</div>
      <div><div>Java Lessons</div><div style="font-size:13px;opacity:.9">Learning site</div></div>
    </a>
    <div class="menu">
      <a class="menu-item active" href="../../../index.html?lang=EN">Lessons &amp; Tasks</a>
      <a class="menu-item soon" href="#" title="Coming soon">Tests</a>
    </div>
    <div class="lang-switcher">
      <button type="button" class="lang-button active" data-lang="EN">EN</button>
      <button type="button" class="lang-button" data-lang="RU">RU</button>
      <button type="button" class="lang-button" data-lang="AM">AM</button>
    </div>
  </div>
  <div class="page"><div class="lesson-card">
      <h1>Module 2: Algorithms &amp; Data Structure</h1>
      <h2>Non-Linear Data Structures<br><span style="font-size:20px; font-weight:400; color:var(--ink-soft);">Нелинейные структуры данных</span></h2>

<h3>5.1. Linear vs non-linear</h3>
<p>A <strong>non-linear structure</strong> links elements not in a single chain: a node may have several neighbors/children. Typical families: <strong>trees</strong> and <strong>graphs</strong>. A <strong>heap</strong> is often treated separately as a special tree shape.</p>
<table>
<thead><tr><th></th><th>Linear</th><th>Non-linear</th></tr></thead>
<tbody>
<tr><td>Links</td><td>prev / next</td><td>parent/children, edges</td></tr>
<tr><td>Examples</td><td>array, list, stack, queue</td><td>tree, graph, heap</td></tr>
<tr><td>Typical tasks</td><td>sequences, buffers</td><td>hierarchies, networks, routes, priorities</td></tr>
</tbody>
</table>
<hr />

<h3>5.2. Trees: core terms</h3>
<p>A <strong>tree</strong> is a connected acyclic graph (or a rooted hierarchy). Terms:</p>
<ul>
<li><strong>root</strong>, <strong>leaf</strong>, <strong>parent / child / sibling</strong>;</li>
<li><strong>height / depth</strong>;</li>
<li><strong>binary tree</strong> — ≤ 2 children per node;</li>
<li><strong>BST</strong> — left &lt; node &lt; right (for the chosen order).</li>
</ul>
<pre><code class="language-java">class Node {
    int val;
    Node left, right;
    Node(int val) { this.val = val; }
}
</code></pre>
<hr />

<h3>5.3. Tree traversals</h3>
<table>
<thead><tr><th>Traversal</th><th>Order</th><th>Use</th></tr></thead>
<tbody>
<tr><td>Pre-order</td><td>node → left → right</td><td>copy / prefix expressions</td></tr>
<tr><td>In-order</td><td>left → node → right</td><td>sorted order in a BST</td></tr>
<tr><td>Post-order</td><td>left → right → node</td><td>deletion / subtree evaluation</td></tr>
<tr><td>Level-order (BFS)</td><td>by levels</td><td>shortest path by edge count</td></tr>
</tbody>
</table>
<pre><code class="language-java">void inorder(Node n) {
    if (n == null) return;
    inorder(n.left);
    System.out.println(n.val);
    inorder(n.right);
}
</code></pre>
<hr />

<h3>5.4. BST: search, insert, delete (idea)</h3>
<ul>
<li><strong>search / insert</strong> — descend left/right by comparison, average <code>O(h)</code>;</li>
<li>balanced: <code>h = O(log n)</code>; degenerate (list): <code>h = O(n)</code>;</li>
<li><strong>delete</strong> — leaf / one child / two children (replace with min of right or max of left).</li>
</ul>
<p>In Java: <code>TreeMap</code> / <code>TreeSet</code> (red-black) — <code>O(log n)</code> operations.</p>
<pre><code class="language-java">TreeMap&lt;String, Integer&gt; map = new TreeMap&lt;&gt;();
map.put("b", 2);
map.put("a", 1);
map.firstKey();
map.subMap("a", "c");
</code></pre>
<hr />

<h3>5.5. Heap — short overview</h3>
<p><strong>Binary heap</strong> — a complete binary tree, usually in an array:</p>
<ul>
<li>min-heap / max-heap;</li>
<li><code>peek</code> <code>O(1)</code>; <code>insert</code> / <code>extract</code> <code>O(log n)</code>;</li>
<li>Java: <code>PriorityQueue</code> (default min-heap).</li>
</ul>
<pre><code class="language-java">PriorityQueue&lt;Integer&gt; pq = new PriorityQueue&lt;&gt;();
pq.offer(5); pq.offer(1); pq.offer(3);
pq.poll(); // 1
</code></pre>
<p>A heap is not a BST: fast min/max, but not arbitrary key search in <code>O(log n)</code> like a balanced search tree.</p>
<hr />

<h3>5.6. Graphs: models and representations</h3>
<p>Graph <code>G = (V, E)</code>: directed/undirected, weighted/unweighted, may have cycles.</p>
<table>
<thead><tr><th>Representation</th><th>Memory</th><th>Edge u→v</th><th>Neighbors of v</th></tr></thead>
<tbody>
<tr><td>Adjacency matrix</td><td><code>O(V²)</code></td><td><code>O(1)</code></td><td><code>O(V)</code></td></tr>
<tr><td>Adjacency lists</td><td><code>O(V+E)</code></td><td><code>O(degree)</code></td><td><code>O(degree)</code></td></tr>
</tbody>
</table>
<pre><code class="language-java">Map&lt;Integer, List&lt;Integer&gt;&gt; g = new HashMap&lt;&gt;();
g.computeIfAbsent(1, k -&gt; new ArrayList&lt;&gt;()).add(2);
g.computeIfAbsent(2, k -&gt; new ArrayList&lt;&gt;()).add(1);
</code></pre>
<p>Sparse → lists; dense / need fast edge checks → matrix.</p>
<hr />

<h3>5.7. Graph traversal: BFS and DFS</h3>
<table>
<thead><tr><th></th><th>BFS</th><th>DFS</th></tr></thead>
<tbody>
<tr><td>Structure</td><td>queue</td><td>stack / recursion</td></tr>
<tr><td>Gives</td><td>shortest path by edge count</td><td>components, cycles, toposort (DAG)</td></tr>
<tr><td>Complexity</td><td><code>O(V+E)</code></td><td><code>O(V+E)</code></td></tr>
</tbody>
</table>
<pre><code class="language-java">void bfs(int start, Map&lt;Integer, List&lt;Integer&gt;&gt; g) {
    Queue&lt;Integer&gt; q = new ArrayDeque&lt;&gt;();
    Set&lt;Integer&gt; seen = new HashSet&lt;&gt;();
    q.offer(start); seen.add(start);
    while (!q.isEmpty()) {
        int v = q.poll();
        for (int u : g.getOrDefault(v, List.of())) {
            if (seen.add(u)) q.offer(u);
        }
    }
}
</code></pre>
<hr />

<h3>5.8. When to choose what</h3>
<table>
<thead><tr><th>Task</th><th>Structure / algorithm</th></tr></thead>
<tbody>
<tr><td>Hierarchy, key ranges, order</td><td><code>TreeMap</code> / BST</td></tr>
<tr><td>Fast exact lookup</td><td><code>HashMap</code> (next lesson deepens this)</td></tr>
<tr><td>Always the minimum priority</td><td><code>PriorityQueue</code></td></tr>
<tr><td>Networks, routes</td><td>graph + BFS/DFS / shortest paths</td></tr>
<tr><td>Shortest path, unit edge weights</td><td>BFS</td></tr>
<tr><td>Weighted shortest paths</td><td>Dijkstra / others (overview later)</td></tr>
</tbody>
</table>
<hr />

<h3>5.9. Advanced level: Middle/Senior</h3>
<p><strong>1. Tree balancing</strong> — without it a BST degrades to <code>O(n)</code>. AVL / Red-Black keep <code>O(log n)</code>. JDK <code>TreeMap</code> is red-black.</p>
<p><strong>2. Recursive DFS and StackOverflowError</strong> — deep graphs in Java: prefer iterative DFS with an explicit stack.</p>
<p><strong>3. Visited set is mandatory</strong> — graphs with cycles loop without <code>seen</code>/<code>color</code>.</p>
<p><strong>4. Matrix vs lists in practice</strong> — matrix is simple but <code>O(V²)</code> memory; lists are the sparse default.</p>
<p><strong>5. Heap in an array</strong></p>
<pre><code>parent(i) = (i - 1) / 2
left(i)   = 2*i + 1
right(i)  = 2*i + 2
</code></pre>
<p><strong>6. TreeMap vs HashMap</strong> — order + ranges vs average <code>O(1)</code> exact lookup.</p>
<p><strong>7. Topological sort (DAG)</strong> — DFS coloring / Kahn’s algorithm for dependencies and build systems.</p>
<hr />

<h3>5.10. Terms</h3>
<table>
<thead><tr><th>Term</th><th>Meaning</th></tr></thead>
<tbody>
<tr><td>BST</td><td>Search tree with key order</td></tr>
<tr><td>Heap</td><td>Priority tree, usually in an array</td></tr>
<tr><td>Adjacency list/matrix</td><td>Graph representations</td></tr>
<tr><td>BFS / DFS</td><td>Breadth / depth traversals</td></tr>
<tr><td>DAG</td><td>Directed acyclic graph</td></tr>
<tr><td>Balanced tree</td><td>Height-bounded tree (AVL, RB)</td></tr>
</tbody>
</table>
<hr />

<h3>5.11. Short summary</h3>
<ul>
<li>Non-linear structures model hierarchies and networks.</li>
<li>Trees: traversals, BST, balancing → <code>TreeMap</code>/<code>TreeSet</code>.</li>
<li>Heap → priorities, <code>PriorityQueue</code>.</li>
<li>Graphs: lists/matrix, BFS/DFS in <code>O(V+E)</code>.</li>
<li>Senior: RB trees, visited, recursion vs stack, TreeMap vs HashMap, heap layout, DAG/toposort.</li>
</ul>
      <div class="next-topic">
        <em>Next topic:</em> <strong>Hash-Based Structures</strong> — hash tables, collisions, <code>HashMap</code>/<code>HashSet</code>, and the <code>equals</code>/<code>hashCode</code> contract.
      </div>
  </div></div>
'''

AM_BODY = r'''
<body>
  <div class="topbar">
    <a class="logo" href="../../../index.html?lang=AM" aria-label="Գլխավոր էջ">
      <div class="icon">J</div>
      <div><div>Java Դաս</div><div style="font-size:13px;opacity:.9">Ուսուցողական կայք</div></div>
    </a>
    <div class="menu">
      <a class="menu-item active" href="../../../index.html?lang=AM">Դասեր և առաջադրանքներ</a>
      <a class="menu-item soon" href="#" title="Շուտով">Թեստեր</a>
    </div>
    <div class="lang-switcher">
      <button type="button" class="lang-button" data-lang="EN">EN</button>
      <button type="button" class="lang-button" data-lang="RU">RU</button>
      <button type="button" class="lang-button active" data-lang="AM">AM</button>
    </div>
  </div>
  <div class="page"><div class="lesson-card">
      <h1>Մոդուլ 2: Algorithms &amp; Data Structure</h1>
      <h2>Ոչ գծային տվյալների կառուցվածքներ<br><span style="font-size:20px; font-weight:400; color:var(--ink-soft);">Non-Linear Data Structures</span></h2>

<h3>5.1. Գծային vs ոչ գծային</h3>
<p><strong>Ոչ գծային կառուցվածքը</strong> տարրերը կապում է ոչ մեկ շղթայով՝ հանգույցը կարող է ունենալ մի քանի հարևան/երեխա։ Տիպիկ ընտանիքներ՝ <strong>ծառեր</strong> և <strong>գրաֆներ</strong>։ <strong>Heap</strong>-ը հաճախ դիտարկվում է առանձին։</p>
<table>
<thead><tr><th></th><th>Գծային</th><th>Ոչ գծային</th></tr></thead>
<tbody>
<tr><td>Կապեր</td><td>prev / next</td><td>parent/children, edges</td></tr>
<tr><td>Օրինակներ</td><td>array, list, stack, queue</td><td>tree, graph, heap</td></tr>
<tr><td>Խնդիրներ</td><td>հաջորդականություններ</td><td>հիերարխիաներ, ցանցեր, երթուղիներ</td></tr>
</tbody>
</table>
<hr />

<h3>5.2. Ծառեր՝ հիմնական հասկացություններ</h3>
<ul>
<li><strong>root</strong>, <strong>leaf</strong>, <strong>parent / child</strong>;</li>
<li><strong>height / depth</strong>;</li>
<li><strong>binary tree</strong> — ≤ 2 երեխա;</li>
<li><strong>BST</strong> — ձախ &lt; հանգույց &lt; աջ։</li>
</ul>
<pre><code class="language-java">class Node {
    int val;
    Node left, right;
    Node(int val) { this.val = val; }
}
</code></pre>
<hr />

<h3>5.3. Ծառի անցումներ</h3>
<table>
<thead><tr><th>Անցում</th><th>Կարգ</th><th>Ինչի համար</th></tr></thead>
<tbody>
<tr><td>Pre-order</td><td>հանգույց → ձախ → աջ</td><td>պատճենում / prefix</td></tr>
<tr><td>In-order</td><td>ձախ → հանգույց → աջ</td><td>BST-ում տեսակավորված կարգ</td></tr>
<tr><td>Post-order</td><td>ձախ → աջ → հանգույց</td><td>ջնջում / ենթածառեր</td></tr>
<tr><td>Level-order (BFS)</td><td>մակարդակներով</td><td>կարճագույն ուղի (եզրերի քանակով)</td></tr>
</tbody>
</table>
<pre><code class="language-java">void inorder(Node n) {
    if (n == null) return;
    inorder(n.left);
    System.out.println(n.val);
    inorder(n.right);
}
</code></pre>
<hr />

<h3>5.4. BST՝ որոնում, տեղադրում, ջնջում</h3>
<ul>
<li><strong>search / insert</strong> — միջինում <code>O(h)</code>;</li>
<li>հավասարակշռված՝ <code>h = O(log n)</code>; վատագույն՝ <code>O(n)</code>;</li>
<li>Java՝ <code>TreeMap</code> / <code>TreeSet</code> (red-black) — <code>O(log n)</code>։</li>
</ul>
<pre><code class="language-java">TreeMap&lt;String, Integer&gt; map = new TreeMap&lt;&gt;();
map.put("b", 2);
map.put("a", 1);
map.firstKey();
map.subMap("a", "c");
</code></pre>
<hr />

<h3>5.5. Heap — համառոտ</h3>
<ul>
<li>min-heap / max-heap;</li>
<li><code>peek</code> <code>O(1)</code>; <code>insert</code>/<code>extract</code> <code>O(log n)</code>;</li>
<li>Java՝ <code>PriorityQueue</code>։</li>
</ul>
<pre><code class="language-java">PriorityQueue&lt;Integer&gt; pq = new PriorityQueue&lt;&gt;();
pq.offer(5); pq.offer(1); pq.offer(3);
pq.poll(); // 1
</code></pre>
<hr />

<h3>5.6. Գրաֆներ՝ մոդելներ և ներկայացումներ</h3>
<table>
<thead><tr><th>Ներկայացում</th><th>Հիշողություն</th><th>Եզր u→v</th><th>Հարևաններ</th></tr></thead>
<tbody>
<tr><td>Մատրիցա</td><td><code>O(V²)</code></td><td><code>O(1)</code></td><td><code>O(V)</code></td></tr>
<tr><td>Ցուցակներ</td><td><code>O(V+E)</code></td><td><code>O(degree)</code></td><td><code>O(degree)</code></td></tr>
</tbody>
</table>
<pre><code class="language-java">Map&lt;Integer, List&lt;Integer&gt;&gt; g = new HashMap&lt;&gt;();
g.computeIfAbsent(1, k -&gt; new ArrayList&lt;&gt;()).add(2);
g.computeIfAbsent(2, k -&gt; new ArrayList&lt;&gt;()).add(1);
</code></pre>
<hr />

<h3>5.7. Գրաֆի անցումներ՝ BFS և DFS</h3>
<table>
<thead><tr><th></th><th>BFS</th><th>DFS</th></tr></thead>
<tbody>
<tr><td>Կառուցվածք</td><td>հերթ</td><td>ստեկ / ռեկուրսիա</td></tr>
<tr><td>Ինչ է տալիս</td><td>կարճագույն ուղի (միավոր քաշ)</td><td>կոմպոնենտներ, ցիկլեր, toposort</td></tr>
<tr><td>Բարդություն</td><td><code>O(V+E)</code></td><td><code>O(V+E)</code></td></tr>
</tbody>
</table>
<pre><code class="language-java">void bfs(int start, Map&lt;Integer, List&lt;Integer&gt;&gt; g) {
    Queue&lt;Integer&gt; q = new ArrayDeque&lt;&gt;();
    Set&lt;Integer&gt; seen = new HashSet&lt;&gt;();
    q.offer(start); seen.add(start);
    while (!q.isEmpty()) {
        int v = q.poll();
        for (int u : g.getOrDefault(v, List.of())) {
            if (seen.add(u)) q.offer(u);
        }
    }
}
</code></pre>
<hr />

<h3>5.8. Երբ ինչ ընտրել</h3>
<table>
<thead><tr><th>Խնդիր</th><th>Կառուցվածք / ալգորիթմ</th></tr></thead>
<tbody>
<tr><td>Հիերարխիա, միջակայքեր, կարգ</td><td><code>TreeMap</code> / BST</td></tr>
<tr><td>Արագ exact lookup</td><td><code>HashMap</code></td></tr>
<tr><td>Միշտ նվազագույն առաջնահերթություն</td><td><code>PriorityQueue</code></td></tr>
<tr><td>Ցանցեր, երթուղիներ</td><td>գրաֆ + BFS/DFS</td></tr>
<tr><td>Կարճագույն ուղի, քաշ 1</td><td>BFS</td></tr>
</tbody>
</table>
<hr />

<h3>5.9. Խորացված մակարդակ՝ Middle/Senior</h3>
<p><strong>1. Հավասարակշռում</strong> — առանց դրա BST-ը դեգրադացվում է մինչև <code>O(n)</code>։ JDK <code>TreeMap</code> —— red-black։</p>
<p><strong>2. Ռեկուրսիվ DFS և StackOverflowError</strong> — խոր գրաֆների համար իտերատիվ DFS։</p>
<p><strong>3. Visited set պարտադիր է</strong> — ցիկլերով գրաֆում առանց <code>seen</code>-ի կխրվի։</p>
<p><strong>4. Մատրիցա vs ցուցակներ</strong> — sparse-ի համար ցուցակներ։</p>
<p><strong>5. Heap զանգվածում</strong></p>
<pre><code>parent(i) = (i - 1) / 2
left(i)   = 2*i + 1
right(i)  = 2*i + 2
</code></pre>
<p><strong>6. TreeMap vs HashMap</strong> — կարգ + միջակայքեր vs միջին <code>O(1)</code>։</p>
<p><strong>7. Տոպոլոգիական տեսակավորում (DAG)</strong> — կախվածությունների համար։</p>
<hr />

<h3>5.10. Տերմիններ</h3>
<table>
<thead><tr><th>Տերմին</th><th>Իմաստը</th></tr></thead>
<tbody>
<tr><td>BST</td><td>Որոնման ծառ բանալիների կարգով</td></tr>
<tr><td>Heap</td><td>Առաջնահերթությունների ծառ</td></tr>
<tr><td>Adjacency list/matrix</td><td>Գրաֆի ներկայացումներ</td></tr>
<tr><td>BFS / DFS</td><td>Լայնությամբ / խորությամբ անցում</td></tr>
<tr><td>DAG</td><td>Ուղղորդված անցիկլիկ գրաֆ</td></tr>
<tr><td>Balanced tree</td><td>Սահմանափակ բարձրությամբ ծառ</td></tr>
</tbody>
</table>
<hr />

<h3>5.11. Կարճ ամփոփում</h3>
<ul>
<li>Ոչ գծային կառուցվածքները մոդելավորում են հիերարխիաներ և ցանցեր։</li>
<li>Ծառեր՝ անցումներ, BST, հավասարակշռում → <code>TreeMap</code>։</li>
<li>Heap → առաջնահերթություններ, <code>PriorityQueue</code>։</li>
<li>Գրաֆներ՝ ցուցակներ/մատրիցա, BFS/DFS՝ <code>O(V+E)</code>։</li>
<li>Senior՝ RB ծառեր, visited, ռեկուրսիա vs ստեկ, TreeMap vs HashMap, DAG/toposort։</li>
</ul>
      <div class="next-topic">
        <em>Հաջորդ թեմա՝</em> <strong>Hash-Based Structures</strong> — հեշ-աղյուսակներ, բախումներ, <code>HashMap</code>/<code>HashSet</code> և <code>equals</code>/<code>hashCode</code> պայմանագիրը։
      </div>
  </div></div>
'''


def write_lang(lang, body, html_lang, name):
    html = head.replace('lang="ru"', f'lang="{html_lang}"', 1) + "\n" + body + "\n" + script
    out = BASE / lang / name
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print("Wrote", lang, name)


write_lang("EN", EN_BODY, "en", "05_non_linear_data_structures_EN.html")
write_lang("AM", AM_BODY, "hy", "05_non_linear_data_structures_AM.html")

ru_path = BASE / "RU" / "05_non_linear_data_structures.html"
ru = ru_path.read_text(encoding="utf-8")
ru = ru.replace("        if (targetLang !== 'RU') return;\n        ", "        ")
ru = ru.replace('data-lang="EN" title="Скоро"', 'data-lang="EN"')
ru = ru.replace('data-lang="AM" title="Скоро"', 'data-lang="AM"')
ru_path.write_text(ru, encoding="utf-8")
print("Updated RU switcher")
