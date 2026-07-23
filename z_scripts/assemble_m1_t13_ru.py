# -*- coding: utf-8 -*-
"""Assemble RU tasks for M1 L13 Class Types from L12 shell."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "Tasks" / "001 Java programming language" / "RU" / "12_optional_specifiers_tasks.html"
OUT = ROOT / "Tasks" / "001 Java programming language" / "RU" / "13_class_types_tasks.html"

BODY = r"""
      <h1>Модуль 1: Язык программирования Java (задания)</h1>
      <h2>Типы классов в Java<br><span style="font-size:20px;font-weight:400;color:var(--ink-soft);">Class types</span></h2>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 1</div>
            <p class="task-text">Какие специализированные типы классов рассматривает урок (кроме обычного <code>class</code>)? Кратко укажите назначение каждого.</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans1">Показать ответ</button>
        <div id="ans1" class="answer" role="region" aria-label="Ответ на вопрос 1">
          <strong>Ответ:</strong>
          <ul>
            <li><code>interface</code> — контракт поведения без (обязательной) реализации;</li>
            <li>вложенные/внутренние классы — логическая группировка связанных типов;</li>
            <li><code>enum</code> — фиксированный набор именованных констант;</li>
            <li><code>record</code> (16+) — компактный неизменяемый носитель данных;</li>
            <li><code>sealed</code> (17+) — ограниченная, контролируемая иерархия наследования.</li>
          </ul>
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 2</div>
            <p class="task-text">Чем интерфейс отличается от абстрактного класса с точки зрения наследования? Что неявно верно для полей и «обычных» методов интерфейса? Зачем нужны <code>default</code>/<code>static</code>-методы и что такое функциональный интерфейс?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans2">Показать ответ</button>
        <div id="ans2" class="answer" role="region" aria-label="Ответ на вопрос 2">
          <strong>Ответ:</strong> Класс наследует только один класс, но может <code>implements</code> несколько интерфейсов. Поля интерфейса — неявно <code>public static final</code>; методы без тела — неявно <code>public abstract</code>. <code>default</code> даёт реализацию «из коробки»; <code>static</code> — утилиты у самого интерфейса. Функциональный интерфейс — ровно один абстрактный метод (удобно для лямбд); <code>@FunctionalInterface</code> проверяет это на этапе компиляции.
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 3</div>
            <p class="task-text">Чем статический вложенный класс отличается от внутреннего (inner, без <code>static</code>)? Как создать экземпляр внутреннего класса? Чем локальный класс отличается от анонимного?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans3">Показать ответ</button>
        <div id="ans3" class="answer" role="region" aria-label="Ответ на вопрос 3">
          <strong>Ответ:</strong> Static nested не связан с конкретным объектом внешнего класса. Inner хранит неявную ссылку на <code>Outer.this</code> и создаётся как <code>outer.new Inner()</code>. Локальный класс объявлен внутри метода и виден только там. Анонимный — без имени, объявляется и сразу инстанцируется (часто для одноразовой реализации интерфейса/абстрактного класса); для функциональных интерфейсов часто заменяется лямбдой.
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 4</div>
            <p class="task-text">Что автоматически генерирует <code>record</code>? Как называются «геттеры»? Почему поля record нельзя менять после создания? Что такое компактный конструктор?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans4">Показать ответ</button>
        <div id="ans4" class="answer" role="region" aria-label="Ответ на вопрос 4">
          <strong>Ответ:</strong> Конструктор, аксессоры, <code>equals</code>, <code>hashCode</code>, <code>toString</code>. Аксессоры — по имени компонента (<code>x()</code>, не <code>getX()</code>). Компоненты неявно <code>final</code> — record для неизменяемых данных. Компактный конструктор: <code>public Point { ... }</code> — без списка параметров; после блока присваивание полей выполняется автоматически (удобно для валидации).
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 5</div>
            <p class="task-text">Зачем нужны <code>sealed</code> и <code>permits</code>? Какими должны быть разрешённые наследники (<code>final</code> / <code>sealed</code> / <code>non-sealed</code>)? Какая практическая польза для <code>switch</code>?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans5">Показать ответ</button>
        <div id="ans5" class="answer" role="region" aria-label="Ответ на вопрос 5">
          <strong>Ответ:</strong> <code>sealed</code> ограничивает, кто может наследоваться/реализовывать тип; <code>permits</code> перечисляет всех прямых наследников. Каждый наследник — <code>final</code>, <code>sealed</code> или <code>non-sealed</code>. Компилятор знает полный набор подтипов → можно писать исчерпывающий <code>switch</code> без <code>default</code>.
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 1</div>
            <p class="task-text">Напишите интерфейс <code>Drawable</code> с методом <code>void draw()</code> и класс <code>Circle</code>, который его реализует (печатает <code>"circle"</code>). В <code>main</code> вызовите <code>draw</code> через переменную типа <code>Drawable</code>.</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans6">Показать ответ</button>
        <div id="ans6" class="answer" role="region" aria-label="Ответ на задание 1">
          <strong>Пример решения:</strong>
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
            <div class="task-num">Задание 2</div>
            <p class="task-text">Объявите <code>enum Day</code> с константами <code>MONDAY</code>…<code>SUNDAY</code>. В <code>main</code> для <code>Day.SATURDAY</code> напечатайте <code>"weekend"</code>, если день — суббота или воскресенье, иначе <code>"weekday"</code>. Дополнительно выведите <code>name()</code> и <code>ordinal()</code> для <code>MONDAY</code>.</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans7">Показать ответ</button>
        <div id="ans7" class="answer" role="region" aria-label="Ответ на задание 2">
          <strong>Пример решения:</strong>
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
            <div class="task-num">Задание 3</div>
            <p class="task-text">Напишите класс <code>Outer</code> с полем <code>int value = 10</code> и внутренним (не static) классом <code>Inner</code> с методом <code>void show()</code>, печатающим <code>value</code>. В <code>main</code> создайте <code>Inner</code> через объект <code>Outer</code> и вызовите <code>show</code>.</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans8">Показать ответ</button>
        <div id="ans8" class="answer" role="region" aria-label="Ответ на задание 3">
          <strong>Пример решения:</strong>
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
            <div class="task-num">Задание 4</div>
            <p class="task-text">Объявите <code>record Point(int x, int y)</code> с компактным конструктором: если <code>x &lt; 0</code> или <code>y &lt; 0</code>, бросайте <code>IllegalArgumentException</code>. В <code>main</code> создайте <code>new Point(3, 4)</code>, напечатайте <code>p.x()</code> и результат <code>p.equals(new Point(3, 4))</code>.</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans9">Показать ответ</button>
        <div id="ans9" class="answer" role="region" aria-label="Ответ на задание 4">
          <strong>Пример решения:</strong>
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
            <div class="task-num">Задание 5</div>
            <p class="task-text">Объявите <code>sealed interface Shape permits Circle, Square</code>. Классы <code>Circle</code> и <code>Square</code> сделайте <code>final</code> и реализующими <code>Shape</code> (поля <code>double radius</code> / <code>double side</code>). Напишите метод <code>static double area(Shape shape)</code> с исчерпывающим <code>switch</code> без <code>default</code>.</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans10">Показать ответ</button>
        <div id="ans10" class="answer" role="region" aria-label="Ответ на задание 5">
          <strong>Пример решения:</strong>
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
            <div class="task-num">Задание 6</div>
            <p class="task-text">Объявите <code>@FunctionalInterface</code> интерфейс <code>Calculator</code> с методом <code>int calculate(int a, int b)</code>. В <code>main</code> создайте лямбду сложения, вызовите её для <code>(3, 4)</code> и напечатайте результат. Добавьте в интерфейс <code>static int square(int x)</code> и вызовите <code>Calculator.square(5)</code>.</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans11">Показать ответ</button>
        <div id="ans11" class="answer" role="region" aria-label="Ответ на задание 6">
          <strong>Пример решения:</strong>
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

src = SRC.read_text(encoding="utf-8")
head = src[: src.index("<body>")]
top_and_open = src[src.index("<body>") : src.index('<div class="lesson-card">') + len('<div class="lesson-card">')]
script = src[src.index("  <script>") :]

html = (
    head.replace("Задания — Optional Specifiers", "Задания — Class Types")
    + top_and_open
    + "\n"
    + BODY.rstrip()
    + "\n    </div>\n  </div>\n\n"
    + script
)

if "\ufffd" in html:
    raise SystemExit("U+FFFD in output")
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(html, encoding="utf-8")
print("OK tasks=", html.count('class="task '))
