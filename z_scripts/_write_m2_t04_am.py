# -*- coding: utf-8 -*-
from pathlib import Path
import re

body = """      <h1>Մոդուլ 2: Algorithms &amp; Data Structure (առաջադրանքներ)</h1>
      <h2>«Գծային տվյալների կառուցվածքներ»<br><span style="font-size:20px;font-weight:400;color:var(--ink-soft);">Linear Data Structures</span></h2>

      <h3>Հարցեր</h3>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Հարց 1</div>
            <p class="task-text">Ի՞նչ է նշանակում «գծային» տվյալների կառուցվածք։ Թվարկեք դասի հիմնական տեսակները (զանգված, դինամիկ զանգված, կապակցված ցուցակ, ստեկ, հերթ, դեկ) և յուրաքանչյուրի համար նշեք մեկ բնորոշ գործողություն կամ մուտքի կարգապահություն։</p>
          </div>
          <span class="task-badge badge-theory">Հարց</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans1">Ցույց տալ պատասխանը</button>
        <div id="ans1" class="answer" role="region" aria-label="Պատասխան հարց 1">
          <strong>Պատասխան.</strong> Տարրերը դասավորված են հաջորդականությամբ. յուրաքանչյուրը (բացի ծայրերից) ունի նախորդ և հաջորդ՝ ըստ դիրքի/հղման։
          <ul>
            <li><strong>Զանգված</strong> —— մուտք ըստ ինդեքսի <code>O(1)</code>;</li>
            <li><strong>ArrayList</strong> —— աճ վերջում (ամորտիզացված <code>O(1)</code>);</li>
            <li><strong>LinkedList</strong> —— տեղադրում/հեռացում ծայրերում՝ հայտնի հանգույցի դեպքում;</li>
            <li><strong>Ստեկ</strong> —— LIFO (<code>push</code>/<code>pop</code>);</li>
            <li><strong>Հերթ</strong> —— FIFO (<code>offer</code>/<code>poll</code>);</li>
            <li><strong>Դեկ</strong> —— գործողություններ երկու ծայրերից։</li>
          </ul>
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Հարց 2</div>
            <p class="task-text">Ինչու՞ է <code>ArrayList</code>-ի վերջում <code>add</code>-ը համարվում ամորտիզացված <code>O(1)</code>, թեև երբեմն resize-ը արժե <code>O(n)</code>։ Ինչո՞վ է capacity-ն տարբերվում size-ից։</p>
          </div>
          <span class="task-badge badge-theory">Հարց</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans2">Ցույց տալ պատասխանը</button>
        <div id="ans2" class="answer" role="region" aria-label="Պատասխան հարց 2">
          <strong>Պատասխան.</strong> Ներսում սովորական զանգված է։ Երբ տեղ չկա, հատկացնում են ավելի մեծ զանգված և պատճենում տարրերը (<code>O(n)</code>), բայց դա հազվադեպ է։ <code>n</code> ավելացումների շարքում պատճենումների ընդհանուր արժեքը գծային է → միջինում մեկ գործողությանը <code>O(1)</code>։ <strong>size</strong> —— քանի տարր է իրականում զբաղեցված. <strong>capacity</strong> —— ներքին զանգվածի երկարությունը (պահուստ ապագա <code>add</code>-երի համար)։
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Հարց 3</div>
            <p class="task-text">Ինչու՞ է <code>LinkedList</code>-ում ըստ ինդեքսի մուտքը <code>get(i)</code> —— <code>O(n)</code>։ Ինչու՞ է <code>add(i, x)</code> կանչը նույնպես սովորաբար <code>O(n)</code>, թեև «տեղադրումը հղումով» էժան է։</p>
          </div>
          <span class="task-badge badge-theory">Հարց</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans3">Ցույց տալ պատասխանը</button>
        <div id="ans3" class="answer" role="region" aria-label="Պատասխան հարց 3">
          <strong>Պատասխան.</strong> Հասցեի բանաձև չկա. i-րդ հանգույցը գտնելու համար պետք է անցնել հղումներով։ Ինքը տեղադրումը <em>արդեն հայտնի</em> հանգույցից հետո —— <code>O(1)</code> է, բայց <code>add(i, x)</code>-ը նախ գտնում է այդ հանգույցը → որոնումը գերակշռում է և տալիս է <code>O(n)</code>։ Շահումը երևում է իտերատորով աշխատելիս, երբ դիրքն արդեն կա։
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Հարց 4</div>
            <p class="task-text">Բացատրեք LIFO-ի և FIFO-ի տարբերությունը։ Բերեք մեկ «կենցաղային» և մեկ «ծրագրային» օրինակ ստեկի և հերթի համար։ Ժամանակակից Java-ում ի՞նչ կառուցվածք են նախընտրում հնացած <code>Stack</code> դասի փոխարեն։</p>
          </div>
          <span class="task-badge badge-theory">Հարց</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans4">Ցույց տալ պատասխանը</button>
        <div id="ans4" class="answer" role="region" aria-label="Պատասխան հարց 4">
          <strong>Պատասխան.</strong>
          <ul>
            <li><strong>LIFO (ստեկ).</strong> ափսեների կույտ. փակագծերի ստուգում / DFS / call stack։</li>
            <li><strong>FIFO (հերթ).</strong> հերթ դրամարկղի մոտ. առաջադրանքների հերթ / BFS / հաղորդագրությունների բուֆեր։</li>
          </ul>
          <p style="margin-top:10px;"><code>Stack</code>-ի փոխարեն —— <code>ArrayDeque</code> (որպես ստեկ՝ <code>push</code>/<code>pop</code> կամ <code>addLast</code>/<code>removeLast</code>)։</p>
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Հարց 5</div>
            <p class="task-text">Ե՞րբ է խելամիտ ընտրել <code>ArrayList</code>, և ե՞րբ՝ հում զանգված կամ <code>ArrayDeque</code>։ Ինչու՞ է պրակտիկայում <code>ArrayList</code>-ը հաճախ ավելի արագ, քան <code>LinkedList</code>-ը, նույնիսկ այնտեղ, որտեղ Big O-ն «կողմն է» ցուցակի։</p>
          </div>
          <span class="task-badge badge-theory">Հարց</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans5">Ցույց տալ պատասխանը</button>
        <div id="ans5" class="answer" role="region" aria-label="Պատասխան հարց 5">
          <strong>Պատասխան.</strong>
          <ul>
            <li><strong>ArrayList</strong> —— հաճախակի մուտք ըստ ինդեքսի, աճ վերջում;</li>
            <li><strong>հում զանգված</strong> —— ֆիքսված չափ, պրիմիտիվներ առանց boxing-ի;</li>
            <li><strong>ArrayDeque</strong> —— ստեկ / հերթ / դեկ միաթել կոդում։</li>
          </ul>
          <p style="margin-top:10px;"><code>LinkedList</code>-ը թռչկոտում է heap-ով (cache miss) և ստեղծում է շատ փոքր հանգույցներ (ճնշում GC-ի վրա)։ Contiguous զանգվածը բարեկամ է CPU-ի կեշի հետ —— դրա համար <code>ArrayList</code>-ը հաճախ հաղթում է իրական տվյալների վրա։</p>
        </div>
      </div>

      <h3>Պրակտիկա —— գրել կոդ</h3>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Առաջադրանք 1</div>
            <p class="task-text">Իրականացրեք ամբողջ թվերի ստեկ զանգվածի վրա. մեթոդներ՝ <code>void push(int x)</code>, <code>int pop()</code>, <code>int peek()</code>, <code>boolean isEmpty()</code>։ Ներքին զանգվածի լցվելիս մեծացրեք capacity-ն (օրինակ՝ 2 անգամ)։ Ստուգեք. push 1,2,3 → peek → 3; pop → 3; pop → 2։</p>
          </div>
          <span class="task-badge badge-practice">Պրակտիկա</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans6">Ցույց տալ պատասխանը</button>
        <div id="ans6" class="answer" role="region" aria-label="Պատասխան առաջադրանք 1">
          <strong>Լուծման օրինակ.</strong>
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
            <div class="task-num">Առաջադրանք 2</div>
            <p class="task-text"><code>ArrayDeque</code>-ի վրա հիմնված <code>Queue&lt;String&gt;</code> օգտագործելով՝ մոդելավորեք սպասարկում. հերթ են մտնում <code>"A"</code>, <code>"B"</code>, <code>"C"</code>։ Քանի դեռ հերթը դատարկ չէ —— <code>poll</code> արեք և տպեք տարրը։ Ի՞նչ ելքի կարգ կստանաք և ինչու՞։</p>
          </div>
          <span class="task-badge badge-practice">Պրակտիկա</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans7">Ցույց տալ պատասխանը</button>
        <div id="ans7" class="answer" role="region" aria-label="Պատասխան առաջադրանք 2">
          <strong>Լուծման օրինակ.</strong>
<pre><code class="language-java">Queue&lt;String&gt; q = new ArrayDeque&lt;&gt;();
q.offer("A");
q.offer("B");
q.offer("C");
while (!q.isEmpty()) {
    System.out.println(q.poll());
}
// A, ապա B, ապա C —— FIFO</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Առաջադրանք 3</div>
            <p class="task-text">Գրեք <code>void reverse(Deque&lt;Integer&gt; stack)</code> մեթոդ, որը շրջում է ստեկը <em>տեղում</em>՝ օգտագործելով միայն մեկ լրացուցիչ հերթ (<code>Queue</code>) կամ երկրորդ ստեկ (ձեր ընտրությամբ)։ Ցույց տվեք հերթով տարբերակը։</p>
          </div>
          <span class="task-badge badge-practice">Պրակտիկա</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans8">Ցույց տալ պատասխանը</button>
        <div id="ans8" class="answer" role="region" aria-label="Պատասխան առաջադրանք 3">
          <strong>Լուծման օրինակ</strong> (ստեկ = <code>ArrayDeque</code>, գագաթ —— <code>peekLast</code>/<code>pollLast</code>).
<pre><code class="language-java">static void reverse(Deque&lt;Integer&gt; stack) {
    Queue&lt;Integer&gt; q = new ArrayDeque&lt;&gt;();
    while (!stack.isEmpty()) q.offer(stack.pollLast());
    while (!q.isEmpty()) stack.addLast(q.poll());
}</code></pre>
          <p style="margin-top:10px;">Գաղափար. գագաթից հանելով հերթ (FIFO), ապա վերադարձնելով ստեկ —— փոխում ենք կարգը։</p>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Առաջադրանք 4</div>
            <p class="task-text">Տրված է <code>ArrayList&lt;Integer&gt;</code>։ Գրեք <code>int removeAllValue(List&lt;Integer&gt; list, int x)</code> —— հեռացնել <code>x</code>-ի բոլոր հանդիպումները և վերադարձնել, քանիսն են հեռացվել։ Նոր ցուցակ մի ստեղծեք. աշխատեք նույնի հետ (կարելի է իտերատորով կամ զգույշ տեղափոխմամբ)։</p>
          </div>
          <span class="task-badge badge-practice">Պրակտիկա</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans9">Ցույց տալ պատասխանը</button>
        <div id="ans9" class="answer" role="region" aria-label="Պատասխան առաջադրանք 4">
          <strong>Լուծման օրինակ</strong> (երկու ցուցիչ —— առանց «անցքերի» և ավելորդ տեղաշարժերի).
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

      <h3>Հորինիր ալգորիթմ և գրիր կոդ</h3>

      <div class="task task-algo">
        <div class="task-header">
          <div>
            <div class="task-num">Առաջադրանք 5</div>
            <p class="task-text"><strong>Պայման.</strong> ստուգել՝ ճի՞շտ են դասավորված փակագծերը միայն <code>()[]{}</code> պարունակող տողում։ Դատարկ տողը կոռեկտ է։ Օգտագործեք ստեկ։</p>
            <p class="task-text">Օրինակներ. <code>"([]){}"</code> → <code>true</code>; <code>"([)]"</code> → <code>false</code>; <code>"((("</code> → <code>false</code>։</p>
            <p class="task-text">Գրեք <code>boolean isBalanced(String s)</code>։</p>
          </div>
          <span class="task-badge badge-algo">Ալգորիթմ</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans10">Ցույց տալ պատասխանը</button>
        <div id="ans10" class="answer" role="region" aria-label="Պատասխան առաջադրանք 5">
          <p><strong>Գաղափար.</strong> բացող → push; փակող → pop և զույգի համեմատում. վերջում ստեկը պետք է դատարկ լինի։</p>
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
            <div class="task-num">Առաջադրանք 6</div>
            <p class="task-text"><strong>Պայման.</strong> «զննարկչի պատմություն» —— երկու գործողություն. անցում URL և «հետ»։ Իրականացրեք դաս՝ <code>void visit(String url)</code>, <code>String back()</code>, <code>String current()</code> մեթոդներով։ <code>visit</code>-ի ժամանակ ընթացիկ էջը գնում է «հետ» ստեկ. <code>back</code>-ը վերադարձնում է նախորդը (եթե կա)։ Բավական է մեկ հետ ստեկ + current դաշտ։</p>
          </div>
          <span class="task-badge badge-algo">Ալգորիթմ</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans11">Ցույց տալ պատասխանը</button>
        <div id="ans11" class="answer" role="region" aria-label="Պատասխան առաջադրանք 6">
          <p><strong>Գաղափար.</strong> ստեկի LIFO-ն բնականորեն մոդելավորում է «ընթացիկից առաջ վերջին այցելվածը»։</p>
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
            <div class="task-num">Առաջադրանք 7</div>
            <p class="task-text"><strong>Պայման.</strong> տրված է ամբողջ թվերի զանգված <code>temps</code> —— օրական ջերմաստիճաններ։ Յուրաքանչյուր օրվա համար գտնել, քանի օրից կդառնա <em>խիստ ավելի տաք</em>. եթե այդպիսի օր չկա —— <code>0</code>։ Պետք է ալգորիթմ ավելի լավ, քան նաիվ <code>O(n²)</code>. օգտագործեք ինդեքսների ստեկ (դասական «next greater» խնդիր)։</p>
            <p class="task-text">Օրինակ. <code>{73, 74, 75, 71, 69, 72, 76, 73}</code> → <code>{1, 1, 4, 2, 1, 1, 0, 0}</code>։</p>
            <p class="task-text">Գրեք <code>int[] dailyTemperatures(int[] temps)</code>։</p>
          </div>
          <span class="task-badge badge-algo">Ալգորիթմ</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans12">Ցույց տալ պատասխանը</button>
        <div id="ans12" class="answer" role="region" aria-label="Պատասխան առաջադրանք 7">
          <p><strong>Գաղափար.</strong> մոնոտոն նվազող ինդեքսների ստեկ. քանի դեռ ընթացիկ ջերմաստիճանը բարձր է գագաթից —— փակում ենք սպասումը և գրում օրերի տարբերությունը։</p>
<pre><code class="language-java">static int[] dailyTemperatures(int[] temps) {
    int n = temps.length;
    int[] ans = new int[n];
    Deque&lt;Integer&gt; st = new ArrayDeque&lt;&gt;(); // ինդեքսներ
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

out = Path(__file__).with_name("_m2_t04_am_body.html")
out.write_text(body, encoding="utf-8")

text = out.read_text(encoding="utf-8")
ans_ids = re.findall(r'id="ans(\d+)"', text)
task_count = len(re.findall(r'class="task ', text))
fffd = text.count("\ufffd")
print("char_count:", len(text))
print("task_count:", task_count)
print("ans_ids:", ",".join(ans_ids))
print("fffd_count:", fffd)
