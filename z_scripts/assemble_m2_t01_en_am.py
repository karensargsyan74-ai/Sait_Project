# -*- coding: utf-8 -*-
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RU = ROOT / "Tasks" / "002 Algorithms & Data Structure" / "RU" / "01_sorting_algorithms_tasks.html"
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
    h = h.replace("Задания — Алгоритмы сортировки", title)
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
      <h2>Sorting Algorithms<br><span style="font-size:20px;font-weight:400;color:var(--ink-soft);">Алгоритмы сортировки</span></h2>

      <h3>Questions</h3>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Question 1</div>
            <p class="task-text">Explain in your own words three ideas used when comparing sorting algorithms:</p>
            <ul>
              <li><strong>comparison</strong>;</li>
              <li><strong>swap</strong>;</li>
              <li><strong>stability</strong>.</li>
            </ul>
            <p class="task-text" style="margin-top:8px;">Give a short example where stability matters.</p>
          </div>
          <span class="task-badge badge-theory">Question</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans1">Show answer</button>
        <div id="ans1" class="answer" role="region" aria-label="Answer to question 1">
          <strong>Answer:</strong>
          <ul>
            <li><strong>Comparison</strong> — asking which of two elements is greater / smaller (or equal).</li>
            <li><strong>Swap</strong> — exchanging two elements in the array.</li>
            <li><strong>Stability</strong> — if two elements are equal by the sort key, their relative order after sorting stays the same as before.</li>
          </ul>
          <p style="margin-top:10px;"><strong>Example:</strong> sort people by age: first <code>(Anna, 20)</code>, then <code>(Boris, 20)</code>. A stable sort keeps Anna before Boris. An unstable sort may swap them.</p>
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Question 2</div>
            <p class="task-text">Why is Bubble Sort <code>O(n²)</code> on average? Why can a nearly sorted array with a “swap flag” optimization run much faster?</p>
          </div>
          <span class="task-badge badge-theory">Question</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans2">Show answer</button>
        <div id="ans2" class="answer" role="region" aria-label="Answer to question 2">
          <strong>Answer:</strong> The outer loop does up to <code>n</code> passes; the inner loop does up to <code>n</code> neighbour comparisons → about <code>n · n = O(n²)</code> comparisons in the worst and average cases.
          <p style="margin-top:10px;">With a flag: if a pass makes no swaps, the array is already sorted and the algorithm stops. On nearly sorted data, often 1–2 passes are enough → closer to <code>O(n)</code> in the best case.</p>
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Question 3</div>
            <p class="task-text">Compare Merge Sort and Quick Sort on two points:</p>
            <ol>
              <li>time guarantees in the worst case;</li>
              <li>extra memory.</li>
            </ol>
          </div>
          <span class="task-badge badge-theory">Question</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans3">Show answer</button>
        <div id="ans3" class="answer" role="region" aria-label="Answer to question 3">
          <strong>Answer:</strong>
          <ul>
            <li><strong>Merge Sort:</strong> always <code>O(n log n)</code> (including the worst case). Needs about <code>O(n)</code> extra memory for merging.</li>
            <li><strong>Quick Sort:</strong> average <code>O(n log n)</code>, worst case (bad pivot) <code>O(n²)</code>. A classic in-place version uses about <code>O(log n)</code> stack on average (up to <code>O(n)</code> in the worst case), without a large merge buffer.</li>
          </ul>
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Question 4</div>
            <p class="task-text">When can Insertion Sort be better in practice than Merge Sort, even though Merge has better asymptotics?</p>
          </div>
          <span class="task-badge badge-theory">Question</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans4">Show answer</button>
        <div id="ans4" class="answer" role="region" aria-label="Answer to question 4">
          <strong>Answer:</strong> On <strong>small</strong> arrays (tens of elements) and on <strong>nearly sorted</strong> data. Insertion has low overhead, good cache locality, and a best case near <code>O(n)</code>. Merge always splits and merges — constants are higher. That is why libraries often switch to insertion on short runs inside larger sorts.
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Question 5</div>
            <p class="task-text">In Java you call <code>Arrays.sort</code> for <code>int[]</code> and separately for <code>Integer[]</code> (or <code>List&lt;Integer&gt;</code> via <code>list.sort</code>). What is the key “under the hood” difference (at the idea level from the lesson)?</p>
          </div>
          <span class="task-badge badge-theory">Question</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans5">Show answer</button>
        <div id="ans5" class="answer" role="region" aria-label="Answer to question 5">
          <strong>Answer:</strong> For primitive <code>int[]</code> the JDK uses fast specialized algorithms (including dual-pivot QuickSort / primitive variants) — stability is not required for identical primitives in the same way as for objects.
          <p style="margin-top:10px;">For objects (<code>Integer[]</code>, collections) it usually uses <strong>TimSort</strong> — a stable sort — because equal keys may still differ in other fields, and order matters.</p>
        </div>
      </div>

      <h3>Practice — write the code</h3>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Task 1</div>
            <p class="task-text">Write a method <code>void bubbleSort(int[] a)</code> that sorts the array ascending with bubble sort. Add a swap-flag optimization: if a pass makes no swaps — stop early.</p>
            <p class="task-text">Test on <code>{5, 1, 4, 2, 8}</code>.</p>
          </div>
          <span class="task-badge badge-practice">Practice</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans6">Show answer</button>
        <div id="ans6" class="answer" role="region" aria-label="Answer to task 1">
          <strong>Sample solution:</strong>
<pre><code class="language-java">static void bubbleSort(int[] a) {
    for (int i = 0; i &lt; a.length - 1; i++) {
        boolean swapped = false;
        for (int j = 0; j &lt; a.length - 1 - i; j++) {
            if (a[j] &gt; a[j + 1]) {
                int t = a[j];
                a[j] = a[j + 1];
                a[j + 1] = t;
                swapped = true;
            }
        }
        if (!swapped) break;
    }
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Task 2</div>
            <p class="task-text">Write <code>void selectionSort(int[] a)</code>. On each step find the minimum in the unsorted part and swap it with the current position.</p>
          </div>
          <span class="task-badge badge-practice">Practice</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans7">Show answer</button>
        <div id="ans7" class="answer" role="region" aria-label="Answer to task 2">
          <strong>Sample solution:</strong>
<pre><code class="language-java">static void selectionSort(int[] a) {
    for (int i = 0; i &lt; a.length - 1; i++) {
        int minIdx = i;
        for (int j = i + 1; j &lt; a.length; j++) {
            if (a[j] &lt; a[minIdx]) minIdx = j;
        }
        int t = a[i];
        a[i] = a[minIdx];
        a[minIdx] = t;
    }
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Task 3</div>
            <p class="task-text">Write <code>void insertionSort(int[] a)</code> — insertion sort ascending.</p>
          </div>
          <span class="task-badge badge-practice">Practice</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans8">Show answer</button>
        <div id="ans8" class="answer" role="region" aria-label="Answer to task 3">
          <strong>Sample solution:</strong>
<pre><code class="language-java">static void insertionSort(int[] a) {
    for (int i = 1; i &lt; a.length; i++) {
        int key = a[i];
        int j = i - 1;
        while (j &gt;= 0 &amp;&amp; a[j] &gt; key) {
            a[j + 1] = a[j];
            j--;
        }
        a[j + 1] = key;
    }
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Task 4</div>
            <p class="task-text">Implement <strong>Merge Sort</strong>: <code>void mergeSort(int[] a)</code> and a helper <code>void merge(...)</code> (or an equivalent recursive scheme). Sort <code>{38, 27, 43, 3, 9, 82, 10}</code>.</p>
          </div>
          <span class="task-badge badge-practice">Practice</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans9">Show answer</button>
        <div id="ans9" class="answer" role="region" aria-label="Answer to task 4">
          <strong>Sample solution:</strong>
<pre><code class="language-java">static void mergeSort(int[] a) {
    if (a.length &lt; 2) return;
    int mid = a.length / 2;
    int[] left = Arrays.copyOfRange(a, 0, mid);
    int[] right = Arrays.copyOfRange(a, mid, a.length);
    mergeSort(left);
    mergeSort(right);
    merge(a, left, right);
}

static void merge(int[] a, int[] left, int[] right) {
    int i = 0, j = 0, k = 0;
    while (i &lt; left.length &amp;&amp; j &lt; right.length) {
        if (left[i] &lt;= right[j]) a[k++] = left[i++];
        else a[k++] = right[j++];
    }
    while (i &lt; left.length) a[k++] = left[i++];
    while (j &lt; right.length) a[k++] = right[j++];
}</code></pre>
          <p style="margin-top:10px;">You need <code>import java.util.Arrays;</code> (for <code>copyOfRange</code>).</p>
        </div>
      </div>

      <h3>Invent an algorithm and write the code</h3>

      <div class="task task-algo">
        <div class="task-header">
          <div>
            <div class="task-num">Task 5</div>
            <p class="task-text"><strong>Problem:</strong> given an array of integers. Sort <em>only the even</em> elements ascending. Odd elements must stay in their positions.</p>
            <p class="task-text">Example: <code>{5, 8, 3, 2, 9, 4}</code> → <code>{5, 2, 3, 4, 9, 8}</code> (evens <code>8,2,4</code> become <code>2,4,8</code>, odds stay).</p>
            <p class="task-text">Invent an algorithm (you may reuse any known sort) and write <code>void sortEvensOnly(int[] a)</code>.</p>
          </div>
          <span class="task-badge badge-algo">Algorithm</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans10">Show answer</button>
        <div id="ans10" class="answer" role="region" aria-label="Answer to task 5">
          <p><strong>Idea:</strong> collect all evens into a list/array → sort → write them back only into positions that were even.</p>
<pre><code class="language-java">static void sortEvensOnly(int[] a) {
    List&lt;Integer&gt; evens = new ArrayList&lt;&gt;();
    for (int x : a) {
        if (x % 2 == 0) evens.add(x);
    }
    Collections.sort(evens);
    int k = 0;
    for (int i = 0; i &lt; a.length; i++) {
        if (a[i] % 2 == 0) a[i] = evens.get(k++);
    }
}</code></pre>
          <p style="margin-top:10px;">Instead of <code>Collections.sort</code> you can call your own <code>insertionSort</code> / <code>bubbleSort</code> on the even values.</p>
        </div>
      </div>

      <div class="task task-algo">
        <div class="task-header">
          <div>
            <div class="task-num">Task 6</div>
            <p class="task-text"><strong>Problem:</strong> write <code>boolean isSortedAscending(int[] a)</code> that checks whether the array is sorted ascending (<code>a[i] ≤ a[i+1]</code> for all <code>i</code>). <strong>Do not sort</strong> — only check.</p>
            <p class="task-text">Treat empty arrays and single-element arrays as sorted.</p>
          </div>
          <span class="task-badge badge-algo">Algorithm</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans11">Show answer</button>
        <div id="ans11" class="answer" role="region" aria-label="Answer to task 6">
          <p><strong>Idea:</strong> one pass — if any pair “left &gt; right” appears, return <code>false</code>.</p>
<pre><code class="language-java">static boolean isSortedAscending(int[] a) {
    for (int i = 0; i &lt; a.length - 1; i++) {
        if (a[i] &gt; a[i + 1]) return false;
    }
    return true;
}</code></pre>
          <p style="margin-top:10px;">Complexity <code>O(n)</code>, extra memory <code>O(1)</code>.</p>
        </div>
      </div>

      <div class="task task-algo">
        <div class="task-header">
          <div>
            <div class="task-num">Task 7</div>
            <p class="task-text"><strong>Problem:</strong> given an array and <code>k</code> (<code>1 ≤ k ≤ n</code>). Make the <strong>first k positions</strong> hold the <code>k</code> smallest elements in ascending order. The rest of the array may be in any order.</p>
            <p class="task-text">Example: <code>a = {7, 2, 9, 4, 1}</code>, <code>k = 3</code> → first three: <code>1, 2, 4</code> (e.g. <code>{1, 2, 4, 9, 7}</code>).</p>
            <p class="task-text">Invent an algorithm <em>without fully sorting the whole array</em> (selection / partial sort idea) and write <code>void partialSortSmallestK(int[] a, int k)</code>.</p>
          </div>
          <span class="task-badge badge-algo">Algorithm</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans12">Show answer</button>
        <div id="ans12" class="answer" role="region" aria-label="Answer to task 7">
          <p><strong>Idea:</strong> run only the first <code>k</code> steps of Selection Sort — at step <code>i</code> find the minimum in the tail and put it at index <code>i</code>.</p>
<pre><code class="language-java">static void partialSortSmallestK(int[] a, int k) {
    for (int i = 0; i &lt; k; i++) {
        int minIdx = i;
        for (int j = i + 1; j &lt; a.length; j++) {
            if (a[j] &lt; a[minIdx]) minIdx = j;
        }
        int t = a[i];
        a[i] = a[minIdx];
        a[minIdx] = t;
    }
}</code></pre>
          <p style="margin-top:10px;">Cost about <code>O(k · n)</code> — for small <code>k</code> better than full <code>O(n log n)</code> sort.</p>
        </div>
      </div>
"""

AM_BODY = r"""
      <h1>Մոդուլ 2: Algorithms &amp; Data Structure (առաջադրանքներ)</h1>
      <h2>Տեսակավորման ալգորիթմներ<br><span style="font-size:20px;font-weight:400;color:var(--ink-soft);">Sorting Algorithms</span></h2>

      <h3>Հարցեր</h3>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Հարց 1</div>
            <p class="task-text">Ձեր բառերով բացատրեք տեսակավորումները համեմատելիս երեք հասկացություն՝</p>
            <ul>
              <li><strong>համեմատություն</strong> (comparison);</li>
              <li><strong>փոխանակում</strong> (swap);</li>
              <li><strong>կայունություն</strong> (stability).</li>
            </ul>
            <p class="task-text" style="margin-top:8px;">Բերեք կարճ օրինակ, երբ կայունությունը կարևոր է։</p>
          </div>
          <span class="task-badge badge-theory">Հարց</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans1">Ցույց տալ պատասխանը</button>
        <div id="ans1" class="answer" role="region" aria-label="Պատասխան հարց 1">
          <strong>Պատասխան.</strong>
          <ul>
            <li><strong>Համեմատություն</strong> —— գործողություն «ով է մեծ / փոքր» (կամ հավասար) երկու տարրերի համար։</li>
            <li><strong>Փոխանակում</strong> —— երկու տարրերի տեղափոխություն զանգվածում։</li>
            <li><strong>Կայունություն</strong> —— եթե երկու տարրեր հավասար են տեսակավորման բանալիով, տեսակավորումից հետո նրանց հարաբերական կարգը մնում է նույնը, ինչ նախկինում։</li>
          </ul>
          <p style="margin-top:10px;"><strong>Օրինակ.</strong> տեսակավորում ենք մարդկանց ըստ տարիքի. նախ <code>(Աննա, 20)</code>, հետո <code>(Բորիս, 20)</code>։ Կայուն տեսակավորումը Աննային կպահի Բորիսից առաջ։ Անկայունը կարող է տեղերը փոխել։</p>
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Հարց 2</div>
            <p class="task-text">Ինչու՞ է Bubble Sort-ը միջինում <code>O(n²)</code>։ Ինչու՞ կարող է գրեթե տեսակավորված զանգվածը «փոխանակման դրոշակ» օպտիմիզացիայով ավելի արագ աշխատել։</p>
          </div>
          <span class="task-badge badge-theory">Հարց</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans2">Ցույց տալ պատասխանը</button>
        <div id="ans2" class="answer" role="region" aria-label="Պատասխան հարց 2">
          <strong>Պատասխան.</strong> Արտաքին ցիկլում մինչև <code>n</code> անցում, ներքինում՝ մինչև <code>n</code> հարևան զույգերի համեմատություն → մոտավորապես <code>n · n = O(n²)</code> վատագույն և միջին դեպքերում։
          <p style="margin-top:10px;">Դրոշակով. եթե անցման ժամանակ փոխանակում չի եղել, զանգվածն արդեն տեսակավորված է, և ալգորիթմը կանգ է առնում։ Գրեթե տեսակավորված տվյալների վրա հաճախ բավարար է 1–2 անցում → լավագույն դեպքում մոտ <code>O(n)</code>։</p>
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Հարց 3</div>
            <p class="task-text">Համեմատեք Merge Sort-ը և Quick Sort-ը երկու կետով՝</p>
            <ol>
              <li>ժամանակի երաշխիքներ վատագույն դեպքում;</li>
              <li>լրացուցիչ հիշողություն։</li>
            </ol>
          </div>
          <span class="task-badge badge-theory">Հարց</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans3">Ցույց տալ պատասխանը</button>
        <div id="ans3" class="answer" role="region" aria-label="Պատասխան հարց 3">
          <strong>Պատասխան.</strong>
          <ul>
            <li><strong>Merge Sort.</strong> միշտ <code>O(n log n)</code> (նույնիսկ վատագույն դեպքում)։ Միաձուլման համար պետք է մոտ <code>O(n)</code> լրացուցիչ հիշողություն։</li>
            <li><strong>Quick Sort.</strong> միջինում <code>O(n log n)</code>, վատագույնում (վատ pivot) —— <code>O(n²)</code>։ Դասական in-place տարբերակը միջինում ծախսում է մոտ <code>O(log n)</code> ստեկ (վատագույնում մինչև <code>O(n)</code>), առանց merge-ի մեծ բուֆերի։</li>
          </ul>
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Հարց 4</div>
            <p class="task-text">Երբ գործնականում Insertion Sort-ը կարող է ավելի շահավետ լինել, քան Merge Sort-ը, նույնիսկ եթե Merge-ն ավելի լավ ասիմպտոտիկա ունի։</p>
          </div>
          <span class="task-badge badge-theory">Հարց</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans4">Ցույց տալ պատասխանը</button>
        <div id="ans4" class="answer" role="region" aria-label="Պատասխան հարց 4">
          <strong>Պատասխան.</strong> <strong>Փոքր</strong> զանգվածների վրա (տասնյակ տարրեր) և <strong>գրեթե տեսակավորված</strong> տվյալների վրա։ Insertion-ը քիչ «ծախսեր» ունի, լավ cache locality, լավագույն դեպքը մոտ է <code>O(n)</code>-ին։ Merge-ը միշտ բաժանում և միաձուլում է —— հաստատունները ավելի մեծ են։ Դրա համար գրադարանները հաճախ Insertion են անցնում կարճ հատվածների վրա՝ մեծ տեսակավորումների ներսում։
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Հարց 5</div>
            <p class="task-text">Java-ում կանչում եք <code>Arrays.sort</code>՝ <code>int[]</code>-ի համար և առանձին՝ <code>Integer[]</code>-ի համար (կամ <code>List&lt;Integer&gt;</code>՝ <code>list.sort</code>-ով)։ Ո՞րն է «տակից» մոտեցումների սկզբունքային տարբերությունը (դասի գաղափարի մակարդակով)։</p>
          </div>
          <span class="task-badge badge-theory">Հարց</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans5">Ցույց տալ պատասխանը</button>
        <div id="ans5" class="answer" role="region" aria-label="Պատասխան հարց 5">
          <strong>Պատասխան.</strong> Պրիմիտիվ <code>int[]</code>-ի համար JDK-ն օգտագործում է արագ մասնագիտացված ալգորիթմներ (այդ թվում dual-pivot QuickSort / պրիմիտիվների տարբերակներ) —— կայունությունը նույն իմաստով պետք չէ, ինչ օբյեկտների համար։
          <p style="margin-top:10px;">Օբյեկտների համար (<code>Integer[]</code>, կոլեկցիաներ) սովորաբար կիրառվում է <strong>TimSort</strong> —— կայուն տեսակավորում, որովհետև հավասար բանալիներով օբյեկտները կարող են տարբերվել այլ դաշտերով, և կարգը կարևոր է։</p>
        </div>
      </div>

      <h3>Պրակտիկա —— գրել կոդ</h3>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Առաջադրանք 1</div>
            <p class="task-text">Գրեք <code>void bubbleSort(int[] a)</code> մեթոդ, որը զանգվածը տեսակավորում է աճման կարգով պղպջակային տեսակավորմամբ։ Ավելացրեք դրոշակի օպտիմիզացիա. եթե անցման ժամանակ փոխանակում չի եղել —— վաղ դուրս գալ։</p>
            <p class="task-text">Ստուգեք <code>{5, 1, 4, 2, 8}</code> զանգվածով։</p>
          </div>
          <span class="task-badge badge-practice">Պրակտիկա</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans6">Ցույց տալ պատասխանը</button>
        <div id="ans6" class="answer" role="region" aria-label="Պատասխան առաջադրանք 1">
          <strong>Լուծման օրինակ.</strong>
<pre><code class="language-java">static void bubbleSort(int[] a) {
    for (int i = 0; i &lt; a.length - 1; i++) {
        boolean swapped = false;
        for (int j = 0; j &lt; a.length - 1 - i; j++) {
            if (a[j] &gt; a[j + 1]) {
                int t = a[j];
                a[j] = a[j + 1];
                a[j + 1] = t;
                swapped = true;
            }
        }
        if (!swapped) break;
    }
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Առաջադրանք 2</div>
            <p class="task-text">Գրեք <code>void selectionSort(int[] a)</code>։ Յուրաքանչյուր քայլում գտեք մինիմումը չտեսակավորված մասում և փոխանակեք ընթացիկ դիրքի հետ։</p>
          </div>
          <span class="task-badge badge-practice">Պրակտիկա</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans7">Ցույց տալ պատասխանը</button>
        <div id="ans7" class="answer" role="region" aria-label="Պատասխան առաջադրանք 2">
          <strong>Լուծման օրինակ.</strong>
<pre><code class="language-java">static void selectionSort(int[] a) {
    for (int i = 0; i &lt; a.length - 1; i++) {
        int minIdx = i;
        for (int j = i + 1; j &lt; a.length; j++) {
            if (a[j] &lt; a[minIdx]) minIdx = j;
        }
        int t = a[i];
        a[i] = a[minIdx];
        a[minIdx] = t;
    }
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Առաջադրանք 3</div>
            <p class="task-text">Գրեք <code>void insertionSort(int[] a)</code> —— տեղադրմամբ տեսակավորում աճման կարգով։</p>
          </div>
          <span class="task-badge badge-practice">Պրակտիկա</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans8">Ցույց տալ պատասխանը</button>
        <div id="ans8" class="answer" role="region" aria-label="Պատասխան առաջադրանք 3">
          <strong>Լուծման օրինակ.</strong>
<pre><code class="language-java">static void insertionSort(int[] a) {
    for (int i = 1; i &lt; a.length; i++) {
        int key = a[i];
        int j = i - 1;
        while (j &gt;= 0 &amp;&amp; a[j] &gt; key) {
            a[j + 1] = a[j];
            j--;
        }
        a[j + 1] = key;
    }
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Առաջադրանք 4</div>
            <p class="task-text">Իրականացրեք <strong>Merge Sort</strong>՝ <code>void mergeSort(int[] a)</code> և օժանդակ <code>void merge(...)</code> (կամ համարժեք ռեկուրսիվ սխեմա)։ Տեսակավորեք <code>{38, 27, 43, 3, 9, 82, 10}</code>։</p>
          </div>
          <span class="task-badge badge-practice">Պրակտիկա</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans9">Ցույց տալ պատասխանը</button>
        <div id="ans9" class="answer" role="region" aria-label="Պատասխան առաջադրանք 4">
          <strong>Լուծման օրինակ.</strong>
<pre><code class="language-java">static void mergeSort(int[] a) {
    if (a.length &lt; 2) return;
    int mid = a.length / 2;
    int[] left = Arrays.copyOfRange(a, 0, mid);
    int[] right = Arrays.copyOfRange(a, mid, a.length);
    mergeSort(left);
    mergeSort(right);
    merge(a, left, right);
}

static void merge(int[] a, int[] left, int[] right) {
    int i = 0, j = 0, k = 0;
    while (i &lt; left.length &amp;&amp; j &lt; right.length) {
        if (left[i] &lt;= right[j]) a[k++] = left[i++];
        else a[k++] = right[j++];
    }
    while (i &lt; left.length) a[k++] = left[i++];
    while (j &lt; right.length) a[k++] = right[j++];
}</code></pre>
          <p style="margin-top:10px;">Պետք է <code>import java.util.Arrays;</code> (<code>copyOfRange</code>-ի համար)։</p>
        </div>
      </div>

      <h3>Հորինիր ալգորիթմ և գրիր կոդ</h3>

      <div class="task task-algo">
        <div class="task-header">
          <div>
            <div class="task-num">Առաջադրանք 5</div>
            <p class="task-text"><strong>Պայման.</strong> տրված է ամբողջ թվերի զանգված։ Պետք է աճման կարգով տեսակավորել <em>միայն զույգ</em> տարրերը։ Կենտերը պետք է մնան իրենց տեղերում։</p>
            <p class="task-text">Օրինակ՝ <code>{5, 8, 3, 2, 9, 4}</code> → <code>{5, 2, 3, 4, 9, 8}</code> (զույգերը <code>8,2,4</code> դարձան <code>2,4,8</code>, կենտերը տեղում)։</p>
            <p class="task-text">Հորինեք ալգորիթմ (կարող եք հենվել ցանկացած հայտնի sort-ի վրա) և գրեք <code>void sortEvensOnly(int[] a)</code>։</p>
          </div>
          <span class="task-badge badge-algo">Ալգորիթմ</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans10">Ցույց տալ պատասխանը</button>
        <div id="ans10" class="answer" role="region" aria-label="Պատասխան առաջադրանք 5">
          <p><strong>Գաղափար.</strong> հավաքել բոլոր զույգերը առանձին ցուցակ/զանգվածում → տեսակավորել → վերադարձնել միայն այն դիրքեր, որտեղ զույգեր էին։</p>
<pre><code class="language-java">static void sortEvensOnly(int[] a) {
    List&lt;Integer&gt; evens = new ArrayList&lt;&gt;();
    for (int x : a) {
        if (x % 2 == 0) evens.add(x);
    }
    Collections.sort(evens);
    int k = 0;
    for (int i = 0; i &lt; a.length; i++) {
        if (a[i] % 2 == 0) a[i] = evens.get(k++);
    }
}</code></pre>
          <p style="margin-top:10px;"><code>Collections.sort</code>-ի փոխարեն կարող եք կանչել ձեր <code>insertionSort</code> / <code>bubbleSort</code>-ը զույգ արժեքների վրա։</p>
        </div>
      </div>

      <div class="task task-algo">
        <div class="task-header">
          <div>
            <div class="task-num">Առաջադրանք 6</div>
            <p class="task-text"><strong>Պայման.</strong> գրեք <code>boolean isSortedAscending(int[] a)</code>, որը ստուգում է՝ զանգվածը աճման կարգո՞վ է տեսակավորված (<code>a[i] ≤ a[i+1]</code> բոլոր <code>i</code>-երի համար)։ <strong>Տեսակավորել չի կարելի</strong> —— միայն ստուգել։</p>
            <p class="task-text">Դատարկ զանգվածը և մեկ տարրով զանգվածը համարվում են տեսակավորված։</p>
          </div>
          <span class="task-badge badge-algo">Ալգորիթմ</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans11">Ցույց տալ պատասխանը</button>
        <div id="ans11" class="answer" role="region" aria-label="Պատասխան առաջադրանք 6">
          <p><strong>Գաղափար.</strong> մեկ անցում —— եթե գտնվեց «ձախ &gt; աջ» զույգ, պատասխանը <code>false</code> է։</p>
<pre><code class="language-java">static boolean isSortedAscending(int[] a) {
    for (int i = 0; i &lt; a.length - 1; i++) {
        if (a[i] &gt; a[i + 1]) return false;
    }
    return true;
}</code></pre>
          <p style="margin-top:10px;">Բարդություն <code>O(n)</code>, լրացուցիչ հիշողություն <code>O(1)</code>։</p>
        </div>
      </div>

      <div class="task task-algo">
        <div class="task-header">
          <div>
            <div class="task-num">Առաջադրանք 7</div>
            <p class="task-text"><strong>Պայման.</strong> տրված են զանգված և <code>k</code> (<code>1 ≤ k ≤ n</code>)։ Պետք է այնպես անել, որ <strong>առաջին k դիրքերը</strong> պարունակեն զանգվածի <code>k</code> ամենափոքր տարրերը՝ աճման կարգով։ Մնացած մասը կարող է լինել ցանկացած կարգով։</p>
            <p class="task-text">Օրինակ՝ <code>a = {7, 2, 9, 4, 1}</code>, <code>k = 3</code> → առաջին երեքը՝ <code>1, 2, 4</code> (օրինակ <code>{1, 2, 4, 9, 7}</code>)։</p>
            <p class="task-text">Հորինեք ալգորիթմ <em>առանց ամբողջ զանգվածի լրիվ տեսակավորման</em> (selection / partial sort գաղափար) և գրեք <code>void partialSortSmallestK(int[] a, int k)</code>։</p>
          </div>
          <span class="task-badge badge-algo">Ալգորիթմ</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans12">Ցույց տալ պատասխանը</button>
        <div id="ans12" class="answer" role="region" aria-label="Պատասխան առաջադրանք 7">
          <p><strong>Գաղափար.</strong> կատարել Selection Sort-ի միայն առաջին <code>k</code> քայլերը —— <code>i</code> քայլում գտնում ենք մինիմումը պոչում և դնում <code>i</code> տեղը։</p>
<pre><code class="language-java">static void partialSortSmallestK(int[] a, int k) {
    for (int i = 0; i &lt; k; i++) {
        int minIdx = i;
        for (int j = i + 1; j &lt; a.length; j++) {
            if (a[j] &lt; a[minIdx]) minIdx = j;
        }
        int t = a[i];
        a[i] = a[minIdx];
        a[minIdx] = t;
    }
}</code></pre>
          <p style="margin-top:10px;">Արժեքը մոտ <code>O(k · n)</code> է —— փոքր <code>k</code>-ի դեպքում ավելի շահավետ է, քան լրիվ <code>O(n log n)</code> տեսակավորումը։</p>
        </div>
      </div>
"""

write("EN", "en", "Tasks — Sorting Algorithms", EN_BODY, "01_sorting_algorithms_tasks_EN.html")
write("AM", "hy", "Առաջադրանքներ — Տեսակավորման ալգորիթմներ", AM_BODY, "01_sorting_algorithms_tasks_AM.html")
