# -*- coding: utf-8 -*-
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RU = ROOT / "Tasks" / "002 Algorithms & Data Structure" / "RU" / "02_searching_algorithms_tasks.html"
ru = RU.read_text(encoding="utf-8")
head = ru[: ru.index("</head>") + len("</head>")]
script = ru[ru.index("  <script>") :]

TOP = {
    "EN": """  <div class="topbar">
    <a class="logo" href="../../../index.html?lang=EN" aria-label="Open home page">
      <div class="icon">J</div>
      <div>
        <div>Java Lessons</div>
        <div style="font-size:13px;opacity:.9">Learning site</div>
      </div>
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
  </div>""",
    "AM": """  <div class="topbar">
    <a class="logo" href="../../../index.html?lang=AM" aria-label="Գլխավոր էջ">
      <div class="icon">J</div>
      <div>
        <div>Java Դաս</div>
        <div style="font-size:13px;opacity:.9">Ուսուցողական կայք</div>
      </div>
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
  </div>""",
}


def write(lang: str, html_lang: str, title: str, body: str, out_name: str) -> None:
    h = head.replace('lang="ru"', f'lang="{html_lang}"', 1)
    h = h.replace("Задания — Алгоритмы поиска", title)
    html = (
        h
        + "\n<body>\n"
        + TOP[lang]
        + '\n\n  <div class="page">\n    <div class="lesson-card">\n'
        + body.rstrip()
        + "\n    </div>\n  </div>\n\n"
        + script
    )
    out = ROOT / "Tasks" / "002 Algorithms & Data Structure" / lang / out_name
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print(f"{lang}: {out.name} chars={len(html)} tasks={html.count('class=\"task ')}")


EN_BODY = r"""
      <h1>Module 2: Algorithms &amp; Data Structure (tasks)</h1>
      <h2>Searching Algorithms<br><span style="font-size:20px;font-weight:400;color:var(--ink-soft);">Алгоритмы поиска</span></h2>

      <h3>Questions</h3>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Question 1</div>
            <p class="task-text">How do linear search and binary search differ in principle? State:</p>
            <ul>
              <li>the requirement on the data;</li>
              <li>typical complexity;</li>
              <li>when linear search is still appropriate.</li>
            </ul>
          </div>
          <span class="task-badge badge-theory">Question</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans1">Show answer</button>
        <div id="ans1" class="answer" role="region" aria-label="Answer to question 1">
          <strong>Answer:</strong>
          <ul>
            <li><strong>Data:</strong> linear works on any array; binary needs a <em>sorted</em> array (in the chosen order).</li>
            <li><strong>Complexity:</strong> linear <code>O(n)</code>; binary <code>O(log n)</code>.</li>
            <li><strong>Linear is fine:</strong> small array, unsorted data where sorting is expensive, or you need the “first from the start” without preparing an order.</li>
          </ul>
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Question 2</div>
            <p class="task-text">What happens if you run binary search on an <strong>unsorted</strong> array? Why is that a dangerous bug?</p>
          </div>
          <span class="task-badge badge-theory">Question</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans2">Show answer</button>
        <div id="ans2" class="answer" role="region" aria-label="Answer to question 2">
          <strong>Answer:</strong> The result is <strong>unpredictable</strong>: the algorithm may return “not found” even though the element exists, or return a wrong index. The compiler and runtime usually do <em>not</em> check sortedness — it is a logic bug, not an exception. So the “array is sorted” contract is the caller’s responsibility.
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Question 3</div>
            <p class="task-text">How does <code>Arrays.binarySearch</code> in Java behave if the element is <strong>not found</strong>? What does a negative result mean, and how do you get the insertion point from it?</p>
          </div>
          <span class="task-badge badge-theory">Question</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans3">Show answer</button>
        <div id="ans3" class="answer" role="region" aria-label="Answer to question 3">
          <strong>Answer:</strong> If found — the index (≥ 0) is returned. If not — a negative number of the form <code>-(insertionPoint) - 1</code>.
          <p style="margin-top:10px;">Insertion point: <code>int ip = -(result) - 1;</code> (or <code>~result</code>). That is the index where you should insert the key to keep the order.</p>
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Question 4</div>
            <p class="task-text">Explain the difference between <strong>lower bound</strong> and <strong>upper bound</strong> for a value <code>x</code> in a sorted array. Why do you need them if ordinary binary search already exists?</p>
          </div>
          <span class="task-badge badge-theory">Question</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans4">Show answer</button>
        <div id="ans4" class="answer" role="region" aria-label="Answer to question 4">
          <strong>Answer:</strong>
          <ul>
            <li><strong>Lower bound</strong> — index of the first element ≥ <code>x</code> (start of a block of equal <code>x</code> values, if any).</li>
            <li><strong>Upper bound</strong> — index of the first element &gt; <code>x</code> (end of that block).</li>
          </ul>
          <p style="margin-top:10px;">Ordinary binary search with duplicates may return <em>any</em> index of <code>x</code>. Lower/upper are needed for first/last occurrence, counting, and order-preserving insertion.</p>
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Question 5</div>
            <p class="task-text">Why do people often write <code>mid = left + (right - left) / 2</code> instead of <code>(left + right) / 2</code> in binary search? What does this relate to on large arrays?</p>
          </div>
          <span class="task-badge badge-theory">Question</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans5">Show answer</button>
        <div id="ans5" class="answer" role="region" aria-label="Answer to question 5">
          <strong>Answer:</strong> For very large indexes, <code>left + right</code> may overflow <code>int</code> (beyond <code>Integer.MAX_VALUE</code>) and produce a wrong/negative <code>mid</code>. The formula <code>left + (right - left) / 2</code> avoids that overflow. In Java, ordinary array length is still limited by <code>int</code>, but the habit matters for long indexes / other languages.
        </div>
      </div>

      <h3>Practice — write the code</h3>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Task 1</div>
            <p class="task-text">Write <code>int linearSearch(int[] a, int x)</code>: return the index of the first occurrence of <code>x</code>, or <code>-1</code> if missing.</p>
            <p class="task-text">Test on <code>{4, 2, 9, 2, 7}</code>, search for <code>2</code> and <code>5</code>.</p>
          </div>
          <span class="task-badge badge-practice">Practice</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans6">Show answer</button>
        <div id="ans6" class="answer" role="region" aria-label="Answer to task 1">
          <strong>Sample solution:</strong>
<pre><code class="language-java">static int linearSearch(int[] a, int x) {
    for (int i = 0; i &lt; a.length; i++) {
        if (a[i] == x) return i;
    }
    return -1;
}
// linearSearch({4,2,9,2,7}, 2) → 1
// linearSearch({4,2,9,2,7}, 5) → -1</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Task 2</div>
            <p class="task-text">Write an <strong>iterative</strong> binary search <code>int binarySearch(int[] a, int x)</code> for an ascending sorted array. Return any index of <code>x</code>, or <code>-1</code>.</p>
            <p class="task-text">Array: <code>{1, 3, 5, 7, 9, 11}</code>.</p>
          </div>
          <span class="task-badge badge-practice">Practice</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans7">Show answer</button>
        <div id="ans7" class="answer" role="region" aria-label="Answer to task 2">
          <strong>Sample solution:</strong>
<pre><code class="language-java">static int binarySearch(int[] a, int x) {
    int left = 0, right = a.length - 1;
    while (left &lt;= right) {
        int mid = left + (right - left) / 2;
        if (a[mid] == x) return mid;
        if (a[mid] &lt; x) left = mid + 1;
        else right = mid - 1;
    }
    return -1;
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Task 3</div>
            <p class="task-text">Implement <code>int lowerBound(int[] a, int x)</code> — index of the first element ≥ <code>x</code>. If every element is &lt; <code>x</code>, return <code>a.length</code>.</p>
            <p class="task-text">Example: <code>a = {1, 2, 2, 2, 5, 8}</code>, <code>x = 2</code> → <code>1</code>; <code>x = 3</code> → <code>4</code>.</p>
          </div>
          <span class="task-badge badge-practice">Practice</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans8">Show answer</button>
        <div id="ans8" class="answer" role="region" aria-label="Answer to task 3">
          <strong>Sample solution:</strong>
<pre><code class="language-java">static int lowerBound(int[] a, int x) {
    int left = 0, right = a.length; // right is exclusive
    while (left &lt; right) {
        int mid = left + (right - left) / 2;
        if (a[mid] &lt; x) left = mid + 1;
        else right = mid;
    }
    return left;
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Task 4</div>
            <p class="task-text">Using <code>Arrays.binarySearch</code>, write a snippet: sort <code>{9, 1, 4, 7, 2}</code>, find <code>4</code>, and if searching for <code>5</code> — compute and print the <strong>insertion point</strong>.</p>
          </div>
          <span class="task-badge badge-practice">Practice</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans9">Show answer</button>
        <div id="ans9" class="answer" role="region" aria-label="Answer to task 4">
          <strong>Sample solution:</strong>
<pre><code class="language-java">int[] a = {9, 1, 4, 7, 2};
Arrays.sort(a); // [1, 2, 4, 7, 9]

int found = Arrays.binarySearch(a, 4); // 2

int miss = Arrays.binarySearch(a, 5);  // negative
int insertionPoint = -(miss) - 1;      // 3 (between 4 and 7)
System.out.println(insertionPoint);</code></pre>
        </div>
      </div>

      <h3>Invent an algorithm and write the code</h3>

      <div class="task task-algo">
        <div class="task-header">
          <div>
            <div class="task-num">Task 5</div>
            <p class="task-text"><strong>Problem:</strong> a sorted array may contain duplicates. Return the <strong>count</strong> of occurrences of <code>x</code> in <code>O(log n)</code> (not a full linear scan).</p>
            <p class="task-text">Example: <code>{1, 2, 2, 2, 5}</code>, <code>x = 2</code> → <code>3</code>.</p>
            <p class="task-text">Invent an algorithm (hint: lower + upper bound) and write <code>int countOccurrences(int[] a, int x)</code>.</p>
          </div>
          <span class="task-badge badge-algo">Algorithm</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans10">Show answer</button>
        <div id="ans10" class="answer" role="region" aria-label="Answer to task 5">
          <p><strong>Idea:</strong> <code>count = upperBound(x) - lowerBound(x)</code>.</p>
<pre><code class="language-java">static int upperBound(int[] a, int x) {
    int left = 0, right = a.length;
    while (left &lt; right) {
        int mid = left + (right - left) / 2;
        if (a[mid] &lt;= x) left = mid + 1;
        else right = mid;
    }
    return left;
}

static int countOccurrences(int[] a, int x) {
    return upperBound(a, x) - lowerBound(a, x);
}</code></pre>
          <p style="margin-top:10px;">(Reuse <code>lowerBound</code> from task 3.)</p>
        </div>
      </div>

      <div class="task task-algo">
        <div class="task-header">
          <div>
            <div class="task-num">Task 6</div>
            <p class="task-text"><strong>Problem:</strong> given an ascending sorted array and a number <code>x</code>. Return the index of the element <strong>closest</strong> to <code>x</code> by value. If two are equally close — return the smaller (left) index.</p>
            <p class="task-text">Example: <code>{1, 4, 6, 10}</code>, <code>x = 7</code> → index <code>2</code> (6 is closer than 10).</p>
            <p class="task-text">Write <code>int closestIndex(int[] a, int x)</code>. Do not consider an empty array.</p>
          </div>
          <span class="task-badge badge-algo">Algorithm</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans11">Show answer</button>
        <div id="ans11" class="answer" role="region" aria-label="Answer to task 6">
          <p><strong>Idea:</strong> lower bound of <code>x</code> gives the right candidate; the left neighbour is the other. Compare distances.</p>
<pre><code class="language-java">static int closestIndex(int[] a, int x) {
    int i = lowerBound(a, x);
    if (i == 0) return 0;
    if (i == a.length) return a.length - 1;
    // candidates: i-1 and i
    if (Math.abs(a[i - 1] - x) &lt;= Math.abs(a[i] - x)) return i - 1;
    return i;
}</code></pre>
        </div>
      </div>

      <div class="task task-algo">
        <div class="task-header">
          <div>
            <div class="task-num">Task 7</div>
            <p class="task-text"><strong>Problem:</strong> given an integer array <em>without</em> the “already sorted” requirement. You must answer whether value <code>x</code> exists, but so that <strong>many</strong> queries on the same array are fast.</p>
            <p class="task-text">Invent an approach: what to do once up front, and how to search later. Write a class/methods at idea level, e.g. prepare + <code>boolean contains(int x)</code>.</p>
          </div>
          <span class="task-badge badge-algo">Algorithm</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans12">Show answer</button>
        <div id="ans12" class="answer" role="region" aria-label="Answer to task 7">
          <p><strong>Idea:</strong> copy and sort once (<code>O(n log n)</code>), then each query is binary search <code>O(log n)</code>. Alternative: put all values in a <code>HashSet</code> — average <code>O(1)</code> queries, more memory.</p>
<pre><code class="language-java">class FastLookup {
    private final int[] sorted;

    FastLookup(int[] a) {
        sorted = Arrays.copyOf(a, a.length);
        Arrays.sort(sorted);
    }

    boolean contains(int x) {
        return Arrays.binarySearch(sorted, x) &gt;= 0;
    }
}</code></pre>
          <p style="margin-top:10px;">Choosing sort+binary vs HashSet is a trade-off of memory, order, and constants (as in lessons 6–7).</p>
        </div>
      </div>
"""

AM_BODY = r"""
      <h1>Մոդուլ 2: Algorithms &amp; Data Structure (առաջադրանքներ)</h1>
      <h2>Որոնման ալգորիթմներ<br><span style="font-size:20px;font-weight:400;color:var(--ink-soft);">Searching Algorithms</span></h2>

      <h3>Հարցեր</h3>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Հարց 1</div>
            <p class="task-text">Ո՞րն է գծային և բինար որոնման սկզբունքային տարբերությունը։ Նշեք՝</p>
            <ul>
              <li>տվյալների պահանջը;</li>
              <li>տիպիկ բարդությունը;</li>
              <li>երբ գծայինը դեռ տեղին է։</li>
            </ul>
          </div>
          <span class="task-badge badge-theory">Հարց</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans1">Ցույց տալ պատասխանը</button>
        <div id="ans1" class="answer" role="region" aria-label="Պատասխան հարց 1">
          <strong>Պատասխան.</strong>
          <ul>
            <li><strong>Տվյալներ.</strong> գծայինը աշխատում է ցանկացած զանգվածի վրա. բինարը —— միայն <em>տեսակավորված</em> զանգվածի վրա (ընտրված կարգով)։</li>
            <li><strong>Բարդություն.</strong> գծային <code>O(n)</code>. բինար <code>O(log n)</code>։</li>
            <li><strong>Գծայինը տեղին է.</strong> փոքր զանգված, չտեսակավորված տվյալներ, երբ տեսակավորումը թանկ է, կամ պետք է «առաջինը սկզբից» առանց կարգ պատրաստելու։</li>
          </ul>
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Հարց 2</div>
            <p class="task-text">Ի՞նչ կլինի, եթե բինար որոնումը կանչեք <strong>չտեսակավորված</strong> զանգվածի վրա։ Ինչու՞ է սա վտանգավոր սխալ։</p>
          </div>
          <span class="task-badge badge-theory">Հարց</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans2">Ցույց տալ պատասխանը</button>
        <div id="ans2" class="answer" role="region" aria-label="Պատասխան հարց 2">
          <strong>Պատասխան.</strong> Արդյունքը <strong>անսպասելի</strong> է. ալգորիթմը կարող է վերադարձնել «չգտնվեց», թեև տարրը կա, կամ սխալ ինդեքս։ Կոմպիլյատորը և runtime-ը սովորաբար <em>չեն</em> ստուգում տեսակավորված լինելը —— սա տրամաբանական բագ է, ոչ թե բացառություն։ Ուստի «զանգվածը տեսակավորված է» պայմանագիրը կանչող կոդի պատասխանատվությունն է։
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Հարց 3</div>
            <p class="task-text">Ինչպե՞ս է վարվում Java-ի <code>Arrays.binarySearch</code>-ը, եթե տարրը <strong>չի գտնվել</strong>։ Ի՞նչ է նշանակում բացասական արդյունքը և ինչպե՞ս դրանից ստանալ insertion point։</p>
          </div>
          <span class="task-badge badge-theory">Հարց</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans3">Ցույց տալ պատասխանը</button>
        <div id="ans3" class="answer" role="region" aria-label="Պատասխան հարց 3">
          <strong>Պատասխան.</strong> Եթե գտնվել է —— վերադարձվում է ինդեքսը (≥ 0)։ Եթե ոչ —— բացասական թիվ՝ <code>-(insertionPoint) - 1</code> ձևով։
          <p style="margin-top:10px;">Տեղադրման տեղ՝ <code>int ip = -(result) - 1;</code> (կամ <code>~result</code>)։ Դա այն ինդեքսն է, որտեղ պետք է տեղադրել բանալին՝ կարգը պահելու համար։</p>
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Հարց 4</div>
            <p class="task-text">Բացատրեք <strong>lower bound</strong>-ի և <strong>upper bound</strong>-ի տարբերությունը <code>x</code> արժեքի համար տեսակավորված զանգվածում։ Ինչու՞ են դրանք պետք, եթե սովորական binary search արդեն կա։</p>
          </div>
          <span class="task-badge badge-theory">Հարց</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans4">Ցույց տալ պատասխանը</button>
        <div id="ans4" class="answer" role="region" aria-label="Պատասխան հարց 4">
          <strong>Պատասխան.</strong>
          <ul>
            <li><strong>Lower bound</strong> —— առաջին տարրի ինդեքսը, որ ≥ <code>x</code> է (հավասար <code>x</code>-երի «բլոկի» սկիզբը, եթե կան)։</li>
            <li><strong>Upper bound</strong> —— առաջին տարրի ինդեքսը, որ &gt; <code>x</code> է (բլոկի վերջը)։</li>
          </ul>
          <p style="margin-top:10px;">Սովորական binary search-ը կրկնօրինակների դեպքում կարող է վերադարձնել <code>x</code>-ի <em>ցանկացած</em> ինդեքս։ Lower/upper պետք են առաջին/վերջին հայտնության, քանակի հաշվարկի և կարգը պահող տեղադրման համար։</p>
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Հարց 5</div>
            <p class="task-text">Ինչու՞ բինար որոնման մեջ հաճախ գրում են <code>mid = left + (right - left) / 2</code>, ոչ թե <code>(left + right) / 2</code>։ Ինչի՞ հետ է սա կապված մեծ զանգվածներում։</p>
          </div>
          <span class="task-badge badge-theory">Հարց</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans5">Ցույց տալ պատասխանը</button>
        <div id="ans5" class="answer" role="region" aria-label="Պատասխան հարց 5">
          <strong>Պատասխան.</strong> Շատ մեծ ինդեքսների դեպքում <code>left + right</code>-ը կարող է overflow անել <code>int</code>-ը (<code>Integer.MAX_VALUE</code>-ից դուրս) և տալ սխալ/բացասական <code>mid</code>։ <code>left + (right - left) / 2</code> բանաձևը խուսափում է այդ overflow-ից։ Java-ում սովորական զանգվածի երկարությունը միևնույն է սահմանափակված է <code>int</code>-ով, բայց սովորությունը կարևոր է long ինդեքսների / այլ լեզուների համար։
        </div>
      </div>

      <h3>Պրակտիկա —— գրել կոդ</h3>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Առաջադրանք 1</div>
            <p class="task-text">Գրեք <code>int linearSearch(int[] a, int x)</code>՝ վերադարձնել <code>x</code>-ի առաջին հայտնության ինդեքսը կամ <code>-1</code>, եթե չկա։</p>
            <p class="task-text">Ստուգեք <code>{4, 2, 9, 2, 7}</code>-ով՝ որոնելով <code>2</code> և <code>5</code>։</p>
          </div>
          <span class="task-badge badge-practice">Պրակտիկա</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans6">Ցույց տալ պատասխանը</button>
        <div id="ans6" class="answer" role="region" aria-label="Պատասխան առաջադրանք 1">
          <strong>Լուծման օրինակ.</strong>
<pre><code class="language-java">static int linearSearch(int[] a, int x) {
    for (int i = 0; i &lt; a.length; i++) {
        if (a[i] == x) return i;
    }
    return -1;
}
// linearSearch({4,2,9,2,7}, 2) → 1
// linearSearch({4,2,9,2,7}, 5) → -1</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Առաջադրանք 2</div>
            <p class="task-text">Գրեք <strong>իտերատիվ</strong> բինար որոնում <code>int binarySearch(int[] a, int x)</code>՝ աճման կարգով տեսակավորված զանգվածի համար։ Վերադարձնել <code>x</code>-ի ցանկացած ինդեքս կամ <code>-1</code>։</p>
            <p class="task-text">Զանգված՝ <code>{1, 3, 5, 7, 9, 11}</code>։</p>
          </div>
          <span class="task-badge badge-practice">Պրակտիկա</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans8">Ցույց տալ պատասխանը</button>
        <div id="ans7" class="answer" role="region" aria-label="Պատասխան առաջադրանք 2">
          <strong>Լուծման օրինակ.</strong>
<pre><code class="language-java">static int binarySearch(int[] a, int x) {
    int left = 0, right = a.length - 1;
    while (left &lt;= right) {
        int mid = left + (right - left) / 2;
        if (a[mid] == x) return mid;
        if (a[mid] &lt; x) left = mid + 1;
        else right = mid - 1;
    }
    return -1;
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Առաջադրանք 3</div>
            <p class="task-text">Իրականացրեք <code>int lowerBound(int[] a, int x)</code> —— առաջին տարրի ինդեքսը, որ ≥ <code>x</code> է։ Եթե բոլոր տարրերը &lt; <code>x</code> են, վերադարձնել <code>a.length</code>։</p>
            <p class="task-text">Օրինակ՝ <code>a = {1, 2, 2, 2, 5, 8}</code>, <code>x = 2</code> → <code>1</code>; <code>x = 3</code> → <code>4</code>։</p>
          </div>
          <span class="task-badge badge-practice">Պրակտիկա</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans8">Ցույց տալ պատասխանը</button>
        <div id="ans8" class="answer" role="region" aria-label="Պատասխան առաջադրանք 3">
          <strong>Լուծման օրինակ.</strong>
<pre><code class="language-java">static int lowerBound(int[] a, int x) {
    int left = 0, right = a.length; // right՝ exclusive
    while (left &lt; right) {
        int mid = left + (right - left) / 2;
        if (a[mid] &lt; x) left = mid + 1;
        else right = mid;
    }
    return left;
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Առաջադրանք 4</div>
            <p class="task-text"><code>Arrays.binarySearch</code>-ով գրեք հատված. տեսակավորել <code>{9, 1, 4, 7, 2}</code>, գտնել <code>4</code>, իսկ <code>5</code> որոնելիս —— հաշվել և տպել <strong>insertion point</strong>-ը։</p>
          </div>
          <span class="task-badge badge-practice">Պրակտիկա</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans9">Ցույց տալ պատասխանը</button>
        <div id="ans9" class="answer" role="region" aria-label="Պատասխան առաջադրանք 4">
          <strong>Լուծման օրինակ.</strong>
<pre><code class="language-java">int[] a = {9, 1, 4, 7, 2};
Arrays.sort(a); // [1, 2, 4, 7, 9]

int found = Arrays.binarySearch(a, 4); // 2

int miss = Arrays.binarySearch(a, 5);  // բացասական
int insertionPoint = -(miss) - 1;      // 3 (4-ի և 7-ի միջև)
System.out.println(insertionPoint);</code></pre>
        </div>
      </div>

      <h3>Հորինիր ալգորիթմ և գրիր կոդ</h3>

      <div class="task task-algo">
        <div class="task-header">
          <div>
            <div class="task-num">Առաջադրանք 5</div>
            <p class="task-text"><strong>Պայման.</strong> տեսակավորված զանգվածը կարող է պարունակել կրկնօրինակներ։ Պետք է վերադարձնել <code>x</code> արժեքի հայտնությունների <strong>քանակը</strong>՝ <code>O(log n)</code>-ով (ոչ թե ամբողջ զանգվածի գծային անցումով)։</p>
            <p class="task-text">Օրինակ՝ <code>{1, 2, 2, 2, 5}</code>, <code>x = 2</code> → <code>3</code>։</p>
            <p class="task-text">Հորինեք ալգորիթմ (հուշում՝ lower + upper bound) և գրեք <code>int countOccurrences(int[] a, int x)</code>։</p>
          </div>
          <span class="task-badge badge-algo">Ալգորիթմ</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans10">Ցույց տալ պատասխանը</button>
        <div id="ans10" class="answer" role="region" aria-label="Պատասխան առաջադրանք 5">
          <p><strong>Գաղափար.</strong> <code>count = upperBound(x) - lowerBound(x)</code>։</p>
<pre><code class="language-java">static int upperBound(int[] a, int x) {
    int left = 0, right = a.length;
    while (left &lt; right) {
        int mid = left + (right - left) / 2;
        if (a[mid] &lt;= x) left = mid + 1;
        else right = mid;
    }
    return left;
}

static int countOccurrences(int[] a, int x) {
    return upperBound(a, x) - lowerBound(a, x);
}</code></pre>
          <p style="margin-top:10px;">(Օգտագործեք առաջադրանք 3-ի <code>lowerBound</code>-ը։)</p>
        </div>
      </div>

      <div class="task task-algo">
        <div class="task-header">
          <div>
            <div class="task-num">Առաջադրանք 6</div>
            <p class="task-text"><strong>Պայման.</strong> տրված են աճման կարգով տեսակավորված զանգված և թիվ <code>x</code>։ Վերադարձրեք այն տարրի ինդեքսը, որն արժեքով <strong>ամենամոտն</strong> է <code>x</code>-ին։ Եթե երկուսը նույն հեռավորության վրա են —— վերադարձրեք ավելի փոքր (ձախ) ինդեքսը։</p>
            <p class="task-text">Օրինակ՝ <code>{1, 4, 6, 10}</code>, <code>x = 7</code> → ինդեքս <code>2</code> (6-ն ավելի մոտ է, քան 10-ը)։</p>
            <p class="task-text">Գրեք <code>int closestIndex(int[] a, int x)</code>։ Դատարկ զանգվածը մի դիտարկեք։</p>
          </div>
          <span class="task-badge badge-algo">Ալգորիթմ</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans11">Ցույց տալ պատասխանը</button>
        <div id="ans11" class="answer" role="region" aria-label="Պատասխան առաջադրանք 6">
          <p><strong>Գաղափար.</strong> <code>x</code>-ի lower bound-ը տալիս է աջ թեկնածուն. ձախ հարևանը —— երկրորդը։ Համեմատեք հեռավորությունները։</p>
<pre><code class="language-java">static int closestIndex(int[] a, int x) {
    int i = lowerBound(a, x);
    if (i == 0) return 0;
    if (i == a.length) return a.length - 1;
    // թեկնածուներ՝ i-1 և i
    if (Math.abs(a[i - 1] - x) &lt;= Math.abs(a[i] - x)) return i - 1;
    return i;
}</code></pre>
        </div>
      </div>

      <div class="task task-algo">
        <div class="task-header">
          <div>
            <div class="task-num">Առաջադրանք 7</div>
            <p class="task-text"><strong>Պայման.</strong> տրված է ամբողջ թվերի զանգված <em>առանց</em> «արդեն տեսակավորված է» պահանջի։ Պետք է պատասխանել՝ կա՞ <code>x</code> արժեքը, բայց այնպես, որ նույն զանգվածի վրա <strong>շատ</strong> հարցումները արագ լինեն։</p>
            <p class="task-text">Հորինեք մոտեցում. ինչ անել մեկ անգամ նախապես և ինչպես որոնել հետո։ Գրեք դաս/մեթոդներ գաղափարի մակարդակով, օրինակ prepare և <code>boolean contains(int x)</code>։</p>
          </div>
          <span class="task-badge badge-algo">Ալգորիթմ</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans12">Ցույց տալ պատասխանը</button>
        <div id="ans12" class="answer" role="region" aria-label="Պատասխան առաջադրանք 7">
          <p><strong>Գաղափար.</strong> մեկ անգամ պատճենել և տեսակավորել (<code>O(n log n)</code>), հետո յուրաքանչյուր հարցում —— binary search <code>O(log n)</code>։ Այլընտրանք՝ բոլոր արժեքները դնել <code>HashSet</code> —— միջինում <code>O(1)</code> հարցումներ, ավելի շատ հիշողություն։</p>
<pre><code class="language-java">class FastLookup {
    private final int[] sorted;

    FastLookup(int[] a) {
        sorted = Arrays.copyOf(a, a.length);
        Arrays.sort(sorted);
    }

    boolean contains(int x) {
        return Arrays.binarySearch(sorted, x) &gt;= 0;
    }
}</code></pre>
          <p style="margin-top:10px;">Sort+binary vs HashSet ընտրությունը հիշողության, կարգի և հաստատունների կոմպրոմիս է (ինչպես դասեր 6–7-ում)։</p>
        </div>
      </div>
"""

# Fix AM task 2 button data-target typo: should be ans7
AM_BODY = AM_BODY.replace(
    """            <div class="task-num">Առաջադրանք 2</div>
            <p class="task-text">Գրեք <strong>իտերատիվ</strong> բինար որոնում <code>int binarySearch(int[] a, int x)</code>՝ աճման կարգով տեսակավորված զանգվածի համար։ Վերադարձնել <code>x</code>-ի ցանկացած ինդեքս կամ <code>-1</code>։</p>
            <p class="task-text">Զանգված՝ <code>{1, 3, 5, 7, 9, 11}</code>։</p>
          </div>
          <span class="task-badge badge-practice">Պրակտիկա</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans8">Ցույց տալ պատասխանը</button>
        <div id="ans7" class="answer" """,
    """            <div class="task-num">Առաջադրանք 2</div>
            <p class="task-text">Գրեք <strong>իտերատիվ</strong> բինար որոնում <code>int binarySearch(int[] a, int x)</code>՝ աճման կարգով տեսակավորված զանգվածի համար։ Վերադարձնել <code>x</code>-ի ցանկացած ինդեքս կամ <code>-1</code>։</p>
            <p class="task-text">Զանգված՝ <code>{1, 3, 5, 7, 9, 11}</code>։</p>
          </div>
          <span class="task-badge badge-practice">Պրակտիկա</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans7">Ցույց տալ պատասխանը</button>
        <div id="ans7" class="answer" """,
)

write("EN", "en", "Tasks — Searching Algorithms", EN_BODY, "02_searching_algorithms_tasks_EN.html")
write("AM", "hy", "Առաջադրանքներ — Որոնման ալգորիթմներ", AM_BODY, "02_searching_algorithms_tasks_AM.html")
