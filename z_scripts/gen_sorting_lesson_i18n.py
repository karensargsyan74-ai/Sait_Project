# -*- coding: utf-8 -*-
"""Generate EN/AM versions of Sorting Algorithms lesson from shared CSS shell."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "lessons" / "002 Algorithms & Data Structure"
RU = (BASE / "RU" / "01_sorting_algorithms.html").read_text(encoding="utf-8")

# Extract head+style through </style></head> and script from RU
head_end = RU.index("</head>") + len("</head>")
script_start = RU.index("  <script>")
head = RU[:head_end]
script = RU[script_start:]

# Fix lang switcher: remove RU-only guard
script = script.replace(
    "        if (targetLang !== 'RU') return; // EN/AM пока нет\n        ",
    "        ",
)

STYLE_NOTE = ""  # head already has styles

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
      <h2>Sorting Algorithms<br><span style="font-size:20px; font-weight:400; color:var(--ink-soft);">Алгоритмы сортировки</span></h2>

<h3>1.1. What is sorting</h3>
<p><strong>Sorting</strong> is rearranging the elements of a collection (array, list) into a defined order: ascending, descending, or by a custom comparator.</p>
<p>Sorting is a fundamental operation in programming. It is needed for:</p>
<ul>
<li>fast search (binary search works only on sorted data);</li>
<li>convenient display (product lists, logs, rankings);</li>
<li>preparing data for other algorithms (merge, grouping, deduplication).</li>
</ul>
<p>It is important to separate two levels:</p>
<ul>
<li><strong>sorting algorithm</strong> — the logic of how elements are ordered;</li>
<li><strong>library API</strong> — for example <code>Arrays.sort()</code> / <code>Collections.sort()</code> in Java, where the concrete algorithm is already chosen by the JDK authors.</li>
</ul>
<hr />

<h3>1.2. How to evaluate a sorting algorithm</h3>
<p>Before looking at concrete algorithms, fix the comparison criteria:</p>
<table>
<thead>
<tr>
<th>Criterion</th>
<th>Meaning</th>
</tr>
</thead>
<tbody>
<tr>
<td><strong>Time complexity</strong></td>
<td>How many operations in best / average / worst case (Big O)</td>
</tr>
<tr>
<td><strong>Memory</strong></td>
<td>Whether extra memory beyond the input array is needed (in-place or not)</td>
</tr>
<tr>
<td><strong>Stability</strong></td>
<td>Whether the relative order of equal elements is preserved</td>
</tr>
<tr>
<td><strong>Adaptivity</strong></td>
<td>Whether the algorithm speeds up on already nearly sorted data</td>
</tr>
</tbody>
</table>
<p><strong>Stability example.</strong> Records <code>(name, age)</code>: <code>Anna 20</code>, <code>Bob 20</code>. If we sort only by age, a stable algorithm keeps Anna before Bob if that was the original order. An unstable one may swap them.</p>
<hr />

<h3>1.3. Bubble Sort</h3>
<p>Idea: repeatedly scan the array and swap adjacent elements if they are out of order. “Heavy” elements “bubble” toward the end.</p>
<pre><code class="language-java">public static void bubbleSort(int[] a) {
    int n = a.length;
    for (int i = 0; i &lt; n - 1; i++) {
        boolean swapped = false;
        for (int j = 0; j &lt; n - 1 - i; j++) {
            if (a[j] &gt; a[j + 1]) {
                int tmp = a[j];
                a[j] = a[j + 1];
                a[j + 1] = tmp;
                swapped = true;
            }
        }
        if (!swapped) break; // already sorted
    }
}
</code></pre>
<ul>
<li>Complexity: <code>O(n²)</code> average and worst; with a <code>swapped</code> flag — <code>O(n)</code> best case (already sorted).</li>
<li>Memory: <code>O(1)</code> (in-place).</li>
<li>Stable.</li>
<li>Rarely used in practice — mainly for teaching and very small <code>n</code>.</li>
</ul>
<hr />

<h3>1.4. Selection Sort</h3>
<p>Idea: on each step find the minimum in the unsorted part and place it at the current position.</p>
<pre><code class="language-java">public static void selectionSort(int[] a) {
    int n = a.length;
    for (int i = 0; i &lt; n - 1; i++) {
        int minIdx = i;
        for (int j = i + 1; j &lt; n; j++) {
            if (a[j] &lt; a[minIdx]) {
                minIdx = j;
            }
        }
        int tmp = a[i];
        a[i] = a[minIdx];
        a[minIdx] = tmp;
    }
}
</code></pre>
<ul>
<li>Complexity: always <code>O(n²)</code> — the number of comparisons does not depend on the input order.</li>
<li>Memory: <code>O(1)</code>.</li>
<li>Usually <strong>unstable</strong> (a swap can break the order of equal elements).</li>
<li>Few swaps (<code>O(n)</code>) but many comparisons — rarely useful in real code.</li>
</ul>
<hr />

<h3>1.5. Insertion Sort</h3>
<p>Idea: take the next element and insert it into the already sorted left part so that order is preserved. Similar to sorting cards in a hand.</p>
<pre><code class="language-java">public static void insertionSort(int[] a) {
    for (int i = 1; i &lt; a.length; i++) {
        int key = a[i];
        int j = i - 1;
        while (j &gt;= 0 &amp;&amp; a[j] &gt; key) {
            a[j + 1] = a[j];
            j--;
        }
        a[j + 1] = key;
    }
}
</code></pre>
<ul>
<li>Complexity: <code>O(n²)</code> average/worst; <code>O(n)</code> on nearly sorted data.</li>
<li>Memory: <code>O(1)</code>.</li>
<li>Stable and adaptive.</li>
<li>Works well on small arrays — often used as a base inside more complex algorithms (e.g. TimSort for short runs).</li>
</ul>
<hr />

<h3>1.6. Merge Sort</h3>
<p>A classic example of <strong>divide and conquer</strong>:</p>
<ol>
<li>split the array in half;</li>
<li>recursively sort each half;</li>
<li>merge the two sorted halves into one array.</li>
</ol>
<pre><code class="language-java">public static void mergeSort(int[] a) {
    if (a.length &lt; 2) return;
    int mid = a.length / 2;
    int[] left = Arrays.copyOfRange(a, 0, mid);
    int[] right = Arrays.copyOfRange(a, mid, a.length);
    mergeSort(left);
    mergeSort(right);
    merge(a, left, right);
}

private static void merge(int[] a, int[] left, int[] right) {
    int i = 0, j = 0, k = 0;
    while (i &lt; left.length &amp;&amp; j &lt; right.length) {
        if (left[i] &lt;= right[j]) a[k++] = left[i++];
        else a[k++] = right[j++];
    }
    while (i &lt; left.length) a[k++] = left[i++];
    while (j &lt; right.length) a[k++] = right[j++];
}
</code></pre>
<ul>
<li>Complexity: always <code>O(n log n)</code> — predictable even in the worst case.</li>
<li>Memory: <code>O(n)</code> for auxiliary arrays.</li>
<li>Stable.</li>
<li>Suitable for large data and external sorting (when data does not fit in memory).</li>
</ul>
<hr />

<h3>1.7. Quick Sort</h3>
<p>Idea: choose a pivot, partition into “less than pivot” and “greater than pivot”, recursively sort the parts.</p>
<pre><code class="language-java">public static void quickSort(int[] a, int low, int high) {
    if (low &gt;= high) return;
    int p = partition(a, low, high);
    quickSort(a, low, p - 1);
    quickSort(a, p + 1, high);
}

private static int partition(int[] a, int low, int high) {
    int pivot = a[high];
    int i = low;
    for (int j = low; j &lt; high; j++) {
        if (a[j] &lt; pivot) {
            int tmp = a[i];
            a[i] = a[j];
            a[j] = tmp;
            i++;
        }
    }
    int tmp = a[i];
    a[i] = a[high];
    a[high] = tmp;
    return i;
}
</code></pre>
<ul>
<li>Complexity: average <code>O(n log n)</code>; worst <code>O(n²)</code> (e.g. already sorted input + bad pivot choice).</li>
<li>Memory: usually <code>O(log n)</code> for the recursion stack (in-place for data).</li>
<li>Classic implementation is often <strong>unstable</strong>.</li>
<li>Very fast in practice due to cache locality; JDK historically used QuickSort / Dual-Pivot QuickSort variants for primitives.</li>
</ul>
<hr />

<h3>1.8. Algorithm comparison</h3>
<table>
<thead>
<tr>
<th>Algorithm</th>
<th>Average</th>
<th>Worst</th>
<th>Memory</th>
<th>Stable</th>
</tr>
</thead>
<tbody>
<tr>
<td>Bubble Sort</td>
<td><code>O(n²)</code></td>
<td><code>O(n²)</code></td>
<td><code>O(1)</code></td>
<td>yes</td>
</tr>
<tr>
<td>Selection Sort</td>
<td><code>O(n²)</code></td>
<td><code>O(n²)</code></td>
<td><code>O(1)</code></td>
<td>usually no</td>
</tr>
<tr>
<td>Insertion Sort</td>
<td><code>O(n²)</code></td>
<td><code>O(n²)</code></td>
<td><code>O(1)</code></td>
<td>yes</td>
</tr>
<tr>
<td>Merge Sort</td>
<td><code>O(n log n)</code></td>
<td><code>O(n log n)</code></td>
<td><code>O(n)</code></td>
<td>yes</td>
</tr>
<tr>
<td>Quick Sort</td>
<td><code>O(n log n)</code></td>
<td><code>O(n²)</code></td>
<td><code>O(log n)</code></td>
<td>usually no</td>
</tr>
</tbody>
</table>
<p><strong>Practical rule:</strong></p>
<ul>
<li>for learning — understand all five;</li>
<li>in production — almost always use the library sort (<code>Arrays.sort</code> / <code>List.sort</code>), do not write your own.</li>
</ul>
<hr />

<h3>1.9. Sorting in Java: <code>Arrays.sort</code> and <code>Collections.sort</code></h3>
<pre><code class="language-java">int[] nums = {5, 1, 4, 2};
Arrays.sort(nums); // [1, 2, 4, 5]

List&lt;String&gt; names = new ArrayList&lt;&gt;(List.of("Bob", "Anna", "Carl"));
names.sort(String::compareToIgnoreCase);

// custom comparator
names.sort(Comparator.comparingInt(String::length));
</code></pre>
<p>Key JDK points:</p>
<ul>
<li>for primitives (<code>int[]</code>, <code>long[]</code>…) a highly optimized algorithm is used (in modern JDKs — Dual-Pivot QuickSort / variants);</li>
<li>for objects — usually <strong>TimSort</strong> (hybrid of Merge Sort + Insertion Sort), which is stable;</li>
<li>therefore <code>Arrays.sort(Object[])</code> preserves the order of equal elements, while a “naive” QuickSort does not.</li>
</ul>
<hr />

<h3>1.10. Advanced level: for Middle/Senior developers</h3>
<p><strong>1. Why a “naive” QuickSort is dangerous in the worst case</strong></p>
<p>If the pivot is always an endpoint and the input is already sorted, the partition becomes maximally unbalanced: one part empty, the other of size <code>n-1</code>. Then recursion gives <code>O(n²)</code> and stack depth <code>O(n)</code> — risk of <code>StackOverflowError</code> on large arrays. Defenses: random pivot, median-of-three, dual-pivot, recursion-depth limit with fallback to heap sort (introsort).</p>
<p><strong>2. TimSort — why it was chosen for objects in the JDK</strong></p>
<p>TimSort is designed for real data: they often contain already sorted runs. The algorithm finds those runs and merges them, and finishes short pieces with insertion sort. Hence:</p>
<ul>
<li>stability (critical for multi-key sorting: first by name, then by age);</li>
<li>excellent adaptivity on partially ordered data;</li>
<li>guaranteed <code>O(n log n)</code> in the worst case.</li>
</ul>
<p><strong>3. Stability and multi-key sorting</strong></p>
<pre><code class="language-java">// First by age, then by name — works correctly
// only if the second sort is stable (or if you sort with one comparator)
people.sort(Comparator.comparingInt(Person::age));
people.sort(Comparator.comparing(Person::name)); // needs stability

// Safer — one comparator:
people.sort(Comparator.comparing(Person::name)
        .thenComparingInt(Person::age));
</code></pre>
<p><strong>4. Cost of comparisons vs assignments</strong></p>
<p>Selection Sort does few swaps but many comparisons. For large objects (or expensive comparators) minimizing comparisons matters more. Insertion/Merge behave better on nearly sorted data. In micro-benchmarks this often matters more than “pretty” Big O without constants.</p>
<p><strong>5. Parallel sort in Java</strong></p>
<pre><code class="language-java">Arrays.parallelSort(largeArray);
</code></pre>
<p><code>Arrays.parallelSort</code> uses Fork/Join and helps on large arrays and multi-core CPUs. On small data, parallelism overhead can make it slower than plain <code>Arrays.sort</code>.</p>
<p><strong>6. When you cannot simply call <code>sort</code></strong></p>
<ul>
<li>online order is needed (data arrives as a stream) — then a heap / priority queue;</li>
<li>data does not fit in RAM — external sorting (external merge sort);</li>
<li>partial order (top-K) — heap select is often enough, not a full sort.</li>
</ul>
<hr />

<h3>1.11. Key terms</h3>
<table>
<thead>
<tr>
<th>Term</th>
<th>Meaning</th>
</tr>
</thead>
<tbody>
<tr>
<td>In-place</td>
<td>Algorithm uses constant or logarithmic extra memory</td>
</tr>
<tr>
<td>Stability</td>
<td>Preserving relative order of equal elements</td>
</tr>
<tr>
<td>Pivot</td>
<td>Pivot element in Quick Sort</td>
</tr>
<tr>
<td>Divide and Conquer</td>
<td>Strategy “split → solve → combine”</td>
</tr>
<tr>
<td>TimSort</td>
<td>Hybrid stable algorithm used for objects in the JDK</td>
</tr>
<tr>
<td>Big O</td>
<td>Asymptotic estimate of operation growth</td>
</tr>
</tbody>
</table>
<hr />

<h3>1.12. Short summary</h3>
<ul>
<li>Sorting orders data and is a foundation for search and many other algorithms.</li>
<li>Bubble / Selection / Insertion — <code>O(n²)</code>, useful for understanding; Insertion is good on small and nearly sorted arrays.</li>
<li>Merge Sort — stable <code>O(n log n)</code> with extra memory <code>O(n)</code>.</li>
<li>Quick Sort — average <code>O(n log n)</code>, but you must be able to explain the <code>O(n²)</code> worst case.</li>
<li>In Java use <code>Arrays.sort</code> / <code>List.sort</code> in practice; for objects TimSort stability matters.</li>
<li>At Senior level: dual-pivot / TimSort, multi-key stability, parallelSort, top-K and external sorting.</li>
</ul>

      <div class="next-topic">
        <em>Next topic:</em> <strong>Searching Algorithms</strong> — linear and binary search, when to use each, and how this relates to sorted data.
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
      <h2>Տեսակավորման ալգորիթմներ<br><span style="font-size:20px; font-weight:400; color:var(--ink-soft);">Sorting Algorithms</span></h2>

<h3>1.1. Ի՞նչ է տեսակավորումը</h3>
<p><strong>Տեսակավորումը</strong> հավաքածուի (զանգված, ցուցակ) տարրերի վերադասավորումն է որոշակի կարգով՝ աճման, նվազման կամ կամայական համեմատիչով։</p>
<p>Տեսակավորումը ծրագրավորման հիմնական գործողություններից է։ Այն անհրաժեշտ է՝</p>
<ul>
<li>արագ որոնման համար (երկուական որոնումը աշխատում է միայն տեսակավորված տվյալների վրա);</li>
<li>հարմար ցուցադրման համար (ապրանքների ցուցակներ, լոգեր, վարկանիշներ);</li>
<li>այլ ալգորիթմների համար տվյալների պատրաստման (միաձուլում, խմբավորում, կրկնօրինակների հեռացում)։</li>
</ul>
<p>Կարևոր է տարբերակել երկու մակարդակ՝</p>
<ul>
<li><strong>տեսակավորման ալգորիթմ</strong> — տրամաբանությունը, թե ինչպես ենք կարգավորում տարրերը;</li>
<li><strong>գրադարանի API</strong> — օրինակ՝ Java-ում <code>Arrays.sort()</code> / <code>Collections.sort()</code>, որտեղ կոնկրետ ալգորիթմն արդեն ընտրված է JDK-ի հեղինակների կողմից։</li>
</ul>
<hr />

<h3>1.2. Ինչպես գնահատել տեսակավորման ալգորիթմը</h3>
<p>Նախքան կոնկրետ ալգորիթմները՝ համեմատման չափանիշները՝</p>
<table>
<thead>
<tr>
<th>Չափանիշ</th>
<th>Իմաստը</th>
</tr>
</thead>
<tbody>
<tr>
<td><strong>Ժամանակային բարդություն</strong></td>
<td>Քանի գործողություն է պետք լավագույն / միջին / վատագույն դեպքում (Big O)</td>
</tr>
<tr>
<td><strong>Հիշողություն</strong></td>
<td>Արդյոք պետք է լրացուցիչ հիշողություն սկզբնական զանգվածից բացի (in-place թե ոչ)</td>
</tr>
<tr>
<td><strong>Կայունություն (stability)</strong></td>
<td>Պահպանվո՞ւմ է հավասար տարրերի հարաբերական կարգը</td>
</tr>
<tr>
<td><strong>Ադապտիվություն</strong></td>
<td>Արագանո՞ւմ է արդեն գրեթե տեսակավորված տվյալների վրա</td>
</tr>
</tbody>
</table>
<p><strong>Կայունության օրինակ.</strong> Գրառումներ <code>(անուն, տարիք)</code>՝ <code>Anna 20</code>, <code>Bob 20</code>։ Եթե տեսակավորում ենք միայն տարիքով, կայուն ալգորիթմը կպահի Աննային Բոբից առաջ, եթե այդպես էր սկզբում։ Անկայունը կարող է փոխել տեղերը։</p>
<hr />

<h3>1.3. Bubble Sort (պղպջակային տեսակավորում)</h3>
<p>Գաղափար՝ բազմիցս անցնել զանգվածով և փոխել հարևան տարրերը, եթե սխալ կարգով են։ «Ծանր» տարրերը «բարձրանում» են դեպի վերջ։</p>
<pre><code class="language-java">public static void bubbleSort(int[] a) {
    int n = a.length;
    for (int i = 0; i &lt; n - 1; i++) {
        boolean swapped = false;
        for (int j = 0; j &lt; n - 1 - i; j++) {
            if (a[j] &gt; a[j + 1]) {
                int tmp = a[j];
                a[j] = a[j + 1];
                a[j + 1] = tmp;
                swapped = true;
            }
        }
        if (!swapped) break; // արդեն տեսակավորված է
    }
}
</code></pre>
<ul>
<li>Բարդություն՝ <code>O(n²)</code> միջին և վատագույնում; <code>swapped</code> դրոշակով՝ <code>O(n)</code> լավագույնում։</li>
<li>Հիշողություն՝ <code>O(1)</code> (in-place)։</li>
<li>Կայուն։</li>
<li>Գործնականում գրեթե չի օգտագործվում — հիմնականում ուսուցման համար։</li>
</ul>
<hr />

<h3>1.4. Selection Sort (ընտրությամբ տեսակավորում)</h3>
<p>Գաղափար՝ յուրաքանչյուր քայլում գտնել նվազագույնը չտեսակավորված մասում և դնել ընթացիկ դիրքում։</p>
<pre><code class="language-java">public static void selectionSort(int[] a) {
    int n = a.length;
    for (int i = 0; i &lt; n - 1; i++) {
        int minIdx = i;
        for (int j = i + 1; j &lt; n; j++) {
            if (a[j] &lt; a[minIdx]) {
                minIdx = j;
            }
        }
        int tmp = a[i];
        a[i] = a[minIdx];
        a[minIdx] = tmp;
    }
}
</code></pre>
<ul>
<li>Բարդություն՝ միշտ <code>O(n²)</code>։</li>
<li>Հիշողություն՝ <code>O(1)</code>։</li>
<li>Սովորաբար <strong>անկայուն</strong>։</li>
<li>Քիչ փոխանակումներ (<code>O(n)</code>), բայց շատ համեմատություններ։</li>
</ul>
<hr />

<h3>1.5. Insertion Sort (տեղադրմամբ տեսակավորում)</h3>
<p>Գաղափար՝ վերցնել հերթական տարրը և տեղադրել արդեն տեսակավորված ձախ մասում։ Նման է ձեռքի խաղաքարտերի տեսակավորմանը։</p>
<pre><code class="language-java">public static void insertionSort(int[] a) {
    for (int i = 1; i &lt; a.length; i++) {
        int key = a[i];
        int j = i - 1;
        while (j &gt;= 0 &amp;&amp; a[j] &gt; key) {
            a[j + 1] = a[j];
            j--;
        }
        a[j + 1] = key;
    }
}
</code></pre>
<ul>
<li>Բարդություն՝ <code>O(n²)</code> միջին/վատագույնում; <code>O(n)</code> գրեթե տեսակավորված տվյալների վրա։</li>
<li>Հիշողություն՝ <code>O(1)</code>։</li>
<li>Կայուն և ադապտիվ։</li>
<li>Լավ է փոքր զանգվածների վրա — հաճախ օգտագործվում է TimSort-ի ներսում։</li>
</ul>
<hr />

<h3>1.6. Merge Sort (միաձուլմամբ տեսակավորում)</h3>
<p><strong>Divide and conquer</strong> ռազմավարության դասական օրինակ՝</p>
<ol>
<li>բաժանել զանգվածը կիսով;</li>
<li>ռեկուրսիվ տեսակավորել կեսերը;</li>
<li>միաձուլել երկու տեսակավորված կեսերը։</li>
</ol>
<pre><code class="language-java">public static void mergeSort(int[] a) {
    if (a.length &lt; 2) return;
    int mid = a.length / 2;
    int[] left = Arrays.copyOfRange(a, 0, mid);
    int[] right = Arrays.copyOfRange(a, mid, a.length);
    mergeSort(left);
    mergeSort(right);
    merge(a, left, right);
}

private static void merge(int[] a, int[] left, int[] right) {
    int i = 0, j = 0, k = 0;
    while (i &lt; left.length &amp;&amp; j &lt; right.length) {
        if (left[i] &lt;= right[j]) a[k++] = left[i++];
        else a[k++] = right[j++];
    }
    while (i &lt; left.length) a[k++] = left[i++];
    while (j &lt; right.length) a[k++] = right[j++];
}
</code></pre>
<ul>
<li>Բարդություն՝ միշտ <code>O(n log n)</code>։</li>
<li>Հիշողություն՝ <code>O(n)</code>։</li>
<li>Կայուն։</li>
<li>Հարմար է մեծ տվյալների և արտաքին տեսակավորման համար։</li>
</ul>
<hr />

<h3>1.7. Quick Sort (արագ տեսակավորում)</h3>
<p>Գաղափար՝ ընտրել հենակետային տարր (<strong>pivot</strong>), բաժանել «փոքր pivot-ից» և «մեծ pivot-ից», ռեկուրսիվ տեսակավորել մասերը։</p>
<pre><code class="language-java">public static void quickSort(int[] a, int low, int high) {
    if (low &gt;= high) return;
    int p = partition(a, low, high);
    quickSort(a, low, p - 1);
    quickSort(a, p + 1, high);
}

private static int partition(int[] a, int low, int high) {
    int pivot = a[high];
    int i = low;
    for (int j = low; j &lt; high; j++) {
        if (a[j] &lt; pivot) {
            int tmp = a[i];
            a[i] = a[j];
            a[j] = tmp;
            i++;
        }
    }
    int tmp = a[i];
    a[i] = a[high];
    a[high] = tmp;
    return i;
}
</code></pre>
<ul>
<li>Բարդություն՝ միջինում <code>O(n log n)</code>; վատագույնում <code>O(n²)</code>։</li>
<li>Հիշողություն՝ սովորաբար <code>O(log n)</code> ռեկուրսիայի ստեկի համար։</li>
<li>Դասական իրականացումը հաճախ <strong>անկայուն</strong> է։</li>
<li>Գործնականում շատ արագ է cache locality-ի շնորհիվ; JDK-ում պրիմիտիվների համար օգտագործվել են QuickSort / Dual-Pivot տարբերակներ։</li>
</ul>
<hr />

<h3>1.8. Ալգորիթմների համեմատություն</h3>
<table>
<thead>
<tr>
<th>Ալգորիթմ</th>
<th>Միջին</th>
<th>Վատագույն</th>
<th>Հիշողություն</th>
<th>Կայուն</th>
</tr>
</thead>
<tbody>
<tr>
<td>Bubble Sort</td>
<td><code>O(n²)</code></td>
<td><code>O(n²)</code></td>
<td><code>O(1)</code></td>
<td>այո</td>
</tr>
<tr>
<td>Selection Sort</td>
<td><code>O(n²)</code></td>
<td><code>O(n²)</code></td>
<td><code>O(1)</code></td>
<td>սովորաբար ոչ</td>
</tr>
<tr>
<td>Insertion Sort</td>
<td><code>O(n²)</code></td>
<td><code>O(n²)</code></td>
<td><code>O(1)</code></td>
<td>այո</td>
</tr>
<tr>
<td>Merge Sort</td>
<td><code>O(n log n)</code></td>
<td><code>O(n log n)</code></td>
<td><code>O(n)</code></td>
<td>այո</td>
</tr>
<tr>
<td>Quick Sort</td>
<td><code>O(n log n)</code></td>
<td><code>O(n²)</code></td>
<td><code>O(log n)</code></td>
<td>սովորաբար ոչ</td>
</tr>
</tbody>
</table>
<p><strong>Գործնական կանոն՝</strong></p>
<ul>
<li>ուսուցման համար — հասկանալ բոլոր հինգը;</li>
<li>արտադրությունում — գրեթե միշտ օգտագործել գրադարանային տեսակավորում (<code>Arrays.sort</code> / <code>List.sort</code>)։</li>
</ul>
<hr />

<h3>1.9. Տեսակավորումը Java-ում՝ <code>Arrays.sort</code> և <code>Collections.sort</code></h3>
<pre><code class="language-java">int[] nums = {5, 1, 4, 2};
Arrays.sort(nums); // [1, 2, 4, 5]

List&lt;String&gt; names = new ArrayList&lt;&gt;(List.of("Bob", "Anna", "Carl"));
names.sort(String::compareToIgnoreCase);

names.sort(Comparator.comparingInt(String::length));
</code></pre>
<p>JDK-ի կարևոր կետեր՝</p>
<ul>
<li>պրիմիտիվների համար՝ բարձր օպտիմիզացված ալգորիթմ (ժամանակակից JDK-ում Dual-Pivot QuickSort / տարբերակներ);</li>
<li>օբյեկտների համար՝ սովորաբար <strong>TimSort</strong> (Merge + Insertion հիբրիդ), կայուն;</li>
<li>այդ պատճառով <code>Arrays.sort(Object[])</code>-ը պահում է հավասար տարրերի կարգը, իսկ «նաիվ» QuickSort-ը՝ ոչ։</li>
</ul>
<hr />

<h3>1.10. Խորացված մակարդակ՝ Middle/Senior մշակողների համար</h3>
<p><strong>1. Ինչու է «նաիվ» QuickSort-ը վտանգավոր վատագույն դեպքում</strong></p>
<p>Եթե pivot-ը միշտ ծայրային տարր է, իսկ մուտքն արդեն տեսակավորված է, բաժանումը դառնում է առավելագույնս անհավասարակշիռ։ Ռեկուրսիան տալիս է <code>O(n²)</code> և ստեկի խորություն <code>O(n)</code> — մեծ զանգվածների վրա <code>StackOverflowError</code>-ի ռիսկ։ Պաշտպանություններ՝ պատահական pivot, median-of-three, dual-pivot, ռեկուրսիայի խորության սահմանափակում heap sort-ով (introsort)։</p>
<p><strong>2. TimSort — ինչու է ընտրվել օբյեկտների համար JDK-ում</strong></p>
<p>TimSort-ը հաշվարկված է իրական տվյալների համար՝ հաճախ կան արդեն տեսակավորված հատվածներ (runs)։ Ալգորիթմը գտնում է դրանք և միաձուլում է, իսկ կարճ հատվածները լրացնում է insertion-ով։ Այստեղից՝</p>
<ul>
<li>կայունություն (կարևոր է բազմաբանալի տեսակավորման համար);</li>
<li>լավ ադապտիվություն մասամբ կարգավորված տվյալների վրա;</li>
<li><code>O(n log n)</code> երաշխիք վատագույն դեպքում։</li>
</ul>
<p><strong>3. Կայունություն և բազմաբանալի տեսակավորում</strong></p>
<pre><code class="language-java">people.sort(Comparator.comparingInt(Person::age));
people.sort(Comparator.comparing(Person::name)); // պետք է stability

// Ավելի հուսալի՝ մեկ համեմատիչ՝
people.sort(Comparator.comparing(Person::name)
        .thenComparingInt(Person::age));
</code></pre>
<p><strong>4. Համեմատությունների և վերագրումների արժեքը</strong></p>
<p>Selection Sort-ը քիչ փոխանակումներ է անում, բայց շատ համեմատություններ։ Մեծ օբյեկտների (կամ թանկ համեմատիչների) դեպքում կարևոր է նվազեցնել հենց համեմատությունները։ Insertion/Merge-ը ավելի լավ են գրեթե տեսակավորված տվյալների վրա։</p>
<p><strong>5. Parallel sort Java-ում</strong></p>
<pre><code class="language-java">Arrays.parallelSort(largeArray);
</code></pre>
<p><code>Arrays.parallelSort</code>-ը օգտագործում է Fork/Join և օգտակար է մեծ զանգվածների ու բազմամիջուկային CPU-ի վրա։ Փոքր տվյալների վրա կարող է ավելի դանդաղ լինել, քան սովորական <code>Arrays.sort</code>-ը։</p>
<p><strong>6. Երբ չի կարելի պարզապես կանչել <code>sort</code></strong></p>
<ul>
<li>պետք է առցանց կարգ (տվյալները գալիս են հոսքով) — heap / priority queue;</li>
<li>տվյալները չեն տեղավորվում RAM-ում — արտաքին տեսակավորում;</li>
<li>մասնակի կարգ (top-K) — հաճախ բավարար է heap select-ը։</li>
</ul>
<hr />

<h3>1.11. Հիմնական տերմիններ</h3>
<table>
<thead>
<tr>
<th>Տերմին</th>
<th>Իմաստը</th>
</tr>
</thead>
<tbody>
<tr>
<td>In-place</td>
<td>Ալգորիթմը օգտագործում է հաստատուն կամ լոգարիթմական լրացուցիչ հիշողություն</td>
</tr>
<tr>
<td>Stability</td>
<td>Հավասար տարրերի հարաբերական կարգի պահպանում</td>
</tr>
<tr>
<td>Pivot</td>
<td>Հենակետային տարր Quick Sort-ում</td>
</tr>
<tr>
<td>Divide and Conquer</td>
<td>«բաժանիր → լուծիր → միավորիր» ռազմավարություն</td>
</tr>
<tr>
<td>TimSort</td>
<td>Հիբրիդ կայուն ալգորիթմ օբյեկտների համար JDK-ում</td>
</tr>
<tr>
<td>Big O</td>
<td>Գործողությունների աճի ասիմպտոտիկ գնահատական</td>
</tr>
</tbody>
</table>
<hr />

<h3>1.12. Կարճ ամփոփում</h3>
<ul>
<li>Տեսակավորումը կարգավորում է տվյալները և հիմք է որոնման ու շատ այլ ալգորիթմների համար։</li>
<li>Bubble / Selection / Insertion — <code>O(n²)</code>, օգտակար են հասկանալու համար; Insertion-ը լավ է փոքր և գրեթե տեսակավորված զանգվածների վրա։</li>
<li>Merge Sort — կայուն <code>O(n log n)</code>՝ <code>O(n)</code> լրացուցիչ հիշողությամբ։</li>
<li>Quick Sort — միջինում <code>O(n log n)</code>, բայց պետք է կարողանալ բացատրել <code>O(n²)</code> վատագույն դեպքը։</li>
<li>Java-ում գործնականում օգտագործեք <code>Arrays.sort</code> / <code>List.sort</code>; օբյեկտների համար կարևոր է TimSort-ի կայունությունը։</li>
<li>Senior մակարդակում՝ dual-pivot / TimSort, բազմաբանալի կայունություն, parallelSort, top-K և արտաքին տեսակավորում։</li>
</ul>

      <div class="next-topic">
        <em>Հաջորդ թեմա՝</em> <strong>Searching Algorithms</strong> — գծային և երկուական որոնում, երբ որն օգտագործել և ինչպես է դա կապված տեսակավորված տվյալների հետ։
      </div>
    </div>
  </div>

'''

def write_lang(lang: str, body: str, title_lang: str, out_name: str):
    html = head.replace('lang="ru"', f'lang="{title_lang}"', 1) + "\n" + body + "\n" + script
    out = BASE / lang / out_name
    out.write_text(html, encoding="utf-8")
    print("Wrote", lang, out_name)

write_lang("EN", EN_BODY, "en", "01_sorting_algorithms_EN.html")
write_lang("AM", AM_BODY, "hy", "01_sorting_algorithms_AM.html")

# Fix RU switcher too
ru_path = BASE / "RU" / "01_sorting_algorithms.html"
ru = ru_path.read_text(encoding="utf-8")
ru = ru.replace(
    "        if (targetLang !== 'RU') return; // EN/AM пока нет\n        ",
    "        ",
)
ru = ru.replace('data-lang="EN" title="Скоро"', 'data-lang="EN"')
ru = ru.replace('data-lang="AM" title="Скоро"', 'data-lang="AM"')
ru_path.write_text(ru, encoding="utf-8")
print("Updated RU lang switcher")
