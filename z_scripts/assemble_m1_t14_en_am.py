# -*- coding: utf-8 -*-
"""Assemble EN/AM tasks for M1 L14 Exceptions from L13 shells."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "Tasks" / "001 Java programming language"

EN_SRC = BASE / "EN" / "13_class_types_tasks_EN.html"
AM_SRC = BASE / "AM" / "13_class_types_tasks_AM.html"
EN_OUT = BASE / "EN" / "14_exceptions_tasks_EN.html"
AM_OUT = BASE / "AM" / "14_exceptions_tasks_AM.html"

EN_BODY = r"""
      <h1>Module 1: Java Programming Language (Tasks)</h1>
      <h2>Exceptions in Java<br><span style="font-size:20px;font-weight:400;color:var(--ink-soft);">Exceptions</span></h2>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Question 1</div>
            <p class="task-text">What is an exception? Briefly describe the hierarchy: <code>Throwable</code>, <code>Error</code>, <code>Exception</code>, <code>RuntimeException</code>. Why is <code>Error</code> usually not caught in business code?</p>
          </div>
          <span class="task-badge badge-theory">Question</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans1">Show answer</button>
        <div id="ans1" class="answer" role="region" aria-label="Answer to question 1">
          <strong>Answer:</strong> An exception is an object representing an error / abnormal situation; if unhandled it “bubbles” up the stack and may terminate the program (stack trace). <code>Throwable</code> → <code>Error</code> (serious JVM failures: OOM, StackOverflow) and <code>Exception</code> (handleable situations). Inside <code>Exception</code>: <code>RuntimeException</code> (unchecked) and the rest (checked, e.g. <code>IOException</code>). An application usually cannot meaningfully “fix” an <code>Error</code> — catching them in ordinary code is not recommended.
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Question 2</div>
            <p class="task-text">How do checked exceptions differ from unchecked ones? What does the compiler require for checked exceptions? Give one example of each and the typical meaning (“external resource” vs “bug”).</p>
          </div>
          <span class="task-badge badge-theory">Question</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans2">Show answer</button>
        <div id="ans2" class="answer" role="region" aria-label="Answer to question 2">
          <strong>Answer:</strong> Checked — the compiler requires <code>try-catch</code> or <code>throws</code> (otherwise a compile error): <code>IOException</code>, <code>SQLException</code> — often failures of external resources. Unchecked — subclasses of <code>RuntimeException</code>; declaring/catching is optional: <code>NullPointerException</code>, <code>ArithmeticException</code>, <code>IllegalArgumentException</code> — usually programming bugs.
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Question 3</div>
            <p class="task-text">Describe the order of <code>try</code> / <code>catch</code> / <code>finally</code>. When does <code>finally</code> run? Why must a broader <code>catch (Exception e)</code> come last? What does multi-catch (<code>A | B</code>) give you?</p>
          </div>
          <span class="task-badge badge-theory">Question</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans3">Show answer</button>
        <div id="ans3" class="answer" role="region" aria-label="Answer to question 3">
          <strong>Answer:</strong> First <code>try</code>; on a matching exception — the first matching <code>catch</code> top to bottom; <code>finally</code> runs almost always (exception or not; exception: <code>System.exit</code>). A broad <code>Exception</code> would catch everything before more specific types if placed first — so narrow types first, then general ones. Multi-catch — one handler for several types with the same logic.
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Question 4</div>
            <p class="task-text">How does <code>throw</code> differ from <code>throws</code>? When must the caller handle or redeclare a checked exception?</p>
          </div>
          <span class="task-badge badge-theory">Question</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans4">Show answer</button>
        <div id="ans4" class="answer" role="region" aria-label="Answer to question 4">
          <strong>Answer:</strong> <code>throw</code> — an operator that <strong>throws</strong> an exception right now. <code>throws</code> — part of the signature: the method <strong>may</strong> throw the listed (usually checked) exceptions. If a method declares <code>throws IOException</code> (or creates a checked exception inside), the caller must either catch it or also declare <code>throws</code>.
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Question 5</div>
            <p class="task-text">What is <code>try-with-resources</code> for? Which interface must the resource implement? From which class should you extend a custom checked exception, and from which — an unchecked one? Briefly: when to choose which?</p>
          </div>
          <span class="task-badge badge-theory">Question</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans5">Show answer</button>
        <div id="ans5" class="answer" role="region" aria-label="Answer to question 5">
          <strong>Answer:</strong> <code>try-with-resources</code> automatically calls <code>close()</code> on the resource (<code>AutoCloseable</code>/<code>Closeable</code>), even if an exception occurs — without a manual <code>finally</code>. Custom checked — extend <code>Exception</code> (if the caller <strong>should</strong> be able to handle and continue). Unchecked — extend <code>RuntimeException</code> (a bug / situation you usually don’t “fix” with an ordinary catch in the business flow).
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Task 1</div>
            <p class="task-text">Write a method <code>static int divide(int a, int b)</code> that returns <code>a / b</code>. In <code>main</code>, call <code>divide(10, 0)</code> inside <code>try-catch</code>: catch <code>ArithmeticException</code>, print the exception message, and in <code>finally</code> print <code>"done"</code>.</p>
          </div>
          <span class="task-badge badge-practice">Practice</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans6">Show answer</button>
        <div id="ans6" class="answer" role="region" aria-label="Answer to task 1">
          <strong>Example solution:</strong>
<pre><code class="language-java">public class Demo {
    static int divide(int a, int b) {
        return a / b;
    }

    public static void main(String[] args) {
        try {
            System.out.println(divide(10, 0));
        } catch (ArithmeticException e) {
            System.out.println("Division error: " + e.getMessage());
        } finally {
            System.out.println("done");
        }
    }
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Task 2</div>
            <p class="task-text">Write a method <code>void setAge(int age)</code>: if <code>age &lt; 0</code>, throw <code>IllegalArgumentException</code> with a clear message; otherwise store the age in a field. In <code>main</code>, call it with <code>-1</code> and catch the exception.</p>
          </div>
          <span class="task-badge badge-practice">Practice</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans7">Show answer</button>
        <div id="ans7" class="answer" role="region" aria-label="Answer to task 2">
          <strong>Example solution:</strong>
<pre><code class="language-java">class Person {
    private int age;

    void setAge(int age) {
        if (age &lt; 0) {
            throw new IllegalArgumentException("Age cannot be negative");
        }
        this.age = age;
    }
}

public class Demo {
    public static void main(String[] args) {
        Person p = new Person();
        try {
            p.setAge(-1);
        } catch (IllegalArgumentException e) {
            System.out.println(e.getMessage());
        }
    }
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Task 3</div>
            <p class="task-text">In one <code>try</code>, perform two risky actions (e.g. division by zero and an out-of-bounds array access — you may switch them via a flag or two separate calls). Handle <code>ArithmeticException</code> and <code>ArrayIndexOutOfBoundsException</code> in different <code>catch</code> blocks, and put a general <code>Exception</code> last. Then rewrite the two narrow catches as one multi-catch with the same message.</p>
          </div>
          <span class="task-badge badge-practice">Practice</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans8">Show answer</button>
        <div id="ans8" class="answer" role="region" aria-label="Answer to task 3">
          <strong>Example solution:</strong>
<pre><code class="language-java">public class Demo {
    static void risky(int mode) {
        int[] a = {1, 2, 3};
        if (mode == 1) {
            System.out.println(10 / 0);
        } else {
            System.out.println(a[5]);
        }
    }

    public static void main(String[] args) {
        // separate catch blocks
        try {
            risky(1);
        } catch (ArithmeticException e) {
            System.out.println("Arithmetic error");
        } catch (ArrayIndexOutOfBoundsException e) {
            System.out.println("Index out of bounds");
        } catch (Exception e) {
            System.out.println("Some other error");
        }

        // multi-catch
        try {
            risky(2);
        } catch (ArithmeticException | ArrayIndexOutOfBoundsException e) {
            System.out.println("One of two errors: " + e.getMessage());
        }
    }
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Task 4</div>
            <p class="task-text">Create a checked exception <code>InsufficientFundsException extends Exception</code> with a message constructor. Class <code>Account</code> with field <code>double balance</code> and method <code>void withdraw(double amount) throws InsufficientFundsException</code>: if <code>amount &gt; balance</code> — throw the exception, otherwise decrease the balance. In <code>main</code>, handle it.</p>
          </div>
          <span class="task-badge badge-practice">Practice</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans9">Show answer</button>
        <div id="ans9" class="answer" role="region" aria-label="Answer to task 4">
          <strong>Example solution:</strong>
<pre><code class="language-java">class InsufficientFundsException extends Exception {
    InsufficientFundsException(String message) {
        super(message);
    }
}

class Account {
    private double balance;

    Account(double balance) {
        this.balance = balance;
    }

    void withdraw(double amount) throws InsufficientFundsException {
        if (amount &gt; balance) {
            throw new InsufficientFundsException("Insufficient funds");
        }
        balance -= amount;
    }
}

public class Demo {
    public static void main(String[] args) {
        Account acc = new Account(100);
        try {
            acc.withdraw(150);
        } catch (InsufficientFundsException e) {
            System.out.println(e.getMessage());
        }
    }
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Task 5</div>
            <p class="task-text">Write a method <code>static void readFirstLine(String path) throws IOException</code> that opens a <code>BufferedReader</code> around a <code>FileReader</code> in <code>try-with-resources</code> and prints the first line of the file. In <code>main</code>, call it for a missing file and handle <code>IOException</code>.</p>
          </div>
          <span class="task-badge badge-practice">Practice</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans10">Show answer</button>
        <div id="ans10" class="answer" role="region" aria-label="Answer to task 5">
          <strong>Example solution:</strong>
<pre><code class="language-java">import java.io.BufferedReader;
import java.io.FileReader;
import java.io.IOException;

public class Demo {
    static void readFirstLine(String path) throws IOException {
        try (FileReader fr = new FileReader(path);
             BufferedReader br = new BufferedReader(fr)) {
            System.out.println(br.readLine());
        }
    }

    public static void main(String[] args) {
        try {
            readFirstLine("missing.txt");
        } catch (IOException e) {
            System.out.println("File read error");
        }
    }
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Task 6</div>
            <p class="task-text">Fix the antipattern: the method catches <code>IOException</code> and throws a new <code>RuntimeException</code> <em>without</em> passing the cause. Rewrite it so the original exception is passed as <code>cause</code>. Briefly in a comment: why this matters.</p>
<pre><code class="language-java">static void load() {
    try {
        throw new IOException("disk");
    } catch (IOException e) {
        throw new RuntimeException("Failed to load configuration");
    }
}</code></pre>
          </div>
          <span class="task-badge badge-practice">Practice</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans11">Show answer</button>
        <div id="ans11" class="answer" role="region" aria-label="Answer to task 6">
          <strong>Example solution:</strong>
<pre><code class="language-java">import java.io.IOException;

public class Demo {
    static void load() {
        try {
            throw new IOException("disk");
        } catch (IOException e) {
            // pass cause — the original error’s stack trace is not lost (Caused by: ...)
            throw new RuntimeException("Failed to load configuration", e);
        }
    }

    public static void main(String[] args) {
        try {
            load();
        } catch (RuntimeException e) {
            e.printStackTrace();
        }
    }
}</code></pre>
        </div>
      </div>
"""

AM_BODY = r"""
      <h1>Մոդուլ 1: Java Programming Language (Առաջադրանքներ)</h1>
      <h2>Ընդհատումները Java-ում<br><span style="font-size:20px;font-weight:400;color:var(--ink-soft);">Exceptions</span></h2>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Հարց 1</div>
            <p class="task-text">Ի՞նչ է բացառությունը (exception)։ Կարճ նկարագրեք հիերարխիան. <code>Throwable</code>, <code>Error</code>, <code>Exception</code>, <code>RuntimeException</code>։ Ինչու՞ <code>Error</code>-ը սովորաբար չի բռնվում բիզնես կոդում։</p>
          </div>
          <span class="task-badge badge-theory">Հարց</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans1">Ցույց տալ պատասխանը</button>
        <div id="ans1" class="answer" role="region" aria-label="Պատասխան 1-ին հարցին">
          <strong>Պատասխան.</strong> Բացառությունը սխալի/ոչ ստանդարտ իրավիճակի օբյեկտ է. առանց մշակման «բարձրանում է» ստեկով և կարող է ավարտել ծրագիրը (stack trace)։ <code>Throwable</code> → <code>Error</code> (JVM-ի լուրջ խափանումներ. OOM, StackOverflow) և <code>Exception</code> (մշակելի իրավիճակներ)։ <code>Exception</code>-ի ներսում. <code>RuntimeException</code> (unchecked) և մնացածը (checked, օր. <code>IOException</code>)։ <code>Error</code>-ը հավելվածը սովորաբար չի կարող իմաստալից «ուղղել» — սովորական կոդում բռնելը խորհուրդ չի տրվում։
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Հարց 2</div>
            <p class="task-text">Ինչո՞վ են checked բացառությունները տարբերվում unchecked-ից։ Ի՞նչ է պահանջում կոմպիլյատորը checked-ի համար։ Բերեք յուրաքանչյուրից մեկ օրինակ և տիպիկ իմաստը («արտաքին ռեսուրս» vs «բագ»)։</p>
          </div>
          <span class="task-badge badge-theory">Հարց</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans2">Ցույց տալ պատասխանը</button>
        <div id="ans2" class="answer" role="region" aria-label="Պատասխան 2-րդ հարցին">
          <strong>Պատասխան.</strong> Checked — կոմպիլյատորը պահանջում է <code>try-catch</code> կամ <code>throws</code> (հակառակ դեպքում՝ կոմպիլյացիայի սխալ). <code>IOException</code>, <code>SQLException</code> — հաճախ արտաքին ռեսուրսների ձախողումներ։ Unchecked — <code>RuntimeException</code>-ի ժառանգներ. հայտարարել/բռնել պարտադիր չէ. <code>NullPointerException</code>, <code>ArithmeticException</code>, <code>IllegalArgumentException</code> — սովորաբար ծրագրային սխալներ։
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Հարց 3</div>
            <p class="task-text">Նկարագրեք <code>try</code> / <code>catch</code> / <code>finally</code> հերթականությունը։ Ե՞րբ է կատարվում <code>finally</code>-ն։ Ինչու՞ ավելի ընդհանուր <code>catch (Exception e)</code>-ը պետք է լինի վերջում։ Ի՞նչ է տալիս multi-catch-ը (<code>A | B</code>)։</p>
          </div>
          <span class="task-badge badge-theory">Հարց</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans3">Ցույց տալ պատասխանը</button>
        <div id="ans3" class="answer" role="region" aria-label="Պատասխան 3-րդ հարցին">
          <strong>Պատասխան.</strong> Նախ <code>try</code>. համապատասխան բացառության դեպքում՝ վերևից ներքև առաջին հարմար <code>catch</code>-ը. <code>finally</code>-ն գրեթե միշտ է կատարվում (բացառությամբ կամ առանց. բացառություն՝ <code>System.exit</code>)։ Եթե ընդհանուր <code>Exception</code>-ը դնենք վերևում, այն կբռնի ամեն ինչ ավելի վաղ — ուստի նախ նեղ տիպեր, հետո ընդհանուր։ Multi-catch — նույն տրամաբանությամբ մի քանի տիպերի մեկ մշակիչ։
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Հարց 4</div>
            <p class="task-text">Ինչո՞վ է <code>throw</code>-ն տարբերվում <code>throws</code>-ից։ Ե՞րբ է կանչող կոդը պարտավոր մշակել կամ վերահայտարարել checked բացառությունը։</p>
          </div>
          <span class="task-badge badge-theory">Հարց</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans4">Ցույց տալ պատասխանը</button>
        <div id="ans4" class="answer" role="region" aria-label="Պատասխան 4-րդ հարցին">
          <strong>Պատասխան.</strong> <code>throw</code> — օպերատոր, որն <strong>այժմ նետում է</strong> բացառություն։ <code>throws</code> — ստորագրության մաս. մեթոդը <strong>կարող է</strong> նետել նշված (սովորաբար checked) բացառությունները։ Եթե մեթոդը հայտարարել է <code>throws IOException</code> (կամ ներսում ստեղծվում է checked), կանչողը պարտավոր է կամ բռնել, կամ նույնպես հայտարարել <code>throws</code>։
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Հարց 5</div>
            <p class="task-text">Ինչի՞ համար է <code>try-with-resources</code>-ը։ Ի՞նչ ինտերֆեյս պետք է իրականացնի ռեսուրսը։ Ո՞ր դասից ժառանգել սեփական checked բացառությունը, և ո՞րից՝ unchecked։ Կարճ՝ ե՞րբ որն ընտրել։</p>
          </div>
          <span class="task-badge badge-theory">Հարց</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans5">Ցույց տալ պատասխանը</button>
        <div id="ans5" class="answer" role="region" aria-label="Պատասխան 5-րդ հարցին">
          <strong>Պատասխան.</strong> <code>try-with-resources</code>-ը ավտոմատ կանչում է ռեսուրսի <code>close()</code>-ը (<code>AutoCloseable</code>/<code>Closeable</code>), նույնիսկ բացառության դեպքում — առանց ձեռքով <code>finally</code>-ի։ Սեփական checked — <code>Exception</code>-ից (եթե կանչողը <strong>պետք է</strong> կարողանա մշակել և շարունակել)։ Unchecked — <code>RuntimeException</code>-ից (բագ / իրավիճակ, որը սովորաբար չեն «բուժում» սովորական catch-ով բիզնես հոսքում)։
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Առաջադրանք 1</div>
            <p class="task-text">Գրեք <code>static int divide(int a, int b)</code> մեթոդ, որը վերադարձնում է <code>a / b</code>։ <code>main</code>-ում կանչեք <code>divide(10, 0)</code>՝ <code>try-catch</code>-ի ներսում. բռնեք <code>ArithmeticException</code>, տպեք բացառության հաղորդագրությունը, <code>finally</code>-ում տպեք <code>"done"</code>։</p>
          </div>
          <span class="task-badge badge-practice">Պրակտիկա</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans6">Ցույց տալ պատասխանը</button>
        <div id="ans6" class="answer" role="region" aria-label="Պատասխան 1-ին առաջադրանքին">
          <strong>Օրինակ լուծում.</strong>
<pre><code class="language-java">public class Demo {
    static int divide(int a, int b) {
        return a / b;
    }

    public static void main(String[] args) {
        try {
            System.out.println(divide(10, 0));
        } catch (ArithmeticException e) {
            System.out.println("Բաժանման սխալ. " + e.getMessage());
        } finally {
            System.out.println("done");
        }
    }
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Առաջադրանք 2</div>
            <p class="task-text">Գրեք <code>void setAge(int age)</code> մեթոդ. եթե <code>age &lt; 0</code>, նետեք <code>IllegalArgumentException</code> պարզ տեքստով, հակառակ դեպքում պահեք տարիքը դաշտում։ <code>main</code>-ում կանչեք <code>-1</code>-ով և բռնեք բացառությունը։</p>
          </div>
          <span class="task-badge badge-practice">Պրակտիկա</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans7">Ցույց տալ պատասխանը</button>
        <div id="ans7" class="answer" role="region" aria-label="Պատասխան 2-րդ առաջադրանքին">
          <strong>Օրինակ լուծում.</strong>
<pre><code class="language-java">class Person {
    private int age;

    void setAge(int age) {
        if (age &lt; 0) {
            throw new IllegalArgumentException("Տարիքը չի կարող բացասական լինել");
        }
        this.age = age;
    }
}

public class Demo {
    public static void main(String[] args) {
        Person p = new Person();
        try {
            p.setAge(-1);
        } catch (IllegalArgumentException e) {
            System.out.println(e.getMessage());
        }
    }
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Առաջադրանք 3</div>
            <p class="task-text">Մեկ <code>try</code>-ում կատարեք երկու ռիսկային գործողություն (օր. բաժանում զրոյի և զանգվածի գոյություն չունեցող ինդեքս — կարող եք փոխանջատել դրոշակով կամ երկու առանձին կանչով)։ Մշակեք <code>ArithmeticException</code> և <code>ArrayIndexOutOfBoundsException</code> տարբեր <code>catch</code>-երով, իսկ ընդհանուր <code>Exception</code>-ը դրեք վերջում։ Ապա երկու նեղ catch-երը վերագրեք մեկ multi-catch-ի՝ նույն հաղորդագրությամբ։</p>
          </div>
          <span class="task-badge badge-practice">Պրակտիկա</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans8">Ցույց տալ պատասխանը</button>
        <div id="ans8" class="answer" role="region" aria-label="Պատասխան 3-րդ առաջադրանքին">
          <strong>Օրինակ լուծում.</strong>
<pre><code class="language-java">public class Demo {
    static void risky(int mode) {
        int[] a = {1, 2, 3};
        if (mode == 1) {
            System.out.println(10 / 0);
        } else {
            System.out.println(a[5]);
        }
    }

    public static void main(String[] args) {
        // առանձին catch-եր
        try {
            risky(1);
        } catch (ArithmeticException e) {
            System.out.println("Թվաբանական սխալ");
        } catch (ArrayIndexOutOfBoundsException e) {
            System.out.println("Ինդեքսը սահմաններից դուրս է");
        } catch (Exception e) {
            System.out.println("Այլ սխալ");
        }

        // multi-catch
        try {
            risky(2);
        } catch (ArithmeticException | ArrayIndexOutOfBoundsException e) {
            System.out.println("Երկու սխալներից մեկը. " + e.getMessage());
        }
    }
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Առաջադրանք 4</div>
            <p class="task-text">Ստեղծեք checked բացառություն <code>InsufficientFundsException extends Exception</code>՝ հաղորդագրության կոնստրուկտորով։ <code>Account</code> դաս՝ <code>double balance</code> դաշտով և <code>void withdraw(double amount) throws InsufficientFundsException</code> մեթոդով. եթե <code>amount &gt; balance</code> — նետեք բացառությունը, հակառակ դեպքում նվազեցրեք մնացորդը։ <code>main</code>-ում մշակեք այն։</p>
          </div>
          <span class="task-badge badge-practice">Պրակտիկա</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans9">Ցույց տալ պատասխանը</button>
        <div id="ans9" class="answer" role="region" aria-label="Պատասխան 4-րդ առաջադրանքին">
          <strong>Օրինակ լուծում.</strong>
<pre><code class="language-java">class InsufficientFundsException extends Exception {
    InsufficientFundsException(String message) {
        super(message);
    }
}

class Account {
    private double balance;

    Account(double balance) {
        this.balance = balance;
    }

    void withdraw(double amount) throws InsufficientFundsException {
        if (amount &gt; balance) {
            throw new InsufficientFundsException("Անբավարար միջոցներ հաշվին");
        }
        balance -= amount;
    }
}

public class Demo {
    public static void main(String[] args) {
        Account acc = new Account(100);
        try {
            acc.withdraw(150);
        } catch (InsufficientFundsException e) {
            System.out.println(e.getMessage());
        }
    }
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Առաջադրանք 5</div>
            <p class="task-text">Գրեք <code>static void readFirstLine(String path) throws IOException</code> մեթոդ, որը <code>try-with-resources</code>-ում բացում է <code>BufferedReader</code>՝ <code>FileReader</code>-ի շուրջ, և տպում է ֆայլի առաջին տողը։ <code>main</code>-ում կանչեք գոյություն չունեցող ֆայլի համար և մշակեք <code>IOException</code>։</p>
          </div>
          <span class="task-badge badge-practice">Պրակտիկա</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans10">Ցույց տալ պատասխանը</button>
        <div id="ans10" class="answer" role="region" aria-label="Պատասխան 5-րդ առաջադրանքին">
          <strong>Օրինակ լուծում.</strong>
<pre><code class="language-java">import java.io.BufferedReader;
import java.io.FileReader;
import java.io.IOException;

public class Demo {
    static void readFirstLine(String path) throws IOException {
        try (FileReader fr = new FileReader(path);
             BufferedReader br = new BufferedReader(fr)) {
            System.out.println(br.readLine());
        }
    }

    public static void main(String[] args) {
        try {
            readFirstLine("missing.txt");
        } catch (IOException e) {
            System.out.println("Ֆայլի ընթերցման սխալ");
        }
    }
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Առաջադրանք 6</div>
            <p class="task-text">Ուղղեք հակապատերնը. մեթոդը բռնում է <code>IOException</code> և նետում նոր <code>RuntimeException</code>՝ <em>առանց</em> պատճառը փոխանցելու։ Վերագրեք այնպես, որ սկզբնական բացառությունը փոխանցվի որպես <code>cause</code>։ Կարճ մեկնաբանությամբ՝ ինչու է դա կարևոր։</p>
<pre><code class="language-java">static void load() {
    try {
        throw new IOException("disk");
    } catch (IOException e) {
        throw new RuntimeException("Չհաջողվեց բեռնել կոնֆիգուրացիան");
    }
}</code></pre>
          </div>
          <span class="task-badge badge-practice">Պրակտիկա</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans11">Ցույց տալ պատասխանը</button>
        <div id="ans11" class="answer" role="region" aria-label="Պատասխան 6-րդ առաջադրանքին">
          <strong>Օրինակ լուծում.</strong>
<pre><code class="language-java">import java.io.IOException;

public class Demo {
    static void load() {
        try {
            throw new IOException("disk");
        } catch (IOException e) {
            // փոխանցում ենք cause — սկզբնական սխալի stack trace-ը չի կորչում (Caused by: ...)
            throw new RuntimeException("Չհաջողվեց բեռնել կոնֆիգուրացիան", e);
        }
    }

    public static void main(String[] args) {
        try {
            load();
        } catch (RuntimeException e) {
            e.printStackTrace();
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


assemble(EN_SRC, EN_OUT, EN_BODY, "Tasks — Class Types", "Tasks — Exceptions")
assemble(
    AM_SRC,
    AM_OUT,
    AM_BODY,
    "Առաջադրանքներ — Class Types",
    "Առաջադրանքներ — Exceptions",
)
