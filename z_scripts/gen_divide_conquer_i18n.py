# -*- coding: utf-8 -*-
"""Generate EN/AM versions of Divide and Conquer lesson."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "lessons" / "002 Algorithms & Data Structure"
RU = (BASE / "RU" / "03_divide_and_conquer_algorithms.html").read_text(encoding="utf-8")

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
      <h2>Divide and Conquer Algorithms<br><span style="font-size:20px; font-weight:400; color:var(--ink-soft);">Алгоритмы «разделяй и властвуй»</span></h2>

<h3>3.1. What is Divide and Conquer</h3>
<p><strong>Divide and Conquer</strong> is a problem-solving strategy in three steps:</p>
<ol>
<li><strong>Divide</strong> — split the problem into smaller subproblems of the same type;</li>
<li><strong>Conquer</strong> — solve the subproblems (usually recursively);</li>
<li><strong>Combine</strong> — merge the subproblem answers into the answer for the original problem.</li>
</ol>
<p>You have already seen this idea:</p>
<ul>
<li><strong>Merge Sort</strong> — splits the array in half, sorts the halves, merges;</li>
<li><strong>Binary Search</strong> — splits the search range in half (combine is almost trivial).</li>
</ul>
<p>The goal is better asymptotics than naive brute force by shrinking the problem size at each step.</p>
<hr />

<h3>3.2. Thinking template</h3>
<p>When you see a problem, ask yourself:</p>
<ul>
<li>Can the input be split into independent (or almost independent) parts?</li>
<li>Is each subproblem solved by the same algorithm?</li>
<li>How do you build the full answer from the parts?</li>
<li>Where is the recursion base case (when you stop dividing)?</li>
</ul>
<pre><code>solve(problem):
  if problem is small:
      return direct_answer(problem)
  parts = split(problem)
  results = [solve(p) for p in parts]
  return combine(results)
</code></pre>
<hr />

<h3>3.3. Classic example: Merge Sort as D&amp;C</h3>
<p>Recall the logic in three steps:</p>
<ul>
<li><strong>Divide:</strong> <code>mid = n/2</code>, left and right halves;</li>
<li><strong>Conquer:</strong> recursively <code>mergeSort(left)</code>, <code>mergeSort(right)</code>;</li>
<li><strong>Combine:</strong> <code>merge</code> two sorted arrays in <code>O(n)</code>.</li>
</ul>
<p>Recurrence:</p>
<pre><code>T(n) = 2 · T(n/2) + O(n)   →   T(n) = O(n log n)
</code></pre>
<p>Here <strong>combine</strong> costs <code>O(n)</code> per level, and the recursion tree depth is <code>O(log n)</code>.</p>
<hr />

<h3>3.4. Example: maximum in an array via D&amp;C</h3>
<p>You can find the maximum linearly in <code>O(n)</code>. Via divide and conquer you get the same complexity, but the structure illustrates the pattern well:</p>
<pre><code class="language-java">public static int maxDC(int[] a, int low, int high) {
    if (low == high) return a[low];          // base case
    int mid = low + (high - low) / 2;
    int leftMax = maxDC(a, low, mid);        // conquer left
    int rightMax = maxDC(a, mid + 1, high);  // conquer right
    return Math.max(leftMax, rightMax);      // combine
}
</code></pre>
<ul>
<li>Divide: midpoint of the range;</li>
<li>Conquer: max on the left and right;</li>
<li>Combine: <code>Math.max</code>.</li>
</ul>
<p>Complexity: <code>T(n) = 2T(n/2) + O(1) → O(n)</code>. Here D&amp;C does not beat a simple loop — it shows that recursion alone does not automatically give <code>O(n log n)</code>; the <code>combine</code> cost matters.</p>
<hr />

<h3>3.5. Example: power in O(log n)</h3>
<p>Naive <code>x^n</code> needs <code>n</code> multiplications. Divide and conquer:</p>
<pre><code class="language-java">public static long pow(long x, int n) {
    if (n == 0) return 1;
    long half = pow(x, n / 2);
    long result = half * half;
    if (n % 2 == 1) result *= x;
    return result;
}
</code></pre>
<ul>
<li>Divide: compute <code>x^(n/2)</code>;</li>
<li>Conquer: recursive call;</li>
<li>Combine: square (+ one more multiply if <code>n</code> is odd).</li>
</ul>
<p>Complexity: <code>O(log n)</code> multiplications — a classic D&amp;C win.</p>
<hr />

<h3>3.6. Master Theorem (overview)</h3>
<p>Many D&amp;C algorithms are described by:</p>
<pre><code>T(n) = a · T(n/b) + f(n)
</code></pre>
<p>where:</p>
<ul>
<li><code>a</code> — number of subproblems;</li>
<li><code>n/b</code> — size of each subproblem;</li>
<li><code>f(n)</code> — cost of divide + combine outside recursion.</li>
</ul>
<table>
<thead>
<tr>
<th>Example</th>
<th>Recurrence</th>
<th>Result</th>
</tr>
</thead>
<tbody>
<tr>
<td>Binary Search</td>
<td><code>T(n)=T(n/2)+O(1)</code></td>
<td><code>O(log n)</code></td>
</tr>
<tr>
<td>Merge Sort</td>
<td><code>T(n)=2T(n/2)+O(n)</code></td>
<td><code>O(n log n)</code></td>
</tr>
<tr>
<td>Naive max DC</td>
<td><code>T(n)=2T(n/2)+O(1)</code></td>
<td><code>O(n)</code></td>
</tr>
<tr>
<td>pow</td>
<td><code>T(n)=T(n/2)+O(1)</code></td>
<td><code>O(log n)</code></td>
</tr>
</tbody>
</table>
<p>The full Master Theorem and all cases comparing <code>f(n)</code> with <code>n^(log_b a)</code> are for deeper study; at this stage the key skill is to <strong>write the recurrence</strong> and understand where <code>log n</code> comes from.</p>
<hr />

<h3>3.7. When D&amp;C fits — and when it does not</h3>
<table>
<thead>
<tr>
<th>Fits</th>
<th>Not the best choice</th>
</tr>
</thead>
<tbody>
<tr>
<td>The problem splits naturally in half / into parts</td>
<td>Subproblems overlap heavily (prefer DP / memoization)</td>
</tr>
<tr>
<td>Combine is cheap or acceptable</td>
<td>Combine is so expensive it eats the gain</td>
</tr>
<tr>
<td>You need parallelism (independent subproblems)</td>
<td>Recursion overhead outweighs benefit for small n</td>
</tr>
</tbody>
</table>
<p><strong>Link to dynamic programming:</strong> if the same subproblems are solved many times, “pure” D&amp;C without a cache can be exponential (classic naive Fibonacci). Then you need memoization or bottom-up DP — a neighboring paradigm.</p>
<hr />

<h3>3.8. Advanced level: for Middle/Senior developers</h3>
<p><strong>1. Balance of the split</strong></p>
<p>Quick Sort also “looks like” D&amp;C, but quality depends on the pivot: unbalanced splits give <code>O(n²)</code>. Merge Sort always splits in half — hence a stable <code>O(n log n)</code>. Senior skill: explain why the same template gives different guarantees.</p>
<p><strong>2. Combine cost and memory</strong></p>
<p>In Merge Sort, combine needs <code>O(n)</code> extra memory. Sometimes in-place algorithms are chosen at the cost of worse constants or more complex code. In production, Big O is not enough — cache locality and allocations matter too.</p>
<p><strong>3. Parallel D&amp;C</strong></p>
<p>Independent subproblems map well to Fork/Join:</p>
<pre><code class="language-java">// idea: left.fork(); right.compute(); left.join();
</code></pre>
<p><code>Arrays.parallelSort</code> uses parallel splitting. On small data, fork is more expensive than sequential code — you need a cutoff after which you compute “directly”.</p>
<p><strong>4. Closest pair / Strassen — why know them</strong></p>
<p>Classic textbook D&amp;C problems (closest pair of points, Strassen matrix multiply) show that after divide you may need non-trivial combine steps that dominate complexity. Interviews usually test the template and recurrence more than a full Strassen implementation.</p>
<p><strong>5. Tail recursion and the stack in Java</strong></p>
<p>Java does not guarantee tail-call optimization. Deep D&amp;C recursion on huge inputs can cause <code>StackOverflowError</code>. Iterative forms / an explicit stack / depth limits are practical defenses.</p>
<p><strong>6. From D&amp;C to algorithm design interviews</strong></p>
<p>Typical path: recognize “can we shrink the problem by a constant factor”, write the recurrence, check the base case and combine correctness. Same skill as analyzing Merge Sort / Binary Search in the first two lessons of this module.</p>
<hr />

<h3>3.9. Key terms</h3>
<table>
<thead>
<tr>
<th>Term</th>
<th>Meaning</th>
</tr>
</thead>
<tbody>
<tr>
<td>Divide</td>
<td>Splitting a problem into subproblems</td>
</tr>
<tr>
<td>Conquer</td>
<td>Solving subproblems (often recursively)</td>
</tr>
<tr>
<td>Combine</td>
<td>Building the full answer from parts</td>
</tr>
<tr>
<td>Base case</td>
<td>Case where recursion stops</td>
</tr>
<tr>
<td>Recurrence</td>
<td>Equation for <code>T(n)</code> via smaller sizes</td>
</tr>
<tr>
<td>Master Theorem</td>
<td>Tool for estimating many D&amp;C recurrences</td>
</tr>
</tbody>
</table>
<hr />

<h3>3.10. Short summary</h3>
<ul>
<li>Divide and Conquer = split → solve → merge.</li>
<li>Merge Sort and Binary Search are classic examples of this strategy.</li>
<li>Complexity depends on the number of subproblems, part sizes, and combine cost.</li>
<li>Not every D&amp;C beats a naive solution — look at the recurrence.</li>
<li>Overlapping subproblems often need DP, not “bare” D&amp;C.</li>
<li>At Senior level: split balance, combine memory, parallel cutoff, deep recursion risk in Java.</li>
</ul>

      <div class="next-topic">
        <em>Next topic:</em> <strong>Linear Data Structures</strong> — arrays, lists, stack, queue, and when to choose which structure.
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
      <h2>Բաժանիր և տիրիր ալգորիթմներ<br><span style="font-size:20px; font-weight:400; color:var(--ink-soft);">Divide and Conquer Algorithms</span></h2>

<h3>3.1. Ի՞նչ է Divide and Conquer</h3>
<p><strong>Divide and Conquer</strong> («բաժանիր և տիրիր») խնդիրների լուծման ռազմավարություն է երեք քայլով՝</p>
<ol>
<li><strong>Divide</strong> — խնդիրը բաժանել նույն տիպի ավելի փոքր ենթախնդիրների;</li>
<li><strong>Conquer</strong> — լուծել ենթախնդիրները (սովորաբար ռեկուրսիվ);</li>
<li><strong>Combine</strong> — ենթախնդիրների պատասխանները միավորել սկզբնական պատասխանի մեջ։</li>
</ol>
<p>Այս գաղափարը արդեն տեսել եք՝</p>
<ul>
<li><strong>Merge Sort</strong> — զանգվածը կիսում է, տեսակավորում է կեսերը, միաձուլում;</li>
<li><strong>Binary Search</strong> — որոնման միջակայքը կիսում է (combine-ը գրեթե տրիվիալ է)։</li>
</ul>
<p>Նպատակը՝ ավելի լավ ասիմպտոտիկա ստանալ, քան «նաիվ» փնտրտուքը, խնդրի չափը յուրաքանչյուր քայլում փոքրացնելով։</p>
<hr />

<h3>3.2. Մտածելու ձևանմուշ</h3>
<p>Խնդիր տեսնելիս օգտակար է հարցնել՝</p>
<ul>
<li>Կարելի՞ է մուտքը բաժանել անկախ (կամ գրեթե անկախ) մասերի։</li>
<li>Ենթախնդիրը լուծվո՞ւմ է նույն ալգորիթմով։</li>
<li>Ինչպե՞ս մասերի պատասխաններից ստանալ ամբողջական պատասխան։</li>
<li>Որտե՞ղ է ռեկուրսիայի բազային դեպքը։</li>
</ul>
<pre><code>solve(problem):
  if problem is small:
      return direct_answer(problem)
  parts = split(problem)
  results = [solve(p) for p in parts]
  return combine(results)
</code></pre>
<hr />

<h3>3.3. Դասական օրինակ՝ Merge Sort որպես D&amp;C</h3>
<p>Տրամաբանությունը երեք քայլով՝</p>
<ul>
<li><strong>Divide:</strong> <code>mid = n/2</code>, ձախ և աջ կեսեր;</li>
<li><strong>Conquer:</strong> ռեկուրսիվ <code>mergeSort(left)</code>, <code>mergeSort(right)</code>;</li>
<li><strong>Combine:</strong> երկու տեսակավորված զանգվածների <code>merge</code>՝ <code>O(n)</code>։</li>
</ul>
<p>Ռեկուրենտություն՝</p>
<pre><code>T(n) = 2 · T(n/2) + O(n)   →   T(n) = O(n log n)
</code></pre>
<p>Այստեղ <strong>combine</strong>-ը յուրաքանչյուր մակարդակում տալիս է <code>O(n)</code>, իսկ ռեկուրսիայի ծառի խորությունը՝ <code>O(log n)</code>։</p>
<hr />

<h3>3.4. Օրինակ՝ զանգվածի մաքսիմումը D&amp;C-ով</h3>
<pre><code class="language-java">public static int maxDC(int[] a, int low, int high) {
    if (low == high) return a[low];
    int mid = low + (high - low) / 2;
    int leftMax = maxDC(a, low, mid);
    int rightMax = maxDC(a, mid + 1, high);
    return Math.max(leftMax, rightMax);
}
</code></pre>
<ul>
<li>Divide՝ միջակայքի մեջտեղը;</li>
<li>Conquer՝ մաքսիմում ձախում և աջում;</li>
<li>Combine՝ <code>Math.max</code>։</li>
</ul>
<p>Բարդություն՝ <code>T(n) = 2T(n/2) + O(1) → O(n)</code>։ Այստեղ D&amp;C-ը չի արագացնում պարզ ցիկլի համեմատ — ցույց է տալիս, որ ոչ ամեն ռեկուրսիա ավտոմատ տալիս է <code>O(n log n)</code>։</p>
<hr />

<h3>3.5. Օրինակ՝ աստիճան բարձրացում O(log n)-ով</h3>
<pre><code class="language-java">public static long pow(long x, int n) {
    if (n == 0) return 1;
    long half = pow(x, n / 2);
    long result = half * half;
    if (n % 2 == 1) result *= x;
    return result;
}
</code></pre>
<ul>
<li>Divide՝ հաշվել <code>x^(n/2)</code>;</li>
<li>Conquer՝ ռեկուրսիվ կանչ;</li>
<li>Combine՝ քառակուսի (+ ևս մեկ բազմապատկում, եթե <code>n</code>-ը կենտ է)։</li>
</ul>
<p>Բարդություն՝ <code>O(log n)</code> բազմապատկում — դասական D&amp;C շահում։</p>
<hr />

<h3>3.6. Master Theorem (ակնարկ)</h3>
<p>Շատ D&amp;C ալգորիթմներ նկարագրվում են՝</p>
<pre><code>T(n) = a · T(n/b) + f(n)
</code></pre>
<table>
<thead>
<tr>
<th>Օրինակ</th>
<th>Ռեկուրենտություն</th>
<th>Արդյունք</th>
</tr>
</thead>
<tbody>
<tr>
<td>Binary Search</td>
<td><code>T(n)=T(n/2)+O(1)</code></td>
<td><code>O(log n)</code></td>
</tr>
<tr>
<td>Merge Sort</td>
<td><code>T(n)=2T(n/2)+O(n)</code></td>
<td><code>O(n log n)</code></td>
</tr>
<tr>
<td>Naive max DC</td>
<td><code>T(n)=2T(n/2)+O(1)</code></td>
<td><code>O(n)</code></td>
</tr>
<tr>
<td>pow</td>
<td><code>T(n)=T(n/2)+O(1)</code></td>
<td><code>O(log n)</code></td>
</tr>
</tbody>
</table>
<p>Այս փուլում կարևոր է <strong>կարողանալ կազմել ռեկուրենտություն</strong> և հասկանալ, թե որտեղից է գալիս <code>log n</code>-ը։</p>
<hr />

<h3>3.7. Երբ D&amp;C-ը տեղին է, և երբ՝ ոչ</h3>
<table>
<thead>
<tr>
<th>Հարմար է</th>
<th>Լավագույն ընտրությունը չէ</th>
</tr>
</thead>
<tbody>
<tr>
<td>Խնդիրը բնականորեն կիսվում է</td>
<td>Ենթախնդիրները ուժեղ համընկնում են (ավելի լավ է DP)</td>
</tr>
<tr>
<td>Combine-ը էժան է կամ ընդունելի</td>
<td>Combine-ը չափազանց թանկ է</td>
</tr>
<tr>
<td>Պետք է զուգահեռություն</td>
<td>Ռեկուրսիայի ծախսը գերազանցում է օգուտը փոքր n-ի վրա</td>
</tr>
</tbody>
</table>
<p><strong>Կապ դինամիկ ծրագրավորման հետ՝</strong> եթե նույն ենթախնդիրները լուծվում են բազմիցս, «մաքուր» D&amp;C-ը առանց cache-ի կարող է լինել էքսպոնենցիալ (նաիվ Fibonacci)։ Այդ դեպքում պետք է memoization կամ bottom-up DP։</p>
<hr />

<h3>3.8. Խորացված մակարդակ՝ Middle/Senior մշակողների համար</h3>
<p><strong>1. Բաժանման հավասարակշռություն</strong></p>
<p>Quick Sort-ը նույնպես «նման է» D&amp;C-ի, բայց որակը կախված է pivot-ից։ Merge Sort-ը միշտ կիսում է — այստեղից կայուն <code>O(n log n)</code>։</p>
<p><strong>2. Combine-ի արժեքը և հիշողությունը</strong></p>
<p>Merge Sort-ում combine-ը պահանջում է <code>O(n)</code> լրացուցիչ հիշողություն։ Արտադրությունում կարևոր են նաև cache locality-ն և ալոկացիաները։</p>
<p><strong>3. Զուգահեռ D&amp;C</strong></p>
<pre><code class="language-java">// գաղափար՝ left.fork(); right.compute(); left.join();
</code></pre>
<p><code>Arrays.parallelSort</code>-ը օգտագործում է զուգահեռ բաժանում։ Փոքր տվյալների վրա պետք է cutoff։</p>
<p><strong>4. Closest pair / Strassen</strong></p>
<p>Դասական ուսումնական խնդիրները ցույց են տալիս՝ divide-ից հետո կարող են լինել ոչ տրիվիալ combine քայլեր։ Հարցազրույցներում ավելի հաճախ ստուգում են ձևանմուշը և ռեկուրենտությունը։</p>
<p><strong>5. Tail recursion և ստեկը Java-ում</strong></p>
<p>Java-ն չի երաշխավորում tail-call optimization։ Խորը ռեկուրսիան կարող է տալ <code>StackOverflowError</code>։ Պաշտպանություն՝ իտերատիվ ձևեր / բացահայտ ստեկ / խորության սահմանափակում։</p>
<p><strong>6. D&amp;C-ից մինչև algorithm design interview</strong></p>
<p>Տիպիկ ուղի՝ ճանաչել «կարելի է փոքրացնել հաստատուն անգամ», գրել ռեկուրենտություն, ստուգել base case և combine։</p>
<hr />

<h3>3.9. Հիմնական տերմիններ</h3>
<table>
<thead>
<tr>
<th>Տերմին</th>
<th>Իմաստը</th>
</tr>
</thead>
<tbody>
<tr>
<td>Divide</td>
<td>Խնդրի բաժանում ենթախնդիրների</td>
</tr>
<tr>
<td>Conquer</td>
<td>Ենթախնդիրների լուծում</td>
</tr>
<tr>
<td>Combine</td>
<td>Ամբողջական պատասխանի հավաքում</td>
</tr>
<tr>
<td>Base case</td>
<td>Դեպք, երբ ռեկուրսիան կանգ է առնում</td>
</tr>
<tr>
<td>Recurrence</td>
<td><code>T(n)</code>-ի հավասարում ավելի փոքր չափերով</td>
</tr>
<tr>
<td>Master Theorem</td>
<td>Շատ D&amp;C ռեկուրենտությունների գնահատման գործիք</td>
</tr>
</tbody>
</table>
<hr />

<h3>3.10. Կարճ ամփոփում</h3>
<ul>
<li>Divide and Conquer = բաժանիր → լուծիր → միավորիր։</li>
<li>Merge Sort և Binary Search — այս ռազմավարության դասական օրինակներ են։</li>
<li>Բարդությունը կախված է ենթախնդիրների քանակից, մասերի չափից և combine-ի արժեքից։</li>
<li>Ոչ ամեն D&amp;C ավելի արագ է նաիվ լուծումից — նայեք ռեկուրենտությանը։</li>
<li>Համընկնող ենթախնդիրները հաճախ պահանջում են DP։</li>
<li>Senior մակարդակում՝ բաժանման հավասարակշռություն, combine հիշողություն, parallel cutoff, խորը ռեկուրսիայի ռիսկ Java-ում։</li>
</ul>

      <div class="next-topic">
        <em>Հաջորդ թեմա՝</em> <strong>Linear Data Structures</strong> — զանգվածներ, ցուցակներ, ստեկ, հերթ և երբ որ կառուցվածքն ընտրել։
      </div>
    </div>
  </div>

'''


def write_lang(lang, body, html_lang, out_name):
    html = head.replace('lang="ru"', f'lang="{html_lang}"', 1) + "\n" + body + "\n" + script
    out = BASE / lang / out_name
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print("Wrote", lang, out_name)


write_lang("EN", EN_BODY, "en", "03_divide_and_conquer_algorithms_EN.html")
write_lang("AM", AM_BODY, "hy", "03_divide_and_conquer_algorithms_AM.html")

ru_path = BASE / "RU" / "03_divide_and_conquer_algorithms.html"
ru = ru_path.read_text(encoding="utf-8")
ru = ru.replace("        if (targetLang !== 'RU') return;\n        ", "        ")
ru = ru.replace('data-lang="EN" title="Скоро"', 'data-lang="EN"')
ru = ru.replace('data-lang="AM" title="Скоро"', 'data-lang="AM"')
ru_path.write_text(ru, encoding="utf-8")
print("Updated RU lang switcher")
