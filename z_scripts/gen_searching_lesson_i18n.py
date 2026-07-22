# -*- coding: utf-8 -*-
"""Generate EN/AM versions of Searching Algorithms lesson."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "lessons" / "002 Algorithms & Data Structure"
RU = (BASE / "RU" / "02_searching_algorithms.html").read_text(encoding="utf-8")

head_end = RU.index("</head>") + len("</head>")
script_start = RU.index("  <script>")
head = RU[:head_end]
script = RU[script_start:].replace(
    "        if (targetLang !== 'RU') return; // EN/AM пока нет\n        ",
    "        ",
)

EN_BODY = r'''
<body>
  <div class="topbar">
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
  </div>

  <div class="page">
    <div class="lesson-card">
      <h1>Module 2: Algorithms &amp; Data Structure</h1>
      <h2>Searching Algorithms<br><span style="font-size:20px; font-weight:400; color:var(--ink-soft);">Алгоритмы поиска</span></h2>

<h3>2.1. What is searching</h3>
<p><strong>Searching</strong> is finding an element (or its position) in a data set by a given criterion: equality to a key, “first ≥ X”, membership in a set, etc.</p>
<p>Search appears in almost every application:</p>
<ul>
<li>find a user by id;</li>
<li>check whether a product exists in a catalog;</li>
<li>find the first matching record in a sorted log;</li>
<li>answer “yes / no” as fast as possible.</li>
</ul>
<p>The key question for an algorithm designer: <strong>what assumptions do the data satisfy</strong> (are they sorted, is there an index/hash) — that decides the algorithm and its complexity.</p>
<hr />

<h3>2.2. Linear Search</h3>
<p>The simplest approach: scan elements one by one until you find the target or reach the end.</p>
<pre><code class="language-java">public static int linearSearch(int[] a, int target) {
    for (int i = 0; i &lt; a.length; i++) {
        if (a[i] == target) {
            return i; // index of the found element
        }
    }
    return -1; // not found
}
</code></pre>
<ul>
<li>Complexity: <code>O(n)</code> average and worst; <code>O(1)</code> best (element at the start).</li>
<li>Memory: <code>O(1)</code>.</li>
<li>Works on <strong>any</strong> data — sorting is not required.</li>
<li>Good for small arrays or a one-off search when sorting would cost more than a single pass.</li>
</ul>
<p>In Java the same idea appears in manual list iteration or <code>List.indexOf</code> for small collections.</p>
<hr />

<h3>2.3. Binary Search</h3>
<p>If the array is <strong>sorted</strong>, you can discard half of the range on each step:</p>
<ol>
<li>look at the middle element;</li>
<li>if it equals the target — done;</li>
<li>if the target is smaller — search left;</li>
<li>if larger — search right.</li>
</ol>
<pre><code class="language-java">public static int binarySearch(int[] a, int target) {
    int low = 0;
    int high = a.length - 1;
    while (low &lt;= high) {
        int mid = low + (high - low) / 2; // safer than (low + high) / 2
        if (a[mid] == target) return mid;
        if (a[mid] &lt; target) low = mid + 1;
        else high = mid - 1;
    }
    return -1;
}
</code></pre>
<ul>
<li>Complexity: <code>O(log n)</code>.</li>
<li>Memory: <code>O(1)</code> for the iterative version (<code>O(log n)</code> stack for recursive).</li>
<li><strong>Required condition:</strong> data must be sorted in the same order the algorithm compares.</li>
</ul>
<p><strong>Link to the previous lesson:</strong> if data is searched often, it is better to sort once (<code>O(n log n)</code>) and then search in <code>O(log n)</code> than to do a linear scan every time.</p>
<hr />

<h3>2.4. Binary search in the Java API</h3>
<pre><code class="language-java">int[] a = {1, 3, 5, 7, 9};
int idx = Arrays.binarySearch(a, 7); // 3

List&lt;String&gt; names = List.of("Anna", "Bob", "Carl");
int pos = Collections.binarySearch(names, "Bob"); // 1
</code></pre>
<p>Important JDK details:</p>
<ul>
<li>if the element is <strong>not found</strong>, <code>Arrays.binarySearch</code> returns a negative number: <code>-(insertionPoint) - 1</code>, where <code>insertionPoint</code> is the index where the element could be inserted to keep order;</li>
<li>the array/list must be sorted; otherwise the result is <strong>undefined</strong> (not a compile error — a logically wrong answer);</li>
<li>for objects you need a consistent <code>Comparable</code> / <code>Comparator</code>.</li>
</ul>
<pre><code class="language-java">int[] a = {1, 3, 5, 7, 9};
int r = Arrays.binarySearch(a, 6); // negative
int insertAt = -r - 1;             // 3 — between 5 and 7
</code></pre>
<hr />

<h3>2.5. Lower and upper bound</h3>
<p>Often you need not “exact equality”, but:</p>
<ul>
<li><strong>lower bound</strong> — the first index where the element ≥ target;</li>
<li><strong>upper bound</strong> — the first index where the element &gt; target.</li>
</ul>
<p>This is the base for tasks like: “first day with temperature ≥ 20”, “how many elements in [L, R]”, inserting into a sorted array.</p>
<pre><code class="language-java">// lower bound: first index i where a[i] &gt;= target
public static int lowerBound(int[] a, int target) {
    int low = 0, high = a.length; // half-open [low, high)
    while (low &lt; high) {
        int mid = low + (high - low) / 2;
        if (a[mid] &lt; target) low = mid + 1;
        else high = mid;
    }
    return low;
}
</code></pre>
<p>Plain JDK has no separate lower/upper bound methods, but you can express them via <code>binarySearch</code> + insertion point or write them explicitly as above.</p>
<hr />

<h3>2.6. When to choose which algorithm</h3>
<table>
<thead>
<tr>
<th>Situation</th>
<th>Approach</th>
<th>Complexity</th>
</tr>
</thead>
<tbody>
<tr>
<td>Small array, no sorting</td>
<td>Linear Search</td>
<td><code>O(n)</code></td>
</tr>
<tr>
<td>Sorted array, many queries</td>
<td>Binary Search</td>
<td><code>O(log n)</code> per query</td>
</tr>
<tr>
<td>Frequent inserts + search</td>
<td>TreeMap / TreeSet</td>
<td><code>O(log n)</code></td>
</tr>
<tr>
<td>Very fast exact lookup</td>
<td>HashMap / HashSet</td>
<td>average <code>O(1)</code></td>
</tr>
<tr>
<td>Range queries by key</td>
<td>sorted array / TreeMap</td>
<td><code>O(log n)</code> + output</td>
</tr>
</tbody>
</table>
<p><strong>Important:</strong> hash tables do not replace binary search when you need order or ranges (“all keys from 10 to 20”). Hash gives fast exact match, but not ordering.</p>
<hr />

<h3>2.7. Advanced level: for Middle/Senior developers</h3>
<p><strong>1. Overflow when computing mid</strong></p>
<p>Classic bug: <code>int mid = (low + high) / 2;</code> — for large indexes <code>low + high</code> may overflow <code>int</code> and produce a negative mid. Safe form:</p>
<pre><code class="language-java">int mid = low + (high - low) / 2;
// or: int mid = (low + high) &gt;&gt;&gt; 1;
</code></pre>
<p>JDK binary search historically accounted for this class of bugs — a common interview topic.</p>
<p><strong>2. Why a “nearly sorted” array breaks binary search</strong></p>
<p>The algorithm invariant relies on a total order. One misplaced element can send the search into the wrong half. So before <code>Arrays.binarySearch</code> either guarantee the sort contract or call <code>Arrays.sort</code> explicitly.</p>
<p><strong>3. <code>Collections.binarySearch</code> and Comparator</strong></p>
<pre><code class="language-java">list.sort(Comparator.comparingInt(String::length));
int i = Collections.binarySearch(list, "Hi",
        Comparator.comparingInt(String::length));
</code></pre>
<p>The comparator used for search must be <strong>the same</strong> (equivalent) as for sorting. Otherwise insertion point and found index are meaningless.</p>
<p><strong>4. Binary search vs HashMap: different contracts</strong></p>
<ul>
<li><code>HashMap</code>: average <code>O(1)</code>, no order; theoretical worst case <code>O(n)</code> (before Java 8 — long chains; after — treeified bins).</li>
<li>Binary search / <code>TreeMap</code>: stable <code>O(log n)</code>, ordered keys and ranges.</li>
</ul>
<p>The choice is not “what is faster on paper”, but which operations the system needs.</p>
<p><strong>5. Search in an unbounded / very large stream</strong></p>
<p>If the upper bound is unknown (infinite ascending stream), first expand the right bound exponentially (<code>1, 2, 4, 8, …</code>), then run ordinary binary search on the found segment. This is the standard “unbounded binary search” technique.</p>
<p><strong>6. Branch prediction and practice</strong></p>
<p>For very small <code>n</code>, linear search can beat binary search due to branch predictability and no range-splitting overhead. Real libraries therefore use thresholds — Big O theory does not cancel constants.</p>
<hr />

<h3>2.8. Key terms</h3>
<table>
<thead>
<tr>
<th>Term</th>
<th>Meaning</th>
</tr>
</thead>
<tbody>
<tr>
<td>Linear Search</td>
<td>Sequential scan, <code>O(n)</code></td>
</tr>
<tr>
<td>Binary Search</td>
<td>Halving search on sorted data, <code>O(log n)</code></td>
</tr>
<tr>
<td>Insertion point</td>
<td>Place to insert an element to keep order</td>
</tr>
<tr>
<td>Lower bound</td>
<td>First position where element ≥ target</td>
</tr>
<tr>
<td>Upper bound</td>
<td>First position where element &gt; target</td>
</tr>
<tr>
<td>Exact lookup</td>
<td>Exact key search (typically HashMap)</td>
</tr>
</tbody>
</table>
<hr />

<h3>2.9. Short summary</h3>
<ul>
<li>Linear search is universal and simple, but grows as <code>O(n)</code>.</li>
<li>Binary search gives <code>O(log n)</code>, but requires sorted data.</li>
<li>In Java use <code>Arrays.binarySearch</code> / <code>Collections.binarySearch</code> and understand the negative insertion point.</li>
<li>Lower/upper bound extend binary search to range problems.</li>
<li>HashMap is faster for exact match, but does not replace ordered search.</li>
<li>At Senior level: mid overflow, Comparator consistency, unbounded search, practical constants vs Big O.</li>
</ul>

      <div class="next-topic">
        <em>Next topic:</em> <strong>Divide and Conquer Algorithms</strong> — the “divide and conquer” strategy, recursive problem splitting, and links to Merge Sort / binary search.
      </div>
    </div>
  </div>

'''

AM_BODY = r'''
<body>
  <div class="topbar">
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
  </div>

  <div class="page">
    <div class="lesson-card">
      <h1>Մոդուլ 2: Algorithms &amp; Data Structure</h1>
      <h2>Որոնման ալգորիթմներ<br><span style="font-size:20px; font-weight:400; color:var(--ink-soft);">Searching Algorithms</span></h2>

<h3>2.1. Ի՞նչ է որոնումը</h3>
<p><strong>Որոնումը</strong> տվյալների հավաքածուում տարրի (կամ նրա դիրքի) գտնումն է տրված չափանիշով՝ բանալու հավասարություն, «առաջին ≥ X», պատկանելություն բազմությանը և այլն։</p>
<p>Որոնումը հանդիպում է գրեթե ամեն հավելվածում՝</p>
<ul>
<li>գտնել օգտատիրոջը id-ով;</li>
<li>ստուգել՝ ապրանքը կա՞ կատալոգում;</li>
<li>գտնել առաջին համապատասխան գրառումը տեսակավորված լոգում;</li>
<li>պատասխանել «այո / ոչ» հնարավորինս արագ։</li>
</ul>
<p>Ալգորիթմիստի հիմնական հարցը՝ <strong>ինչ նախադրյալներ ունեն տվյալները</strong> (տեսակավորվա՞ծ են, կա՞ ինդեքս/հեշ) — դրանից է կախված ալգորիթմի ընտրությունը և բարդությունը։</p>
<hr />

<h3>2.2. Գծային որոնում (Linear Search)</h3>
<p>Ամենապարզ մոտեցումը՝ տարրերը դիտարկել հերթով, մինչև գտնենք թիրախը կամ հասնենք վերջին։</p>
<pre><code class="language-java">public static int linearSearch(int[] a, int target) {
    for (int i = 0; i &lt; a.length; i++) {
        if (a[i] == target) {
            return i;
        }
    }
    return -1;
}
</code></pre>
<ul>
<li>Բարդություն՝ <code>O(n)</code> միջին և վատագույնում; <code>O(1)</code> լավագույնում։</li>
<li>Հիշողություն՝ <code>O(1)</code>։</li>
<li>Աշխատում է <strong>ցանկացած</strong> տվյալների վրա — տեսակավորում պետք չէ։</li>
<li>Հարմար է փոքր զանգվածների կամ մեկանգամյա որոնման համար։</li>
</ul>
<p>Java-ում նույն իմաստն ունեն ձեռքով անցումը կամ <code>List.indexOf</code>-ը փոքր հավաքածուների համար։</p>
<hr />

<h3>2.3. Երկուական որոնում (Binary Search)</h3>
<p>Եթե զանգվածը <strong>տեսակավորված</strong> է, յուրաքանչյուր քայլում կարելի է մերժել միջակայքի կեսը՝</p>
<ol>
<li>նայել միջին տարրին;</li>
<li>եթե հավասար է թիրախին — գտնված է;</li>
<li>եթե թիրախը փոքր է — որոնել ձախում;</li>
<li>եթե մեծ է — որոնել աջում։</li>
</ol>
<pre><code class="language-java">public static int binarySearch(int[] a, int target) {
    int low = 0;
    int high = a.length - 1;
    while (low &lt;= high) {
        int mid = low + (high - low) / 2;
        if (a[mid] == target) return mid;
        if (a[mid] &lt; target) low = mid + 1;
        else high = mid - 1;
    }
    return -1;
}
</code></pre>
<ul>
<li>Բարդություն՝ <code>O(log n)</code>։</li>
<li>Հիշողություն՝ <code>O(1)</code> իտերատիվ տարբերակի համար։</li>
<li><strong>Պարտադիր պայման՝</strong> տվյալները պետք է տեսակավորված լինեն նույն կարգով, որով համեմատում է ալգորիթմը։</li>
</ul>
<p><strong>Կապ նախորդ դասի հետ՝</strong> եթե տվյալները հաճախ են որոնվում, ավելի շահավետ է մեկ անգամ տեսակավորել (<code>O(n log n)</code>) և հետո որոնել <code>O(log n)</code>-ով։</p>
<hr />

<h3>2.4. Երկուական որոնումը Java API-ում</h3>
<pre><code class="language-java">int[] a = {1, 3, 5, 7, 9};
int idx = Arrays.binarySearch(a, 7); // 3

List&lt;String&gt; names = List.of("Anna", "Bob", "Carl");
int pos = Collections.binarySearch(names, "Bob"); // 1
</code></pre>
<p>JDK-ի կարևոր մանրամասներ՝</p>
<ul>
<li>եթե տարրը <strong>չի գտնվել</strong>, <code>Arrays.binarySearch</code>-ը վերադարձնում է բացասական թիվ՝ <code>-(insertionPoint) - 1</code>;</li>
<li>զանգվածը/ցուցակը պետք է տեսակավորված լինի, այլապես արդյունքը <strong>անորոշ</strong> է;</li>
<li>օբյեկտների համար պետք է համաձայնեցված <code>Comparable</code> / <code>Comparator</code>։</li>
</ul>
<pre><code class="language-java">int[] a = {1, 3, 5, 7, 9};
int r = Arrays.binarySearch(a, 6);
int insertAt = -r - 1; // 3 — 5-ի և 7-ի միջև
</code></pre>
<hr />

<h3>2.5. Ստորին և վերին սահման (lower / upper bound)</h3>
<p>Հաճախ պետք է ոչ թե «ճշգրիտ հավասարություն», այլ՝</p>
<ul>
<li><strong>lower bound</strong> — առաջին ինդեքսը, որտեղ տարրը ≥ target;</li>
<li><strong>upper bound</strong> — առաջին ինդեքսը, որտեղ տարրը &gt; target։</li>
</ul>
<pre><code class="language-java">public static int lowerBound(int[] a, int target) {
    int low = 0, high = a.length;
    while (low &lt; high) {
        int mid = low + (high - low) / 2;
        if (a[mid] &lt; target) low = mid + 1;
        else high = mid;
    }
    return low;
}
</code></pre>
<p>Մաքուր JDK-ում առանձին lower/upper bound մեթոդներ չկան, բայց դրանք կարելի է արտահայտել <code>binarySearch</code> + insertion point-ով կամ գրել բացահայտ։</p>
<hr />

<h3>2.6. Երբ որ ալգորիթմն ընտրել</h3>
<table>
<thead>
<tr>
<th>Իրավիճակ</th>
<th>Մոտեցում</th>
<th>Բարդություն</th>
</tr>
</thead>
<tbody>
<tr>
<td>Փոքր զանգված, առանց տեսակավորման</td>
<td>Linear Search</td>
<td><code>O(n)</code></td>
</tr>
<tr>
<td>Տեսակավորված զանգված, շատ հարցումներ</td>
<td>Binary Search</td>
<td><code>O(log n)</code> հարցումին</td>
</tr>
<tr>
<td>Հաճախակի տեղադրումներ + որոնում</td>
<td>TreeMap / TreeSet</td>
<td><code>O(log n)</code></td>
</tr>
<tr>
<td>Շատ արագ exact lookup</td>
<td>HashMap / HashSet</td>
<td>միջինում <code>O(1)</code></td>
</tr>
<tr>
<td>Միջակայքային հարցումներ բանալիով</td>
<td>տեսակավորված զանգված / TreeMap</td>
<td><code>O(log n)</code> + ելք</td>
</tr>
</tbody>
</table>
<p><strong>Կարևոր՝</strong> հեշ-աղյուսակները չեն փոխարինում երկուական որոնմանը, երբ պետք է կարգ կամ միջակայք։ Հեշը տալիս է արագ exact match, բայց ոչ կարգավորվածություն։</p>
<hr />

<h3>2.7. Խորացված մակարդակ՝ Middle/Senior մշակողների համար</h3>
<p><strong>1. Overflow mid-ի հաշվարկում</strong></p>
<p>Դասական սխալ՝ <code>int mid = (low + high) / 2;</code> — մեծ ինդեքսների դեպքում <code>low + high</code>-ը կարող է overflow անել։ Անվտանգ ձև՝</p>
<pre><code class="language-java">int mid = low + (high - low) / 2;
// կամ՝ int mid = (low + high) &gt;&gt;&gt; 1;
</code></pre>
<p><strong>2. Ինչու է «գրեթե տեսակավորված» զանգվածը կոտրում binary search-ը</strong></p>
<p>Ալգորիթմի ինվարիանտը հիմնված է լրիվ կարգի վրա։ Մեկ սխալ տեղադրված տարր կարող է որոնումը ուղարկել սխալ կես։ Ուստի <code>Arrays.binarySearch</code>-ից առաջ երաշխավորեք տեսակավորման պայմանագիրը կամ կանչեք <code>Arrays.sort</code>։</p>
<p><strong>3. <code>Collections.binarySearch</code> և Comparator</strong></p>
<pre><code class="language-java">list.sort(Comparator.comparingInt(String::length));
int i = Collections.binarySearch(list, "Hi",
        Comparator.comparingInt(String::length));
</code></pre>
<p>Որոնման Comparator-ը պետք է լինի <strong>նույն</strong> (համարժեք), ինչ տեսակավորման ժամանակ։</p>
<p><strong>4. Binary search vs HashMap՝ տարբեր պայմանագրեր</strong></p>
<ul>
<li><code>HashMap</code>՝ միջինում <code>O(1)</code>, առանց կարգի;</li>
<li>Binary search / <code>TreeMap</code>՝ կայուն <code>O(log n)</code>, կա կարգ և միջակայքեր։</li>
</ul>
<p><strong>5. Որոնում անսահման / շատ մեծ հոսքում</strong></p>
<p>Եթե վերին սահմանը անհայտ է, նախ էքսպոնենցիալ ընդլայնում են աջ սահմանը (<code>1, 2, 4, 8, …</code>), ապա սովորական binary search։ Սա «unbounded binary search» տեխնիկան է։</p>
<p><strong>6. Branch prediction և պրակտիկա</strong></p>
<p>Շատ փոքր <code>n</code>-ի դեպքում գծային որոնումը երբեմն ավելի արագ է երկուականից՝ ճյուղերի կանխատեսելիության պատճառով։ Big O տեսությունը չի չեղարկում հաստատունները։</p>
<hr />

<h3>2.8. Հիմնական տերմիններ</h3>
<table>
<thead>
<tr>
<th>Տերմին</th>
<th>Իմաստը</th>
</tr>
</thead>
<tbody>
<tr>
<td>Linear Search</td>
<td>Հաջորդական դիտարկում, <code>O(n)</code></td>
</tr>
<tr>
<td>Binary Search</td>
<td>Կիսումով որոնում տեսակավորված տվյալների վրա, <code>O(log n)</code></td>
</tr>
<tr>
<td>Insertion point</td>
<td>Տեղադրման տեղ՝ կարգը պահելու համար</td>
</tr>
<tr>
<td>Lower bound</td>
<td>Առաջին դիրքը, որտեղ տարրը ≥ target</td>
</tr>
<tr>
<td>Upper bound</td>
<td>Առաջին դիրքը, որտեղ տարրը &gt; target</td>
</tr>
<tr>
<td>Exact lookup</td>
<td>Ճշգրիտ բանալու որոնում (սովորաբար HashMap)</td>
</tr>
</tbody>
</table>
<hr />

<h3>2.9. Կարճ ամփոփում</h3>
<ul>
<li>Գծային որոնումը ունիվերսալ է և պարզ, բայց աճում է որպես <code>O(n)</code>։</li>
<li>Երկուական որոնումը տալիս է <code>O(log n)</code>, բայց պահանջում է տեսակավորված տվյալներ։</li>
<li>Java-ում օգտագործեք <code>Arrays.binarySearch</code> / <code>Collections.binarySearch</code> և հասկացեք բացասական insertion point-ը։</li>
<li>Lower/upper bound-ը երկուական որոնումը տարածում են միջակայքային խնդիրների վրա։</li>
<li>HashMap-ը ավելի արագ է exact match-ի համար, բայց չի փոխարինում կարգավորված որոնմանը։</li>
<li>Senior մակարդակում՝ mid overflow, Comparator-ի համաձայնություն, unbounded search, հաստատուններ vs Big O։</li>
</ul>

      <div class="next-topic">
        <em>Հաջորդ թեմա՝</em> <strong>Divide and Conquer Algorithms</strong> — «բաժանիր և տիրիր» ռազմավարություն, խնդիրների ռեկուրսիվ բաժանում և կապ Merge Sort / երկուական որոնման հետ։
      </div>
    </div>
  </div>

'''


def write_lang(lang: str, body: str, html_lang: str, out_name: str):
    html = head.replace('lang="ru"', f'lang="{html_lang}"', 1) + "\n" + body + "\n" + script
    out = BASE / lang / out_name
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print("Wrote", lang, out_name)


write_lang("EN", EN_BODY, "en", "02_searching_algorithms_EN.html")
write_lang("AM", AM_BODY, "hy", "02_searching_algorithms_AM.html")

ru_path = BASE / "RU" / "02_searching_algorithms.html"
ru = ru_path.read_text(encoding="utf-8")
ru = ru.replace(
    "        if (targetLang !== 'RU') return; // EN/AM пока нет\n        ",
    "        ",
)
ru = ru.replace('data-lang="EN" title="Скоро"', 'data-lang="EN"')
ru = ru.replace('data-lang="AM" title="Скоро"', 'data-lang="AM"')
ru_path.write_text(ru, encoding="utf-8")
print("Updated RU lang switcher")
