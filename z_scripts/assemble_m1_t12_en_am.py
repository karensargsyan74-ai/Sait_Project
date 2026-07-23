# -*- coding: utf-8 -*-
"""Assemble EN/AM tasks for M1 L12 Optional Specifiers from L11 shells."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "Tasks" / "001 Java programming language"

EN_SRC = BASE / "EN" / "11_methods_tasks_EN.html"
AM_SRC = BASE / "AM" / "11_methods_tasks_AM.html"
EN_OUT = BASE / "EN" / "12_optional_specifiers_tasks_EN.html"
AM_OUT = BASE / "AM" / "12_optional_specifiers_tasks_AM.html"

EN_BODY = r"""
      <h1>Module 1: Java Programming Language (Tasks)</h1>
      <h2>Optional Specifiers<br><span style="font-size:20px;font-weight:400;color:var(--ink-soft);">Additional modifiers in Java</span></h2>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Question 1</div>
            <p class="task-text">How do the modifiers in this topic differ from access modifiers? List at least five “non-access” specifiers from the lesson.</p>
          </div>
          <span class="task-badge badge-theory">Question</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans1">Show answer</button>
        <div id="ans1" class="answer" role="region" aria-label="Answer to question 1">
          <strong>Answer:</strong> Access modifiers (<code>public</code>/<code>private</code>/<code>protected</code>) answer “who can see the member.” The others change <em>behavior</em>: <code>final</code>, <code>static</code>, <code>abstract</code>, <code>synchronized</code>, <code>transient</code>, <code>volatile</code>, <code>native</code>, <code>strictfp</code>.
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Question 2</div>
            <p class="task-text">What does <code>final</code> mean for a variable, a method, and a class? Explain the nuance: why does <code>final List&lt;String&gt; list = new ArrayList&lt;&gt;();</code> still allow <code>list.add("x")</code>, but forbid <code>list = new ArrayList&lt;&gt;()</code>?</p>
          </div>
          <span class="task-badge badge-theory">Question</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans2">Show answer</button>
        <div id="ans2" class="answer" role="region" aria-label="Answer to question 2">
          <strong>Answer:</strong> Variable — assign once; method — cannot override; class — cannot extend. For a reference, <code>final</code> forbids <strong>reassigning the reference</strong>, but does not forbid changing the <strong>object’s state</strong> (<code>add</code> mutates the list, not the reference itself).
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Question 3</div>
            <p class="task-text">Why can’t you combine <code>abstract</code> with <code>final</code>, with <code>static</code>, and with <code>private</code>? Briefly explain each conflict.</p>
          </div>
          <span class="task-badge badge-theory">Question</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans3">Show answer</button>
        <div id="ans3" class="answer" role="region" aria-label="Answer to question 3">
          <strong>Answer:</strong>
          <ul>
            <li><code>abstract</code> + <code>final</code> — abstract requires inheritance/override; final forbids it;</li>
            <li><code>abstract</code> + <code>static</code> — static does not take part in polymorphic override;</li>
            <li><code>abstract</code> + <code>private</code> — private is invisible to subclasses, so override is impossible.</li>
          </ul>
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Question 4</div>
            <p class="task-text">How does <code>synchronized</code> differ from <code>volatile</code>? Why is <code>volatile int counter; counter++</code> still unsafe under multithreading?</p>
          </div>
          <span class="task-badge badge-theory">Question</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans4">Show answer</button>
        <div id="ans4" class="answer" role="region" aria-label="Answer to question 4">
          <strong>Answer:</strong> <code>synchronized</code> provides mutual exclusion (one thread in the critical section) — about atomicity of a code region. <code>volatile</code> is about <strong>visibility</strong> of reads/writes across threads, not about atomicity of compound operations. <code>counter++</code> = read + add + write; <code>volatile</code> does not glue those steps together → a race condition is possible. Use <code>synchronized</code> or <code>AtomicInteger</code>.
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Question 5</div>
            <p class="task-text">What is <code>transient</code> for? Give one typical example of a field that makes sense to mark <code>transient</code>. How does <code>native</code> differ from a regular method?</p>
          </div>
          <span class="task-badge badge-theory">Question</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans5">Show answer</button>
        <div id="ans5" class="answer" role="region" aria-label="Answer to question 5">
          <strong>Answer:</strong> <code>transient</code> — the field is not written during serialization (password, cache, socket, <code>Connection</code>). <code>native</code> — the method body is not Java; it lives in an external library via JNI (usually C/C++).
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Task 1</div>
            <p class="task-text">Write a class <code>Config</code> with <code>public static final int MAX_CONNECTIONS = 10;</code> and a method <code>static void printMax()</code> that prints that value. In <code>main</code>, call <code>printMax</code> without creating an object.</p>
          </div>
          <span class="task-badge badge-practice">Practice</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans6">Show answer</button>
        <div id="ans6" class="answer" role="region" aria-label="Answer to task 1">
          <strong>Example solution:</strong>
<pre><code class="language-java">class Config {
    public static final int MAX_CONNECTIONS = 10;

    static void printMax() {
        System.out.println(MAX_CONNECTIONS);
    }

    public static void main(String[] args) {
        Config.printMax();
    }
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Task 2</div>
            <p class="task-text">Given the code below. What compiles and what does not? Fix the errors with minimal changes, keeping the idea “the reference is immutable, the list contents can change.”</p>
<pre><code class="language-java">final List&lt;String&gt; names = new ArrayList&lt;&gt;();
names.add("Ann");
names = new ArrayList&lt;&gt;();
names.add("Bob");</code></pre>
          </div>
          <span class="task-badge badge-practice">Practice</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans7">Show answer</button>
        <div id="ans7" class="answer" role="region" aria-label="Answer to task 2">
          <strong>Answer:</strong> <code>names.add(...)</code> — OK; <code>names = new ArrayList&lt;&gt;()</code> — compile error. Fixed fragment:
<pre><code class="language-java">final List&lt;String&gt; names = new ArrayList&lt;&gt;();
names.add("Ann");
names.add("Bob");</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Task 3</div>
            <p class="task-text">Write an <code>abstract class Animal</code> with <code>abstract void speak()</code> and a concrete class <code>Dog</code> that implements <code>speak</code> (prints <code>"woof"</code>). In <code>main</code>, create <code>Animal a = new Dog();</code> and call <code>speak</code>.</p>
          </div>
          <span class="task-badge badge-practice">Practice</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans8">Show answer</button>
        <div id="ans8" class="answer" role="region" aria-label="Answer to task 3">
          <strong>Example solution:</strong>
<pre><code class="language-java">abstract class Animal {
    abstract void speak();
}

class Dog extends Animal {
    @Override
    void speak() {
        System.out.println("woof");
    }
}

public class Demo {
    public static void main(String[] args) {
        Animal a = new Dog();
        a.speak();
    }
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Task 4</div>
            <p class="task-text">Write a class <code>Counter</code> with a field <code>private int count</code> and a method <code>public synchronized void increment()</code> that does <code>count++</code>. Add <code>int get()</code>. (You don’t need to create threads — a correct signature is enough.)</p>
          </div>
          <span class="task-badge badge-practice">Practice</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans9">Show answer</button>
        <div id="ans9" class="answer" role="region" aria-label="Answer to task 4">
          <strong>Example solution:</strong>
<pre><code class="language-java">class Counter {
    private int count;

    public synchronized void increment() {
        count++;
    }

    public int get() {
        return count;
    }
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Task 5</div>
            <p class="task-text">Write a class <code>UserSession</code> that implements <code>Serializable</code>, with fields <code>String login</code> and <code>transient String password</code>. Explain in a comment why the password is <code>transient</code>.</p>
          </div>
          <span class="task-badge badge-practice">Practice</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans10">Show answer</button>
        <div id="ans10" class="answer" role="region" aria-label="Answer to task 5">
          <strong>Example solution:</strong>
<pre><code class="language-java">import java.io.Serializable;

class UserSession implements Serializable {
    String login;
    // do not persist on serialization — secret / not needed in a snapshot
    transient String password;

    UserSession(String login, String password) {
        this.login = login;
        this.password = password;
    }
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Task 6</div>
            <p class="task-text">Write a class <code>Worker</code> with a field <code>private volatile boolean running = true</code>, a method <code>void stop()</code> (<code>running = false</code>), and a method <code>void runLoop()</code> with the loop <code>while (running) { /* work */ }</code>. Briefly in a comment: why <code>volatile</code> is used here.</p>
          </div>
          <span class="task-badge badge-practice">Practice</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans11">Show answer</button>
        <div id="ans11" class="answer" role="region" aria-label="Answer to task 6">
          <strong>Example solution:</strong>
<pre><code class="language-java">class Worker {
    // volatile: another thread will see stop() without “sticking” in a cache
    private volatile boolean running = true;

    void stop() {
        running = false;
    }

    void runLoop() {
        while (running) {
            // work...
        }
    }
}</code></pre>
        </div>
      </div>
"""

AM_BODY = r"""
      <h1>Մոդուլ 1: Java Programming Language (Առաջադրանքներ)</h1>
      <h2>Java-ի լրացուցիչ մոդիֆիկատորները<br><span style="font-size:20px;font-weight:400;color:var(--ink-soft);">Optional Specifiers</span></h2>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Հարց 1</div>
            <p class="task-text">Ինչո՞վ են այս թեմայի մոդիֆիկատորները տարբերվում մուտքի մոդիֆիկատորներից։ Թվարկեք դասից առնվազն հինգ «մուտքի հետ չկապված» սպեցիֆիկատոր։</p>
          </div>
          <span class="task-badge badge-theory">Հարց</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans1">Ցույց տալ պատասխանը</button>
        <div id="ans1" class="answer" role="region" aria-label="Պատասխան 1-ին հարցին">
          <strong>Պատասխան.</strong> Մուտքի մոդիֆիկատորները (<code>public</code>/<code>private</code>/<code>protected</code>) պատասխանում են «ո՞վ է տեսնում անդամը» հարցին։ Մնացածները փոխում են <em>վարքագիծը</em>. <code>final</code>, <code>static</code>, <code>abstract</code>, <code>synchronized</code>, <code>transient</code>, <code>volatile</code>, <code>native</code>, <code>strictfp</code>։
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Հարց 2</div>
            <p class="task-text">Ի՞նչ է նշանակում <code>final</code>-ը փոփոխականի, մեթոդի և դասի համար։ Բացատրեք նրբությունը. ինչու՞ <code>final List&lt;String&gt; list = new ArrayList&lt;&gt;();</code>-ը դեռ թույլ է տալիս <code>list.add("x")</code>, բայց արգելում է <code>list = new ArrayList&lt;&gt;()</code>-ը։</p>
          </div>
          <span class="task-badge badge-theory">Հարց</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans2">Ցույց տալ պատասխանը</button>
        <div id="ans2" class="answer" role="region" aria-label="Պատասխան 2-րդ հարցին">
          <strong>Պատասխան.</strong> Փոփոխական — վերագրել մեկ անգամ. մեթոդ — չի կարելի override անել. դաս — չի կարելի extends անել։ Հղման համար <code>final</code>-ը արգելում է <strong>հղումը վերանշանակել</strong>, բայց չի արգելում փոխել <strong>օբյեկտի վիճակը</strong> (<code>add</code>-ը փոխում է ցուցակը, ոչ թե ինքը հղումը)։
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Հարց 3</div>
            <p class="task-text">Ինչու՞ չի կարելի համատեղել <code>abstract</code>-ը <code>final</code>-ի, <code>static</code>-ի և <code>private</code>-ի հետ։ Կարճ՝ յուրաքանչյուր հակասության իմաստը։</p>
          </div>
          <span class="task-badge badge-theory">Հարց</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans3">Ցույց տալ պատասխանը</button>
        <div id="ans3" class="answer" role="region" aria-label="Պատասխան 3-րդ հարցին">
          <strong>Պատասխան.</strong>
          <ul>
            <li><code>abstract</code> + <code>final</code> — abstract-ը պահանջում է ժառանգում/override, final-ը դա արգելում է.</li>
            <li><code>abstract</code> + <code>static</code> — static-ը չի մասնակցում պոլիմորֆ override-ին.</li>
            <li><code>abstract</code> + <code>private</code> — private-ը ժառանգներին տեսանելի չէ, override-ը անհնար է։</li>
          </ul>
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Հարց 4</div>
            <p class="task-text">Ինչո՞վ է <code>synchronized</code>-ը տարբերվում <code>volatile</code>-ից։ Ինչու՞ <code>volatile int counter; counter++</code>-ը բազմաթելային միջավայրում դեռ անվտանգ չէ։</p>
          </div>
          <span class="task-badge badge-theory">Հարց</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans4">Ցույց տալ պատասխանը</button>
        <div id="ans4" class="answer" role="region" aria-label="Պատասխան 4-րդ հարցին">
          <strong>Պատասխան.</strong> <code>synchronized</code>-ը տալիս է փոխադարձ բացառում (մեկ թել բլոկում) — կոդի հատվածի ատոմայնության մասին է։ <code>volatile</code>-ը թելերի միջև ընթերցման/գրառման <strong>տեսանելիության</strong> մասին է, ոչ թե բաղադրյալ գործողությունների ատոմայնության։ <code>counter++</code> = read + add + write. <code>volatile</code>-ը այդ քայլերը չի միավորում → հնարավոր է race condition։ Պետք են <code>synchronized</code> կամ <code>AtomicInteger</code>։
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Հարց 5</div>
            <p class="task-text">Ինչի՞ համար է <code>transient</code>-ը։ Բերեք մեկ տիպիկ օրինակ դաշտի, որը տրամաբանական է նշել <code>transient</code>։ Ինչո՞վ է <code>native</code>-ը տարբերվում սովորական մեթոդից։</p>
          </div>
          <span class="task-badge badge-theory">Հարց</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans5">Ցույց տալ պատասխանը</button>
        <div id="ans5" class="answer" role="region" aria-label="Պատասխան 5-րդ հարցին">
          <strong>Պատասխան.</strong> <code>transient</code> — դաշտը չի գրվում սերիալիզացիայի ժամանակ (գաղտնաբառ, քեշ, սոկետ, <code>Connection</code>)։ <code>native</code> — մեթոդի մարմինը Java չէ, այլ արտաքին գրադարանում՝ JNI-ով (սովորաբար C/C++)։
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Առաջադրանք 1</div>
            <p class="task-text">Գրեք <code>Config</code> դաս՝ <code>public static final int MAX_CONNECTIONS = 10;</code> դաշտով և <code>static void printMax()</code> մեթոդով, որը տպում է այդ արժեքը։ <code>main</code>-ում կանչեք <code>printMax</code>-ը առանց օբյեկտ ստեղծելու։</p>
          </div>
          <span class="task-badge badge-practice">Պրակտիկա</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans6">Ցույց տալ պատասխանը</button>
        <div id="ans6" class="answer" role="region" aria-label="Պատասխան 1-ին առաջադրանքին">
          <strong>Օրինակ լուծում.</strong>
<pre><code class="language-java">class Config {
    public static final int MAX_CONNECTIONS = 10;

    static void printMax() {
        System.out.println(MAX_CONNECTIONS);
    }

    public static void main(String[] args) {
        Config.printMax();
    }
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Առաջադրանք 2</div>
            <p class="task-text">Տրված է կոդը։ Ի՞նչն է կոմպիլյացվում, և ի՞նչը՝ ոչ։ Ուղղեք սխալները նվազագույն փոփոխություններով՝ պահելով գաղափարը «հղումը անփոփոխ է, ցուցակի պարունակությունը կարելի է փոխել»։</p>
<pre><code class="language-java">final List&lt;String&gt; names = new ArrayList&lt;&gt;();
names.add("Ann");
names = new ArrayList&lt;&gt;();
names.add("Bob");</code></pre>
          </div>
          <span class="task-badge badge-practice">Պրակտիկա</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans7">Ցույց տալ պատասխանը</button>
        <div id="ans7" class="answer" role="region" aria-label="Պատասխան 2-րդ առաջադրանքին">
          <strong>Պատասխան.</strong> <code>names.add(...)</code> — OK. <code>names = new ArrayList&lt;&gt;()</code> — կոմպիլյացիայի սխալ։ Ուղղված հատված.
<pre><code class="language-java">final List&lt;String&gt; names = new ArrayList&lt;&gt;();
names.add("Ann");
names.add("Bob");</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Առաջադրանք 3</div>
            <p class="task-text">Գրեք <code>abstract class Animal</code>՝ <code>abstract void speak()</code>-ով, և կոնկրետ <code>Dog</code> դաս, որը իրականացնում է <code>speak</code>-ը (տպում է <code>"woof"</code>)։ <code>main</code>-ում ստեղծեք <code>Animal a = new Dog();</code> և կանչեք <code>speak</code>։</p>
          </div>
          <span class="task-badge badge-practice">Պրակտիկա</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans8">Ցույց տալ պատասխանը</button>
        <div id="ans8" class="answer" role="region" aria-label="Պատասխան 3-րդ առաջադրանքին">
          <strong>Օրինակ լուծում.</strong>
<pre><code class="language-java">abstract class Animal {
    abstract void speak();
}

class Dog extends Animal {
    @Override
    void speak() {
        System.out.println("woof");
    }
}

public class Demo {
    public static void main(String[] args) {
        Animal a = new Dog();
        a.speak();
    }
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Առաջադրանք 4</div>
            <p class="task-text">Գրեք <code>Counter</code> դաս՝ <code>private int count</code> դաշտով և <code>public synchronized void increment()</code> մեթոդով, որը անում է <code>count++</code>։ Ավելացրեք <code>int get()</code>։ (Թելեր ստեղծել պարտադիր չէ — բավական է ճիշտ ստորագրությունը։)</p>
          </div>
          <span class="task-badge badge-practice">Պրակտիկա</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans9">Ցույց տալ պատասխանը</button>
        <div id="ans9" class="answer" role="region" aria-label="Պատասխան 4-րդ առաջադրանքին">
          <strong>Օրինակ լուծում.</strong>
<pre><code class="language-java">class Counter {
    private int count;

    public synchronized void increment() {
        count++;
    }

    public int get() {
        return count;
    }
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Առաջադրանք 5</div>
            <p class="task-text">Գրեք <code>UserSession</code> դաս, որը իրականացնում է <code>Serializable</code>, դաշտերով <code>String login</code> և <code>transient String password</code>։ Մեկնաբանության մեջ բացատրեք, ինչու է գաղտնաբառը <code>transient</code>։</p>
          </div>
          <span class="task-badge badge-practice">Պրակտիկա</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans10">Ցույց տալ պատասխանը</button>
        <div id="ans10" class="answer" role="region" aria-label="Պատասխան 5-րդ առաջադրանքին">
          <strong>Օրինակ լուծում.</strong>
<pre><code class="language-java">import java.io.Serializable;

class UserSession implements Serializable {
    String login;
    // չպահել սերիալիզացիայի ժամանակ — գաղտնիք / snapshot-ում պետք չէ
    transient String password;

    UserSession(String login, String password) {
        this.login = login;
        this.password = password;
    }
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Առաջադրանք 6</div>
            <p class="task-text">Գրեք <code>Worker</code> դաս՝ <code>private volatile boolean running = true</code> դաշտով, <code>void stop()</code> մեթոդով (<code>running = false</code>) և <code>void runLoop()</code> մեթոդով՝ <code>while (running) { /* work */ }</code> ցիկլով։ Կարճ մեկնաբանությամբ՝ ինչու է այստեղ <code>volatile</code>։</p>
          </div>
          <span class="task-badge badge-practice">Պրակտիկա</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans11">Ցույց տալ պատասխանը</button>
        <div id="ans11" class="answer" role="region" aria-label="Պատասխան 6-րդ առաջադրանքին">
          <strong>Օրինակ լուծում.</strong>
<pre><code class="language-java">class Worker {
    // volatile. այլ թելը կտեսնի stop()-ը՝ առանց քեշում «կպչելու»
    private volatile boolean running = true;

    void stop() {
        running = false;
    }

    void runLoop() {
        while (running) {
            // work...
        }
    }
}</code></pre>
        </div>
      </div>
"""


def assemble(src: Path, out: Path, body: str, old_title: str, new_title: str) -> None:
    text = src.read_text(encoding="utf-8")
    head = text[: text.index("<body>")]
    top_and_open = text[
        text.index("<body>") : text.index('<div class="lesson-card">')
        + len('<div class="lesson-card">')
    ]
    script = text[text.index("  <script>") :]
    html = (
        head.replace(old_title, new_title)
        + top_and_open
        + "\n"
        + body.rstrip()
        + "\n    </div>\n  </div>\n\n"
        + script
    )
    if "\ufffd" in html:
        raise SystemExit(f"U+FFFD in {out.name}")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print(f"OK {out.name} tasks=", html.count('class="task '))


assemble(EN_SRC, EN_OUT, EN_BODY, "Tasks — Methods", "Tasks — Optional Specifiers")
assemble(
    AM_SRC,
    AM_OUT,
    AM_BODY,
    "Առաջադրանքներ — Մեթոդներ Java-ում",
    "Առաջադրանքներ — Optional Specifiers",
)
