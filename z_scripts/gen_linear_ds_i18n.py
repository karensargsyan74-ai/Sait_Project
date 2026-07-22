# -*- coding: utf-8 -*-
"""Generate EN/AM for Linear Data Structures lesson."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "lessons" / "002 Algorithms & Data Structure"
RU = (BASE / "RU" / "04_linear_data_structures.html").read_text(encoding="utf-8")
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
      <h2>Linear Data Structures<br><span style="font-size:20px; font-weight:400; color:var(--ink-soft);">Линейные структуры данных</span></h2>

<h3>4.1. What linear structures are</h3>
<p>A <strong>linear data structure</strong> stores elements in a sequence: each element (except the ends) has a previous and a next. Order comes from arrangement, not hierarchy.</p>
<p>Main kinds:</p>
<ul>
<li><strong>array</strong> — fixed / contiguous block;</li>
<li><strong>dynamic array / list</strong> (<code>ArrayList</code>) — growable array;</li>
<li><strong>linked list</strong> (<code>LinkedList</code>) — nodes with references;</li>
<li><strong>stack</strong> (LIFO), <strong>queue</strong> (FIFO), <strong>deque</strong> (double-ended queue).</li>
</ul>
<p>Choosing a structure = choosing an operations contract: where <code>O(1)</code>, where <code>O(n)</code>, how much memory, whether middle inserts matter.</p>
<hr />

<h3>4.2. Array</h3>
<p>Same-type elements sit contiguously in memory. Index access is <code>O(1)</code>.</p>
<pre><code class="language-java">int[] a = new int[5];
a[0] = 10;
int x = a[0];          // O(1)
int n = a.length;      // field, not a method
</code></pre>
<table>
<thead><tr><th>Operation</th><th>Complexity</th><th>Note</th></tr></thead>
<tbody>
<tr><td>get / set by index</td><td><code>O(1)</code></td><td>memory offset</td></tr>
<tr><td>search by value</td><td><code>O(n)</code></td><td>without an extra index</td></tr>
<tr><td>insert / delete in the middle</td><td><code>O(n)</code></td><td>shift elements</td></tr>
<tr><td>append (space available)</td><td><code>O(1)</code></td><td>if capacity allows</td></tr>
</tbody>
</table>
<p><strong>Pros:</strong> cache-friendly, compact, predictable access.<br>
<strong>Cons:</strong> fixed size for a raw array; middle inserts are expensive.</p>
<hr />

<h3>4.3. Dynamic array — <code>ArrayList</code></h3>
<p>Internally: a plain array + <code>size</code>. On overflow a larger array is allocated (often ×1.5 in the JDK) and elements are copied — amortized <code>O(1)</code> for append.</p>
<pre><code class="language-java">List&lt;String&gt; list = new ArrayList&lt;&gt;();
list.add("A");                 // amortized O(1)
list.add(0, "Z");              // O(n) — shift
list.get(0);                   // O(1)
list.remove(list.size() - 1);  // O(1) from the end
list.remove(0);                // O(n)
</code></pre>
<ul>
<li><code>get/set</code> — <code>O(1)</code>;</li>
<li>append — amortized <code>O(1)</code>;</li>
<li>middle <code>add/remove</code> — <code>O(n)</code>;</li>
<li><code>contains</code> / <code>indexOf</code> — <code>O(n)</code>.</li>
</ul>
<p><strong>Rule of thumb:</strong> lots of random access and growth at the end → <code>ArrayList</code>. Frequent inserts at the head/middle → consider a linked list or another structure (often <code>ArrayList</code> still wins due to cache).</p>
<hr />

<h3>4.4. Linked list — <code>LinkedList</code></h3>
<p>A node stores a value and links. In Java, <code>LinkedList</code> is a <strong>doubly linked</strong> list.</p>
<pre><code class="language-java">LinkedList&lt;Integer&gt; ll = new LinkedList&lt;&gt;();
ll.addFirst(1);   // O(1)
ll.addLast(2);    // O(1)
ll.removeFirst(); // O(1)
int v = ll.get(5); // O(n) — must walk to the node
</code></pre>
<table>
<thead><tr><th>Operation</th><th>LinkedList</th><th>ArrayList</th></tr></thead>
<tbody>
<tr><td>access by index</td><td><code>O(n)</code></td><td><code>O(1)</code></td></tr>
<tr><td>insert at front</td><td><code>O(1)</code></td><td><code>O(n)</code></td></tr>
<tr><td>insert at end</td><td><code>O(1)</code></td><td>amort. <code>O(1)</code></td></tr>
<tr><td>middle insert if node/iterator known</td><td><code>O(1)</code></td><td><code>O(n)</code></td></tr>
<tr><td>memory per element</td><td>higher</td><td>lower</td></tr>
</tbody>
</table>
<p><strong>Trap:</strong> <code>list.add(i, x)</code> on <code>LinkedList</code> is still <code>O(n)</code> because you must first find the i-th node. The win appears when the node is already known (iterator).</p>
<hr />

<h3>4.5. Stack — LIFO</h3>
<p><strong>Last In, First Out.</strong> Operations: <code>push</code>, <code>pop</code>, <code>peek</code>.</p>
<pre><code class="language-java">Deque&lt;Integer&gt; stack = new ArrayDeque&lt;&gt;();
stack.push(10);
stack.push(20);
int top = stack.pop(); // 20
</code></pre>
<p>Uses: undo, bracket matching / parsing, DFS, expression evaluation, the runtime call stack.</p>
<p>In modern Java prefer <code>ArrayDeque</code> as a stack, not the legacy <code>Stack</code> class (synchronized, extends <code>Vector</code>).</p>
<hr />

<h3>4.6. Queue — FIFO</h3>
<p><strong>First In, First Out.</strong> Operations: <code>offer/add</code>, <code>poll/remove</code>, <code>peek</code>.</p>
<pre><code class="language-java">Queue&lt;String&gt; q = new ArrayDeque&lt;&gt;();
q.offer("A");
q.offer("B");
String first = q.poll(); // "A"
</code></pre>
<p>Uses: BFS, task/message queues, stream buffering, simple scheduling models.</p>
<p>Prefer <code>offer</code>/<code>poll</code> over <code>add</code>/<code>remove</code> for capacity-limited queues: they return <code>false</code>/<code>null</code> instead of throwing.</p>
<hr />

<h3>4.7. Deque — double-ended queue</h3>
<p><code>Deque</code> allows insert/remove at both ends in <code>O(1)</code> (with <code>ArrayDeque</code> / a doubly linked list).</p>
<pre><code class="language-java">Deque&lt;Integer&gt; d = new ArrayDeque&lt;&gt;();
d.addFirst(1);
d.addLast(2);
d.removeFirst();
d.removeLast();
</code></pre>
<p>In practice <code>ArrayDeque</code> is the default for both stack and queue: no extra synchronization, ring-buffer array.</p>
<hr />

<h3>4.8. Choice cheat sheet</h3>
<table>
<thead><tr><th>Need</th><th>Structure</th><th>Java</th></tr></thead>
<tbody>
<tr><td>Fast index access</td><td>dynamic array</td><td><code>ArrayList</code></td></tr>
<tr><td>Frequent add/remove at ends</td><td>deque / linked list</td><td><code>ArrayDeque</code>, rarely <code>LinkedList</code></td></tr>
<tr><td>LIFO</td><td>stack</td><td><code>ArrayDeque</code></td></tr>
<tr><td>FIFO</td><td>queue</td><td><code>ArrayDeque</code></td></tr>
<tr><td>Fixed size, primitives</td><td>array</td><td><code>int[]</code> etc.</td></tr>
<tr><td>Priority queue</td><td>not a “pure” linear structure</td><td><code>PriorityQueue</code> (heap)</td></tr>
</tbody>
</table>
<hr />

<h3>4.9. Advanced level: for Middle/Senior developers</h3>
<p><strong>1. ArrayList growth amortization</strong></p>
<p>A single <code>add</code> may be <code>O(n)</code> (copy), but a series of n appends is <code>O(n)</code> total → amortized <code>O(1)</code>. Explain geometric growth and why the 1.5/2 factor matters.</p>
<p><strong>2. Why LinkedList often loses to ArrayList</strong></p>
<p>Theory: middle inserts are “cheaper”. Practice: poor cache locality, many node allocations, expensive <code>get(i)</code>. For most business cases <code>ArrayList</code> is faster.</p>
<p><strong>3. Fail-fast iterators</strong></p>
<pre><code class="language-java">for (String s : list) {
    list.remove(s); // ConcurrentModificationException (often)
}
</code></pre>
<p>JDK collection iterators are usually fail-fast. Remove via <code>Iterator.remove()</code> or <code>removeIf</code>.</p>
<p><strong>4. <code>ArrayDeque</code> vs <code>LinkedList</code> as Queue</strong></p>
<p><code>ArrayDeque</code>: ring buffer, fewer objects, better cache. For queue/stack — almost always <code>ArrayDeque</code>.</p>
<p><strong>5. Paper complexity vs constants</strong></p>
<p><code>O(1)</code> on a list still has pointer/allocation constants; an <code>O(n)</code> array shift on small n can be faster due to SIMD/cache. Profile — do not pick only by Big O.</p>
<p><strong>6. Interface contracts</strong></p>
<ul>
<li><code>List</code> — indexed access, order, duplicates;</li>
<li><code>Queue</code>/<code>Deque</code> — end discipline, not random indexing;</li>
<li>do not use <code>Stack</code> in new code; avoid <code>Vector</code> without a reason (legacy sync).</li>
</ul>
<p><strong>7. Memory and GC</strong></p>
<p>A linked list keeps many small objects → GC pressure. Array/<code>ArrayList</code> is denser — often more important than “pretty” insert theory on hot paths.</p>
<hr />

<h3>4.10. Key terms</h3>
<table>
<thead><tr><th>Term</th><th>Meaning</th></tr></thead>
<tbody>
<tr><td>Contiguous</td><td>Elements adjacent in memory (array)</td></tr>
<tr><td>Amortized O(1)</td><td>Average cost over a series of operations</td></tr>
<tr><td>LIFO / FIFO</td><td>Stack / queue disciplines</td></tr>
<tr><td>Node</td><td>Linked-list node with references</td></tr>
<tr><td>Deque</td><td>Double-ended queue</td></tr>
<tr><td>Fail-fast</td><td>Iterator fails on concurrent structural modification</td></tr>
</tbody>
</table>
<hr />

<h3>4.11. Short summary</h3>
<ul>
<li>Linear structures = a sequence of elements.</li>
<li>Array / <code>ArrayList</code> — fast index, expensive middle.</li>
<li><code>LinkedList</code> — cheap ends when the node is known, expensive index.</li>
<li>Stack = LIFO, queue = FIFO; in Java use <code>ArrayDeque</code>.</li>
<li>Structure choice = operations contract + memory + cache, not Big O alone.</li>
<li>Senior: amortization, fail-fast, why ArrayList often beats LinkedList, legacy <code>Stack</code>/<code>Vector</code>.</li>
</ul>
      <div class="next-topic">
        <em>Next topic:</em> <strong>Non-Linear Data Structures</strong> — trees, graphs, and structures where links are no longer “in one line”.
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
      <h2>Գծային տվյալների կառուցվածքներ<br><span style="font-size:20px; font-weight:400; color:var(--ink-soft);">Linear Data Structures</span></h2>

<h3>4.1. Ի՞նչ են գծային կառուցվածքները</h3>
<p><strong>Գծային տվյալների կառուցվածքը</strong> տարրերը պահում է հաջորդականությամբ՝ յուրաքանչյուրն ունի նախորդ և հաջորդ (բացի ծայրերից)։ Կարգը գալիս է դասավորությունից, ոչ հիերարխիայից։</p>
<ul>
<li><strong>զանգված</strong> — ֆիքսված / contiguous բլոկ;</li>
<li><strong>դինամիկ զանգված</strong> (<code>ArrayList</code>);</li>
<li><strong>կապակցված ցուցակ</strong> (<code>LinkedList</code>);</li>
<li><strong>ստեկ</strong> (LIFO), <strong>հերթ</strong> (FIFO), <strong>դեկ</strong>։</li>
</ul>
<p>Կառուցվածքի ընտրությունը = գործողությունների պայմանագիր՝ որտեղ <code>O(1)</code>, որտեղ <code>O(n)</code>, որքան հիշողություն։</p>
<hr />

<h3>4.2. Զանգված (Array)</h3>
<pre><code class="language-java">int[] a = new int[5];
a[0] = 10;
int x = a[0];          // O(1)
int n = a.length;
</code></pre>
<table>
<thead><tr><th>Գործողություն</th><th>Բարդություն</th><th>Նշում</th></tr></thead>
<tbody>
<tr><td>get / set ինդեքսով</td><td><code>O(1)</code></td><td>հիշողության offset</td></tr>
<tr><td>որոնում արժեքով</td><td><code>O(n)</code></td><td>առանց լրացուցիչ ինդեքսի</td></tr>
<tr><td>տեղադրում / ջնջում մեջտեղում</td><td><code>O(n)</code></td><td>տարրերի տեղափոխում</td></tr>
<tr><td>ավելացում վերջում (տեղ կա)</td><td><code>O(1)</code></td><td>եթե capacity-ն թույլ է տալիս</td></tr>
</tbody>
</table>
<p><strong>Պլյուսներ՝</strong> cache-բարեկամ, կոմպակտ։ <strong>Մինուսներ՝</strong> ֆիքսված չափ «հում» զանգվածի համար։</p>
<hr />

<h3>4.3. Դինամիկ զանգված — <code>ArrayList</code></h3>
<pre><code class="language-java">List&lt;String&gt; list = new ArrayList&lt;&gt;();
list.add("A");                 // amortized O(1)
list.add(0, "Z");              // O(n)
list.get(0);                   // O(1)
list.remove(list.size() - 1);  // O(1)
list.remove(0);                // O(n)
</code></pre>
<ul>
<li><code>get/set</code> — <code>O(1)</code>;</li>
<li>վերջում <code>add</code> — amortized <code>O(1)</code>;</li>
<li>մեջտեղում — <code>O(n)</code>;</li>
<li><code>contains</code> / <code>indexOf</code> — <code>O(n)</code>։</li>
</ul>
<p><strong>Կանոն՝</strong> շատ պատահական մուտք և աճ վերջում → <code>ArrayList</code>։ Հաճախակի տեղադրում սկզբում/մեջտեղում → երբեմն linked list, բայց հաճախ <code>ArrayList</code>-ը դարձյալ ավելի արագ է։</p>
<hr />

<h3>4.4. Կապակցված ցուցակ — <code>LinkedList</code></h3>
<p>Java-ում <code>LinkedList</code>-ը <strong>երկկապ</strong> ցուցակ է։</p>
<pre><code class="language-java">LinkedList&lt;Integer&gt; ll = new LinkedList&lt;&gt;();
ll.addFirst(1);   // O(1)
ll.addLast(2);    // O(1)
ll.removeFirst(); // O(1)
int v = ll.get(5); // O(n)
</code></pre>
<table>
<thead><tr><th>Գործողություն</th><th>LinkedList</th><th>ArrayList</th></tr></thead>
<tbody>
<tr><td>մուտք ինդեքսով</td><td><code>O(n)</code></td><td><code>O(1)</code></td></tr>
<tr><td>տեղադրում սկզբում</td><td><code>O(1)</code></td><td><code>O(n)</code></td></tr>
<tr><td>տեղադրում վերջում</td><td><code>O(1)</code></td><td>amort. <code>O(1)</code></td></tr>
<tr><td>մեջտեղում, եթե հանգույցը հայտնի է</td><td><code>O(1)</code></td><td><code>O(n)</code></td></tr>
</tbody>
</table>
<p><strong>Թակարդ՝</strong> <code>list.add(i, x)</code>-ը LinkedList-ում էլ <code>O(n)</code> է, որովհետև նախ պետք է գտնել i-րդ հանգույցը։</p>
<hr />

<h3>4.5. Ստեկ (Stack) — LIFO</h3>
<pre><code class="language-java">Deque&lt;Integer&gt; stack = new ArrayDeque&lt;&gt;();
stack.push(10);
stack.push(20);
int top = stack.pop(); // 20
</code></pre>
<p>Կիրառություն՝ undo, փակագծերի ստուգում, DFS, արտահայտությունների հաշվարկ, call stack։ Ժամանակակից Java-ում նախընտրեք <code>ArrayDeque</code>, ոչ թե հնացած <code>Stack</code>։</p>
<hr />

<h3>4.6. Հերթ (Queue) — FIFO</h3>
<pre><code class="language-java">Queue&lt;String&gt; q = new ArrayDeque&lt;&gt;();
q.offer("A");
q.offer("B");
String first = q.poll(); // "A"
</code></pre>
<p>Կիրառություն՝ BFS, առաջադրանքների հերթեր, բուֆերացում։ Նախընտրեք <code>offer</code>/<code>poll</code>՝ <code>add</code>/<code>remove</code>-ի փոխարեն։</p>
<hr />

<h3>4.7. Դեկ (Deque)</h3>
<pre><code class="language-java">Deque&lt;Integer&gt; d = new ArrayDeque&lt;&gt;();
d.addFirst(1);
d.addLast(2);
d.removeFirst();
d.removeLast();
</code></pre>
<p>Գործնականում <code>ArrayDeque</code>-ը ունիվերսալ է և ստեկի, և հերթի համար։</p>
<hr />

<h3>4.8. Ընտրության աղյուսակ</h3>
<table>
<thead><tr><th>Պետք է</th><th>Կառուցվածք</th><th>Java</th></tr></thead>
<tbody>
<tr><td>Արագ մուտք ինդեքսով</td><td>դինամիկ զանգված</td><td><code>ArrayList</code></td></tr>
<tr><td>Հաճախակի add/remove ծայրերում</td><td>դեկ</td><td><code>ArrayDeque</code></td></tr>
<tr><td>LIFO</td><td>ստեկ</td><td><code>ArrayDeque</code></td></tr>
<tr><td>FIFO</td><td>հերթ</td><td><code>ArrayDeque</code></td></tr>
<tr><td>Ֆիքսված չափ, պրիմիտիվներ</td><td>զանգված</td><td><code>int[]</code></td></tr>
<tr><td>Առաջնահերթության հերթ</td><td>ոչ «մաքուր» գծային</td><td><code>PriorityQueue</code></td></tr>
</tbody>
</table>
<hr />

<h3>4.9. Խորացված մակարդակ՝ Middle/Senior</h3>
<p><strong>1. ArrayList-ի աճի ամորտիզացիա</strong> — առանձին <code>add</code>-ը երբեմն <code>O(n)</code> է, բայց n ավելացումների շարքը՝ <code>O(n)</code> ընդհանուր → amortized <code>O(1)</code>։</p>
<p><strong>2. Ինչու LinkedList-ը հաճախ պարտվում է ArrayList-ին</strong> — վատ cache locality, շատ ալոկացիաներ, թանկ <code>get(i)</code>։</p>
<p><strong>3. Fail-fast իտերատորներ</strong></p>
<pre><code class="language-java">for (String s : list) {
    list.remove(s); // ConcurrentModificationException
}
</code></pre>
<p><strong>4. <code>ArrayDeque</code> vs <code>LinkedList</code> որպես Queue</strong> — հերթ/ստեկի համար գրեթե միշտ <code>ArrayDeque</code>։</p>
<p><strong>5. Big O vs հաստատուններ</strong> — փոքր n-ի վրա զանգվածի տեղափոխումը կարող է ավելի արագ լինել։ Պրոֆիլավորեք։</p>
<p><strong>6. Ինտերֆեյսների պայմանագրեր</strong> — <code>List</code>, <code>Queue</code>/<code>Deque</code>; նոր կոդում մի օգտագործեք <code>Stack</code>։</p>
<p><strong>7. Հիշողություն և GC</strong> — linked list-ը շատ փոքր օբյեկտներ է պահում → GC ճնշում։</p>
<hr />

<h3>4.10. Հիմնական տերմիններ</h3>
<table>
<thead><tr><th>Տերմին</th><th>Իմաստը</th></tr></thead>
<tbody>
<tr><td>Contiguous</td><td>Տարրերը հիշողության մեջ իրար կողքի</td></tr>
<tr><td>Amortized O(1)</td><td>Միջին արժեք գործողությունների շարքի վրա</td></tr>
<tr><td>LIFO / FIFO</td><td>Ստեկ / հերթ</td></tr>
<tr><td>Node</td><td>Կապակցված ցուցակի հանգույց</td></tr>
<tr><td>Deque</td><td>Երկկողմանի հերթ</td></tr>
<tr><td>Fail-fast</td><td>Իտերատորը ընկնում է կառուցվածքային փոփոխության ժամանակ</td></tr>
</tbody>
</table>
<hr />

<h3>4.11. Կարճ ամփոփում</h3>
<ul>
<li>Գծային կառուցվածքներ = տարրերի հաջորդականություն։</li>
<li>Զանգված / <code>ArrayList</code> — արագ ինդեքս, թանկ մեջտեղ։</li>
<li><code>LinkedList</code> — էժան ծայրեր հայտնի հանգույցով, թանկ ինդեքս։</li>
<li>Ստեկ = LIFO, հերթ = FIFO; Java-ում՝ <code>ArrayDeque</code>։</li>
<li>Ընտրությունը = պայմանագիր + հիշողություն + cache, ոչ միայն Big O։</li>
<li>Senior՝ ամորտիզացիա, fail-fast, ինչու ArrayList-ը հաճախ ավելի արագ է։</li>
</ul>
      <div class="next-topic">
        <em>Հաջորդ թեմա՝</em> <strong>Non-Linear Data Structures</strong> — ծառեր, գրաֆներ և կառուցվածքներ, որտեղ կապերն այլևս «մեկ գծով» չեն։
      </div>
  </div></div>
'''


def write_lang(lang, body, html_lang, name):
    html = head.replace('lang="ru"', f'lang="{html_lang}"', 1) + "\n" + body + "\n" + script
    out = BASE / lang / name
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print("Wrote", lang, name)


write_lang("EN", EN_BODY, "en", "04_linear_data_structures_EN.html")
write_lang("AM", AM_BODY, "hy", "04_linear_data_structures_AM.html")

ru_path = BASE / "RU" / "04_linear_data_structures.html"
ru = ru_path.read_text(encoding="utf-8")
ru = ru.replace("        if (targetLang !== 'RU') return;\n        ", "        ")
ru = ru.replace('data-lang="EN" title="Скоро"', 'data-lang="EN"')
ru = ru.replace('data-lang="AM" title="Скоро"', 'data-lang="AM"')
ru_path.write_text(ru, encoding="utf-8")
print("Updated RU switcher")
