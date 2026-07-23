# -*- coding: utf-8 -*-
"""Assemble RU tasks for M1 L12 Optional Specifiers from L11 shell."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "Tasks" / "001 Java programming language" / "RU" / "11_methods_tasks.html"
OUT = ROOT / "Tasks" / "001 Java programming language" / "RU" / "12_optional_specifiers_tasks.html"

BODY = r"""
      <h1>Модуль 1: Язык программирования Java (задания)</h1>
      <h2>Дополнительные модификаторы в Java<br><span style="font-size:20px;font-weight:400;color:var(--ink-soft);">Optional Specifiers</span></h2>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 1</div>
            <p class="task-text">Чем модификаторы из этой темы отличаются от модификаторов доступа? Перечислите хотя бы пять «не связанных с доступом» спецификаторов из урока.</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans1">Показать ответ</button>
        <div id="ans1" class="answer" role="region" aria-label="Ответ на вопрос 1">
          <strong>Ответ:</strong> Модификаторы доступа (<code>public</code>/<code>private</code>/<code>protected</code>) отвечают на вопрос «кто видит элемент». Остальные меняют <em>поведение</em>: <code>final</code>, <code>static</code>, <code>abstract</code>, <code>synchronized</code>, <code>transient</code>, <code>volatile</code>, <code>native</code>, <code>strictfp</code>.
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 2</div>
            <p class="task-text">Что означает <code>final</code> для переменной, метода и класса? Объясните нюанс: почему <code>final List&lt;String&gt; list = new ArrayList&lt;&gt;();</code> всё ещё позволяет <code>list.add("x")</code>, но запрещает <code>list = new ArrayList&lt;&gt;()</code>?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans2">Показать ответ</button>
        <div id="ans2" class="answer" role="region" aria-label="Ответ на вопрос 2">
          <strong>Ответ:</strong> Переменная — присвоить один раз; метод — нельзя override; класс — нельзя extends. Для ссылки <code>final</code> запрещает <strong>переприсвоить ссылку</strong>, но не запрещает менять <strong>состояние объекта</strong> (<code>add</code> меняет список, а не саму ссылку).
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 3</div>
            <p class="task-text">Почему нельзя сочетать <code>abstract</code> с <code>final</code>, с <code>static</code> и с <code>private</code>? Кратко по смыслу каждого конфликта.</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans3">Показать ответ</button>
        <div id="ans3" class="answer" role="region" aria-label="Ответ на вопрос 3">
          <strong>Ответ:</strong>
          <ul>
            <li><code>abstract</code> + <code>final</code> — abstract требует наследования/override, final это запрещает;</li>
            <li><code>abstract</code> + <code>static</code> — static не участвует в полиморфном override;</li>
            <li><code>abstract</code> + <code>private</code> — private не виден наследникам, override невозможен.</li>
          </ul>
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 4</div>
            <p class="task-text">Чем <code>synchronized</code> отличается от <code>volatile</code>? Почему <code>volatile int counter; counter++</code> всё равно небезопасен в многопотоке?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans4">Показать ответ</button>
        <div id="ans4" class="answer" role="region" aria-label="Ответ на вопрос 4">
          <strong>Ответ:</strong> <code>synchronized</code> даёт взаимоисключение (один поток в блоке) — про атомарность участка кода. <code>volatile</code> — про <strong>видимость</strong> чтения/записи между потоками, не про атомарность составных операций. <code>counter++</code> = read + add + write; <code>volatile</code> не склеивает эти шаги → возможен race condition. Нужны <code>synchronized</code> или <code>AtomicInteger</code>.
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 5</div>
            <p class="task-text">Зачем нужен <code>transient</code>? Приведите один типичный пример поля, которое логично пометить <code>transient</code>. Чем <code>native</code> отличается от обычного метода?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans5">Показать ответ</button>
        <div id="ans5" class="answer" role="region" aria-label="Ответ на вопрос 5">
          <strong>Ответ:</strong> <code>transient</code> — поле не пишется при сериализации (пароль, кэш, сокет, <code>Connection</code>). <code>native</code> — тело метода не на Java, а во внешней библиотеке через JNI (обычно C/C++).
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 1</div>
            <p class="task-text">Напишите класс <code>Config</code> с <code>public static final int MAX_CONNECTIONS = 10;</code> и методом <code>static void printMax()</code>, который печатает это значение. В <code>main</code> вызовите <code>printMax</code> без создания объекта.</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans6">Показать ответ</button>
        <div id="ans6" class="answer" role="region" aria-label="Ответ на задание 1">
          <strong>Пример решения:</strong>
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
            <div class="task-num">Задание 2</div>
            <p class="task-text">Дан код. Что компилируется, а что нет? Исправьте ошибки минимально, сохранив идею «ссылка неизменна, содержимое списка можно менять».</p>
<pre><code class="language-java">final List&lt;String&gt; names = new ArrayList&lt;&gt;();
names.add("Ann");
names = new ArrayList&lt;&gt;();
names.add("Bob");</code></pre>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans7">Показать ответ</button>
        <div id="ans7" class="answer" role="region" aria-label="Ответ на задание 2">
          <strong>Ответ:</strong> <code>names.add(...)</code> — ок; <code>names = new ArrayList&lt;&gt;()</code> — ошибка компиляции. Исправленный фрагмент:
<pre><code class="language-java">final List&lt;String&gt; names = new ArrayList&lt;&gt;();
names.add("Ann");
names.add("Bob");</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 3</div>
            <p class="task-text">Напишите <code>abstract class Animal</code> с <code>abstract void speak()</code> и конкретный класс <code>Dog</code>, который реализует <code>speak</code> (печатает <code>"woof"</code>). В <code>main</code> создайте <code>Animal a = new Dog();</code> и вызовите <code>speak</code>.</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans8">Показать ответ</button>
        <div id="ans8" class="answer" role="region" aria-label="Ответ на задание 3">
          <strong>Пример решения:</strong>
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
            <div class="task-num">Задание 4</div>
            <p class="task-text">Напишите класс <code>Counter</code> с полем <code>private int count</code> и методом <code>public synchronized void increment()</code>, который делает <code>count++</code>. Добавьте <code>int get()</code>. (Потоки создавать не обязательно — достаточно корректной сигнатуры.)</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans9">Показать ответ</button>
        <div id="ans9" class="answer" role="region" aria-label="Ответ на задание 4">
          <strong>Пример решения:</strong>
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
            <div class="task-num">Задание 5</div>
            <p class="task-text">Напишите класс <code>UserSession</code>, реализующий <code>Serializable</code>, с полями <code>String login</code> и <code>transient String password</code>. Объясните в комментарии, почему пароль — <code>transient</code>.</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans10">Показать ответ</button>
        <div id="ans10" class="answer" role="region" aria-label="Ответ на задание 5">
          <strong>Пример решения:</strong>
<pre><code class="language-java">import java.io.Serializable;

class UserSession implements Serializable {
    String login;
    // не сохранять при сериализации — секрет / не нужен в snapshot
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
            <div class="task-num">Задание 6</div>
            <p class="task-text">Напишите класс <code>Worker</code> с полем <code>private volatile boolean running = true</code>, методом <code>void stop()</code> (<code>running = false</code>) и методом <code>void runLoop()</code> с циклом <code>while (running) { /* work */ }</code>. Кратко в комментарии: зачем здесь <code>volatile</code>.</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans11">Показать ответ</button>
        <div id="ans11" class="answer" role="region" aria-label="Ответ на задание 6">
          <strong>Пример решения:</strong>
<pre><code class="language-java">class Worker {
    // volatile: другой поток увидит stop() без «залипания» в кэше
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

src = SRC.read_text(encoding="utf-8")
head = src[: src.index("<body>")]
top_and_open = src[src.index("<body>") : src.index('<div class="lesson-card">') + len('<div class="lesson-card">')]
script = src[src.index("  <script>") :]

html = (
    head.replace("Задания — Методы в Java", "Задания — Optional Specifiers")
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
