# -*- coding: utf-8 -*-
"""Assemble EN/AM tasks for M1 L13 Class Types from L12 shells."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "Tasks" / "001 Java programming language"

EN_SRC = BASE / "EN" / "12_optional_specifiers_tasks_EN.html"
AM_SRC = BASE / "AM" / "12_optional_specifiers_tasks_AM.html"
EN_OUT = BASE / "EN" / "13_class_types_tasks_EN.html"
AM_OUT = BASE / "AM" / "13_class_types_tasks_AM.html"

EN_BODY = r"""
      <h1>Module 1: Java Programming Language (Tasks)</h1>
      <h2>Class types<br><span style="font-size:20px;font-weight:400;color:var(--ink-soft);">Specialized class kinds in Java</span></h2>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Question 1</div>
            <p class="task-text">Which specialized class types does the lesson cover (besides a regular <code>class</code>)? Briefly state the purpose of each.</p>
          </div>
          <span class="task-badge badge-theory">Question</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans1">Show answer</button>
        <div id="ans1" class="answer" role="region" aria-label="Answer to question 1">
          <strong>Answer:</strong>
          <ul>
            <li><code>interface</code> — a behavior contract without (mandatory) implementation;</li>
            <li>nested/inner classes — logical grouping of related types;</li>
            <li><code>enum</code> — a fixed set of named constants;</li>
            <li><code>record</code> (16+) — a compact immutable data carrier;</li>
            <li><code>sealed</code> (17+) — a restricted, controlled inheritance hierarchy.</li>
          </ul>
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Question 2</div>
            <p class="task-text">How does an interface differ from an abstract class regarding inheritance? What is implicitly true for interface fields and “ordinary” methods? Why do we need <code>default</code>/<code>static</code> methods, and what is a functional interface?</p>
          </div>
          <span class="task-badge badge-theory">Question</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans2">Show answer</button>
        <div id="ans2" class="answer" role="region" aria-label="Answer to question 2">
          <strong>Answer:</strong> A class extends only one class, but may <code>implements</code> several interfaces. Interface fields are implicitly <code>public static final</code>; methods without a body are implicitly <code>public abstract</code>. <code>default</code> provides an out-of-the-box implementation; <code>static</code> methods are utilities on the interface itself. A functional interface has exactly one abstract method (handy for lambdas); <code>@FunctionalInterface</code> checks that at compile time.
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Question 3</div>
            <p class="task-text">How does a static nested class differ from an inner class (no <code>static</code>)? How do you create an inner-class instance? How does a local class differ from an anonymous class?</p>
          </div>
          <span class="task-badge badge-theory">Question</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans3">Show answer</button>
        <div id="ans3" class="answer" role="region" aria-label="Answer to question 3">
          <strong>Answer:</strong> A static nested class is not tied to a concrete outer instance. An inner class holds an implicit <code>Outer.this</code> reference and is created as <code>outer.new Inner()</code>. A local class is declared inside a method and is visible only there. An anonymous class has no name and is declared and instantiated in one expression (often a one-off interface/abstract-class implementation); for functional interfaces it is often replaced by a lambda.
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Question 4</div>
            <p class="task-text">What does a <code>record</code> generate automatically? What are the “getters” called? Why can’t record fields be changed after creation? What is a compact constructor?</p>
          </div>
          <span class="task-badge badge-theory">Question</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans4">Show answer</button>
        <div id="ans4" class="answer" role="region" aria-label="Answer to question 4">
          <strong>Answer:</strong> Constructor, accessors, <code>equals</code>, <code>hashCode</code>, <code>toString</code>. Accessors use the component name (<code>x()</code>, not <code>getX()</code>). Components are implicitly <code>final</code> — records are for immutable data. A compact constructor is <code>public Point { ... }</code> — no parameter list; after the block, field assignment happens automatically (handy for validation).
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Question 5</div>
            <p class="task-text">What are <code>sealed</code> and <code>permits</code> for? What forms may permitted subclasses take (<code>final</code> / <code>sealed</code> / <code>non-sealed</code>)? What practical benefit do they give for <code>switch</code>?</p>
          </div>
          <span class="task-badge badge-theory">Question</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans5">Show answer</button>
        <div id="ans5" class="answer" role="region" aria-label="Answer to question 5">
          <strong>Answer:</strong> <code>sealed</code> limits who may extend/implement the type; <code>permits</code> lists all direct subtypes. Each permitted type must be <code>final</code>, <code>sealed</code>, or <code>non-sealed</code>. The compiler knows the full set of subtypes → you can write an exhaustive <code>switch</code> without <code>default</code>.
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Task 1</div>
            <p class="task-text">Write an interface <code>Drawable</code> with method <code>void draw()</code> and a class <code>Circle</code> that implements it (prints <code>"circle"</code>). In <code>main</code>, call <code>draw</code> through a variable of type <code>Drawable</code>.</p>
          </div>
          <span class="task-badge badge-practice">Practice</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans6">Show answer</button>
        <div id="ans6" class="answer" role="region" aria-label="Answer to task 1">
          <strong>Example solution:</strong>
<pre><code class="language-java">interface Drawable {
    void draw();
}

class Circle implements Drawable {
    @Override
    public void draw() {
        System.out.println("circle");
    }
}

public class Demo {
    public static void main(String[] args) {
        Drawable d = new Circle();
        d.draw();
    }
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Task 2</div>
            <p class="task-text">Declare <code>enum Day</code> with constants <code>MONDAY</code>…<code>SUNDAY</code>. In <code>main</code>, for <code>Day.SATURDAY</code> print <code>"weekend"</code> if the day is Saturday or Sunday, otherwise <code>"weekday"</code>. Also print <code>name()</code> and <code>ordinal()</code> for <code>MONDAY</code>.</p>
          </div>
          <span class="task-badge badge-practice">Practice</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans7">Show answer</button>
        <div id="ans7" class="answer" role="region" aria-label="Answer to task 2">
          <strong>Example solution:</strong>
<pre><code class="language-java">enum Day {
    MONDAY, TUESDAY, WEDNESDAY, THURSDAY, FRIDAY, SATURDAY, SUNDAY
}

public class Demo {
    public static void main(String[] args) {
        Day today = Day.SATURDAY;
        if (today == Day.SATURDAY || today == Day.SUNDAY) {
            System.out.println("weekend");
        } else {
            System.out.println("weekday");
        }
        System.out.println(Day.MONDAY.name());    // MONDAY
        System.out.println(Day.MONDAY.ordinal()); // 0
    }
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Task 3</div>
            <p class="task-text">Write a class <code>Outer</code> with field <code>int value = 10</code> and a non-static inner class <code>Inner</code> with method <code>void show()</code> that prints <code>value</code>. In <code>main</code>, create <code>Inner</code> via an <code>Outer</code> instance and call <code>show</code>.</p>
          </div>
          <span class="task-badge badge-practice">Practice</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans8">Show answer</button>
        <div id="ans8" class="answer" role="region" aria-label="Answer to task 3">
          <strong>Example solution:</strong>
<pre><code class="language-java">class Outer {
    int value = 10;

    class Inner {
        void show() {
            System.out.println(value);
        }
    }
}

public class Demo {
    public static void main(String[] args) {
        Outer outer = new Outer();
        Outer.Inner inner = outer.new Inner();
        inner.show(); // 10
    }
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Task 4</div>
            <p class="task-text">Declare <code>record Point(int x, int y)</code> with a compact constructor: if <code>x &lt; 0</code> or <code>y &lt; 0</code>, throw <code>IllegalArgumentException</code>. In <code>main</code>, create <code>new Point(3, 4)</code>, print <code>p.x()</code> and the result of <code>p.equals(new Point(3, 4))</code>.</p>
          </div>
          <span class="task-badge badge-practice">Practice</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans9">Show answer</button>
        <div id="ans9" class="answer" role="region" aria-label="Answer to task 4">
          <strong>Example solution:</strong>
<pre><code class="language-java">record Point(int x, int y) {
    public Point {
        if (x &lt; 0 || y &lt; 0) {
            throw new IllegalArgumentException("negative");
        }
    }
}

public class Demo {
    public static void main(String[] args) {
        Point p = new Point(3, 4);
        System.out.println(p.x()); // 3
        System.out.println(p.equals(new Point(3, 4))); // true
    }
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Task 5</div>
            <p class="task-text">Declare <code>sealed interface Shape permits Circle, Square</code>. Make <code>Circle</code> and <code>Square</code> <code>final</code> and implementing <code>Shape</code> (fields <code>double radius</code> / <code>double side</code>). Write <code>static double area(Shape shape)</code> with an exhaustive <code>switch</code> and no <code>default</code>.</p>
          </div>
          <span class="task-badge badge-practice">Practice</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans10">Show answer</button>
        <div id="ans10" class="answer" role="region" aria-label="Answer to task 5">
          <strong>Example solution:</strong>
<pre><code class="language-java">sealed interface Shape permits Circle, Square {}

final class Circle implements Shape {
    double radius;
    Circle(double radius) { this.radius = radius; }
}

final class Square implements Shape {
    double side;
    Square(double side) { this.side = side; }
}

public class Demo {
    static double area(Shape shape) {
        return switch (shape) {
            case Circle c -&gt; Math.PI * c.radius * c.radius;
            case Square s -&gt; s.side * s.side;
        };
    }

    public static void main(String[] args) {
        System.out.println(area(new Circle(1)));
        System.out.println(area(new Square(2)));
    }
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Task 6</div>
            <p class="task-text">Declare a <code>@FunctionalInterface</code> interface <code>Calculator</code> with method <code>int calculate(int a, int b)</code>. In <code>main</code>, create an addition lambda, call it for <code>(3, 4)</code>, and print the result. Add <code>static int square(int x)</code> to the interface and call <code>Calculator.square(5)</code>.</p>
          </div>
          <span class="task-badge badge-practice">Practice</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans11">Show answer</button>
        <div id="ans11" class="answer" role="region" aria-label="Answer to task 6">
          <strong>Example solution:</strong>
<pre><code class="language-java">@FunctionalInterface
interface Calculator {
    int calculate(int a, int b);

    static int square(int x) {
        return x * x;
    }
}

public class Demo {
    public static void main(String[] args) {
        Calculator addition = (a, b) -&gt; a + b;
        System.out.println(addition.calculate(3, 4)); // 7
        System.out.println(Calculator.square(5));     // 25
    }
}</code></pre>
        </div>
      </div>
"""

AM_BODY = r"""
      <h1>Մոդուլ 1: Java Programming Language (Առաջադրանքներ)</h1>
      <h2>Դասերի տիպերը Java-ում<br><span style="font-size:20px;font-weight:400;color:var(--ink-soft);">Class types</span></h2>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Հարց 1</div>
            <p class="task-text">Ի՞նչ մասնագիտացված դասերի տիպեր է դիտարկում դասը (բացի սովորական <code>class</code>-ից)։ Կարճ նշեք յուրաքանչյուրի նպատակը։</p>
          </div>
          <span class="task-badge badge-theory">Հարց</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans1">Ցույց տալ պատասխանը</button>
        <div id="ans1" class="answer" role="region" aria-label="Պատասխան 1-ին հարցին">
          <strong>Պատասխան.</strong>
          <ul>
            <li><code>interface</code> — վարքագծի պայմանագիր առանց (պարտադիր) իրականացման.</li>
            <li>ներդրված/ներքին դասեր — կապված տիպերի տրամաբանական խմբավորում.</li>
            <li><code>enum</code> — անվանված հաստատունների ֆիքսված հավաքածու.</li>
            <li><code>record</code> (16+) — անփոփոխ տվյալների կոմպակտ կրող.</li>
            <li><code>sealed</code> (17+) — սահմանափակ, վերահսկվող ժառանգման հիերարխիա։</li>
          </ul>
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Հարց 2</div>
            <p class="task-text">Ինչո՞վ է ինտերֆեյսը տարբերվում աբստրակտ դասից ժառանգման տեսանկյունից։ Ի՞նչ է անուղղակիորեն ճիշտ ինտերֆեյսի դաշտերի և «սովորական» մեթոդների համար։ Ինչի՞ համար են <code>default</code>/<code>static</code> մեթոդները, և ի՞նչ է ֆունկցիոնալ ինտերֆեյսը։</p>
          </div>
          <span class="task-badge badge-theory">Հարց</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans2">Ցույց տալ պատասխանը</button>
        <div id="ans2" class="answer" role="region" aria-label="Պատասխան 2-րդ հարցին">
          <strong>Պատասխան.</strong> Դասը ժառանգում է միայն մեկ դաս, բայց կարող է <code>implements</code> անել մի քանի ինտերֆեյս։ Ինտերֆեյսի դաշտերը անուղղակիորեն <code>public static final</code> են. առանց մարմնի մեթոդները՝ անուղղակիորեն <code>public abstract</code>։ <code>default</code>-ը տալիս է պատրաստի իրականացում. <code>static</code>-ը՝ ինտերֆեյսի սեփական ուտիլիտներ։ Ֆունկցիոնալ ինտերֆեյսը ունի ճիշտ մեկ աբստրակտ մեթոդ (հարմար է լամբդաների համար). <code>@FunctionalInterface</code>-ը դա ստուգում է կոմպիլյացիայի ժամանակ։
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Հարց 3</div>
            <p class="task-text">Ինչո՞վ է ստատիկ ներդրված դասը տարբերվում ներքին դասից (առանց <code>static</code>)։ Ինչպե՞ս ստեղծել ներքին դասի օրինակ։ Ինչո՞վ է լոկալ դասը տարբերվում անանուն դասից։</p>
          </div>
          <span class="task-badge badge-theory">Հարց</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans3">Ցույց տալ պատասխանը</button>
        <div id="ans3" class="answer" role="region" aria-label="Պատասխան 3-րդ հարցին">
          <strong>Պատասխան.</strong> Static nested դասը կապված չէ արտաքին դասի կոնկրետ օբյեկտի հետ։ Inner դասը պահում է անուղղակի <code>Outer.this</code> հղում և ստեղծվում է որպես <code>outer.new Inner()</code>։ Լոկալ դասը հայտարարվում է մեթոդի ներսում և տեսանելի է միայն այնտեղ։ Անանուն դասը անուն չունի. հայտարարվում և անմիջապես ինստանցիացվում է մեկ արտահայտությամբ (հաճախ՝ ինտերֆեյսի/աբստրակտ դասի միանգամյա իրականացում). ֆունկցիոնալ ինտերֆեյսների համար հաճախ փոխարինվում է լամբդայով։
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Հարց 4</div>
            <p class="task-text">Ի՞նչ է ավտոմատ գեներացնում <code>record</code>-ը։ Ինչպե՞ս են կոչվում «գետերները»։ Ինչու՞ record-ի դաշտերը չի կարելի փոխել ստեղծումից հետո։ Ի՞նչ է կոմպակտ կոնստրուկտորը։</p>
          </div>
          <span class="task-badge badge-theory">Հարց</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans4">Ցույց տալ պատասխանը</button>
        <div id="ans4" class="answer" role="region" aria-label="Պատասխան 4-րդ հարցին">
          <strong>Պատասխան.</strong> Կոնստրուկտոր, ակսեսորներ, <code>equals</code>, <code>hashCode</code>, <code>toString</code>։ Ակսեսորները՝ կոմպոնենտի անունով (<code>x()</code>, ոչ թե <code>getX()</code>)։ Կոմպոնենտները անուղղակիորեն <code>final</code> են — record-ը անփոփոխ տվյալների համար է։ Կոմպակտ կոնստրուկտոր. <code>public Point { ... }</code> — առանց պարամետրերի ցանկի. բլոկից հետո դաշտերի վերագրումը ավտոմատ է (հարմար է վալիդացիայի համար)։
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Հարց 5</div>
            <p class="task-text">Ինչի՞ համար են <code>sealed</code>-ը և <code>permits</code>-ը։ Ի՞նչ տեսք կարող են ունենալ թույլատրված ժառանգները (<code>final</code> / <code>sealed</code> / <code>non-sealed</code>)։ Ի՞նչ գործնական օգուտ են տալիս <code>switch</code>-ի համար։</p>
          </div>
          <span class="task-badge badge-theory">Հարց</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans5">Ցույց տալ պատասխանը</button>
        <div id="ans5" class="answer" role="region" aria-label="Պատասխան 5-րդ հարցին">
          <strong>Պատասխան.</strong> <code>sealed</code>-ը սահմանափակում է, թե ով կարող է ժառանգել/իրականացնել տիպը. <code>permits</code>-ը թվարկում է բոլոր ուղղակի ժառանգներին։ Յուրաքանչյուր թույլատրված տիպ պետք է լինի <code>final</code>, <code>sealed</code> կամ <code>non-sealed</code>։ Կոմպիլյատորը գիտի ենթատիպերի ամբողջական հավաքածուն → կարելի է գրել սպառիչ <code>switch</code>՝ առանց <code>default</code>-ի։
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Առաջադրանք 1</div>
            <p class="task-text">Գրեք <code>Drawable</code> ինտերֆեյս՝ <code>void draw()</code> մեթոդով, և <code>Circle</code> դաս, որը այն իրականացնում է (տպում է <code>"circle"</code>)։ <code>main</code>-ում կանչեք <code>draw</code>-ը <code>Drawable</code> տիպի փոփոխականով։</p>
          </div>
          <span class="task-badge badge-practice">Պրակտիկա</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans6">Ցույց տալ պատասխանը</button>
        <div id="ans6" class="answer" role="region" aria-label="Պատասխան 1-ին առաջադրանքին">
          <strong>Օրինակ լուծում.</strong>
<pre><code class="language-java">interface Drawable {
    void draw();
}

class Circle implements Drawable {
    @Override
    public void draw() {
        System.out.println("circle");
    }
}

public class Demo {
    public static void main(String[] args) {
        Drawable d = new Circle();
        d.draw();
    }
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Առաջադրանք 2</div>
            <p class="task-text">Հայտարարեք <code>enum Day</code>՝ <code>MONDAY</code>…<code>SUNDAY</code> հաստատուններով։ <code>main</code>-ում <code>Day.SATURDAY</code>-ի համար տպեք <code>"weekend"</code>, եթե օրը շաբաթ կամ կիրակի է, հակառակ դեպքում՝ <code>"weekday"</code>։ Լրացուցիչ տպեք <code>name()</code> և <code>ordinal()</code>՝ <code>MONDAY</code>-ի համար։</p>
          </div>
          <span class="task-badge badge-practice">Պրակտիկա</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans7">Ցույց տալ պատասխանը</button>
        <div id="ans7" class="answer" role="region" aria-label="Պատասխան 2-րդ առաջադրանքին">
          <strong>Օրինակ լուծում.</strong>
<pre><code class="language-java">enum Day {
    MONDAY, TUESDAY, WEDNESDAY, THURSDAY, FRIDAY, SATURDAY, SUNDAY
}

public class Demo {
    public static void main(String[] args) {
        Day today = Day.SATURDAY;
        if (today == Day.SATURDAY || today == Day.SUNDAY) {
            System.out.println("weekend");
        } else {
            System.out.println("weekday");
        }
        System.out.println(Day.MONDAY.name());    // MONDAY
        System.out.println(Day.MONDAY.ordinal()); // 0
    }
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Առաջադրանք 3</div>
            <p class="task-text">Գրեք <code>Outer</code> դաս՝ <code>int value = 10</code> դաշտով և ոչ-ստատիկ ներքին <code>Inner</code> դասով՝ <code>void show()</code> մեթոդով, որը տպում է <code>value</code>-ն։ <code>main</code>-ում ստեղծեք <code>Inner</code>՝ <code>Outer</code> օբյեկտի միջոցով, և կանչեք <code>show</code>։</p>
          </div>
          <span class="task-badge badge-practice">Պրակտիկա</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans8">Ցույց տալ պատասխանը</button>
        <div id="ans8" class="answer" role="region" aria-label="Պատասխան 3-րդ առաջադրանքին">
          <strong>Օրինակ լուծում.</strong>
<pre><code class="language-java">class Outer {
    int value = 10;

    class Inner {
        void show() {
            System.out.println(value);
        }
    }
}

public class Demo {
    public static void main(String[] args) {
        Outer outer = new Outer();
        Outer.Inner inner = outer.new Inner();
        inner.show(); // 10
    }
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Առաջադրանք 4</div>
            <p class="task-text">Հայտարարեք <code>record Point(int x, int y)</code> կոմպակտ կոնստրուկտորով. եթե <code>x &lt; 0</code> կամ <code>y &lt; 0</code>, նետեք <code>IllegalArgumentException</code>։ <code>main</code>-ում ստեղծեք <code>new Point(3, 4)</code>, տպեք <code>p.x()</code> և <code>p.equals(new Point(3, 4))</code>-ի արդյունքը։</p>
          </div>
          <span class="task-badge badge-practice">Պրակտիկա</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans9">Ցույց տալ պատասխանը</button>
        <div id="ans9" class="answer" role="region" aria-label="Պատասխան 4-րդ առաջադրանքին">
          <strong>Օրինակ լուծում.</strong>
<pre><code class="language-java">record Point(int x, int y) {
    public Point {
        if (x &lt; 0 || y &lt; 0) {
            throw new IllegalArgumentException("negative");
        }
    }
}

public class Demo {
    public static void main(String[] args) {
        Point p = new Point(3, 4);
        System.out.println(p.x()); // 3
        System.out.println(p.equals(new Point(3, 4))); // true
    }
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Առաջադրանք 5</div>
            <p class="task-text">Հայտարարեք <code>sealed interface Shape permits Circle, Square</code>։ <code>Circle</code> և <code>Square</code> դասերը դարձրեք <code>final</code> և իրականացնող <code>Shape</code> (դաշտեր <code>double radius</code> / <code>double side</code>)։ Գրեք <code>static double area(Shape shape)</code>՝ սպառիչ <code>switch</code>-ով՝ առանց <code>default</code>-ի։</p>
          </div>
          <span class="task-badge badge-practice">Պրակտիկա</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans10">Ցույց տալ պատասխանը</button>
        <div id="ans10" class="answer" role="region" aria-label="Պատասխան 5-րդ առաջադրանքին">
          <strong>Օրինակ լուծում.</strong>
<pre><code class="language-java">sealed interface Shape permits Circle, Square {}

final class Circle implements Shape {
    double radius;
    Circle(double radius) { this.radius = radius; }
}

final class Square implements Shape {
    double side;
    Square(double side) { this.side = side; }
}

public class Demo {
    static double area(Shape shape) {
        return switch (shape) {
            case Circle c -&gt; Math.PI * c.radius * c.radius;
            case Square s -&gt; s.side * s.side;
        };
    }

    public static void main(String[] args) {
        System.out.println(area(new Circle(1)));
        System.out.println(area(new Square(2)));
    }
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Առաջադրանք 6</div>
            <p class="task-text">Հայտարարեք <code>@FunctionalInterface</code> ինտերֆեյս <code>Calculator</code>՝ <code>int calculate(int a, int b)</code> մեթոդով։ <code>main</code>-ում ստեղծեք գումարման լամբդա, կանչեք այն <code>(3, 4)</code>-ի համար և տպեք արդյունքը։ Ինտերֆեյսին ավելացրեք <code>static int square(int x)</code> և կանչեք <code>Calculator.square(5)</code>։</p>
          </div>
          <span class="task-badge badge-practice">Պրակտիկա</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans11">Ցույց տալ պատասխանը</button>
        <div id="ans11" class="answer" role="region" aria-label="Պատասխան 6-րդ առաջադրանքին">
          <strong>Օրինակ լուծում.</strong>
<pre><code class="language-java">@FunctionalInterface
interface Calculator {
    int calculate(int a, int b);

    static int square(int x) {
        return x * x;
    }
}

public class Demo {
    public static void main(String[] args) {
        Calculator addition = (a, b) -&gt; a + b;
        System.out.println(addition.calculate(3, 4)); // 7
        System.out.println(Calculator.square(5));     // 25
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


assemble(EN_SRC, EN_OUT, EN_BODY, "Tasks — Optional Specifiers", "Tasks — Class Types")
assemble(
    AM_SRC,
    AM_OUT,
    AM_BODY,
    "Առաջադրանքներ — Optional Specifiers",
    "Առաջադրանքներ — Class Types",
)
