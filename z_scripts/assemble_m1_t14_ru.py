# -*- coding: utf-8 -*-
"""Assemble RU tasks for M1 L14 Exceptions from L13 shell."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "Tasks" / "001 Java programming language" / "RU" / "13_class_types_tasks.html"
OUT = ROOT / "Tasks" / "001 Java programming language" / "RU" / "14_exceptions_tasks.html"

BODY = r"""
      <h1>Модуль 1: Язык программирования Java (задания)</h1>
      <h2>Исключения в Java<br><span style="font-size:20px;font-weight:400;color:var(--ink-soft);">Exceptions</span></h2>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 1</div>
            <p class="task-text">Что такое исключение? Кратко опишите иерархию: <code>Throwable</code>, <code>Error</code>, <code>Exception</code>, <code>RuntimeException</code>. Почему <code>Error</code> обычно не перехватывают в бизнес-коде?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans1">Показать ответ</button>
        <div id="ans1" class="answer" role="region" aria-label="Ответ на вопрос 1">
          <strong>Ответ:</strong> Исключение — объект ошибки/нештатной ситуации; без обработки «всплывает» по стеку и может завершить программу (stack trace). <code>Throwable</code> → <code>Error</code> (серьёзные сбои JVM: OOM, StackOverflow) и <code>Exception</code> (обрабатываемые ситуации). Внутри <code>Exception</code>: <code>RuntimeException</code> (unchecked) и остальные (checked, например <code>IOException</code>). <code>Error</code> приложение обычно не может осмысленно «починить» — их не рекомендуют ловить в обычном коде.
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 2</div>
            <p class="task-text">Чем checked-исключения отличаются от unchecked? Что требует компилятор для checked? Приведите по одному примеру каждого вида и типичный смысл («внешний ресурс» vs «баг»).</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans2">Показать ответ</button>
        <div id="ans2" class="answer" role="region" aria-label="Ответ на вопрос 2">
          <strong>Ответ:</strong> Checked — компилятор требует <code>try-catch</code> или <code>throws</code> (иначе ошибка компиляции): <code>IOException</code>, <code>SQLException</code> — часто сбои внешних ресурсов. Unchecked — наследники <code>RuntimeException</code>; объявлять/ловить не обязательно: <code>NullPointerException</code>, <code>ArithmeticException</code>, <code>IllegalArgumentException</code> — обычно программные ошибки.
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 3</div>
            <p class="task-text">Опишите порядок <code>try</code> / <code>catch</code> / <code>finally</code>. Когда выполняется <code>finally</code>? Почему более общий <code>catch (Exception e)</code> должен идти последним? Что даёт multi-catch (<code>A | B</code>)?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans3">Показать ответ</button>
        <div id="ans3" class="answer" role="region" aria-label="Ответ на вопрос 3">
          <strong>Ответ:</strong> Сначала <code>try</code>; при подходящем исключении — первый подходящий <code>catch</code> сверху вниз; <code>finally</code> выполняется почти всегда (было исключение или нет; исключение — <code>System.exit</code>). Общий <code>Exception</code> перехватит всё раньше специфичных типов, если поставить его сверху — поэтому сначала узкие типы, потом общие. Multi-catch — одна обработка для нескольких типов с одинаковой логикой.
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 4</div>
            <p class="task-text">Чем <code>throw</code> отличается от <code>throws</code>? Когда вызывающий код обязан обработать или пробросить checked-исключение дальше?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans4">Показать ответ</button>
        <div id="ans4" class="answer" role="region" aria-label="Ответ на вопрос 4">
          <strong>Ответ:</strong> <code>throw</code> — оператор, который <strong>выбрасывает</strong> исключение прямо сейчас. <code>throws</code> — часть сигнатуры: метод <strong>может</strong> выбросить указанные (обычно checked) исключения. Если метод объявил <code>throws IOException</code> (или внутри создаётся checked), вызывающий код обязан либо поймать, либо тоже объявить <code>throws</code>.
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 5</div>
            <p class="task-text">Зачем нужен <code>try-with-resources</code>? Какой интерфейс должен реализовать ресурс? От какого класса наследовать своё checked-исключение, а от какого — unchecked? Кратко: когда что выбирать?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans5">Показать ответ</button>
        <div id="ans5" class="answer" role="region" aria-label="Ответ на вопрос 5">
          <strong>Ответ:</strong> <code>try-with-resources</code> автоматически вызывает <code>close()</code> у ресурса (<code>AutoCloseable</code>/<code>Closeable</code>), даже при исключении — без ручного <code>finally</code>. Своё checked — от <code>Exception</code> (если вызывающий <strong>должен</strong> уметь обработать и продолжить). Unchecked — от <code>RuntimeException</code> (баг / ситуация, которую обычно не «лечат» обычным catch в бизнес-потоке).
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 1</div>
            <p class="task-text">Напишите метод <code>static int divide(int a, int b)</code>, который возвращает <code>a / b</code>. В <code>main</code> вызовите <code>divide(10, 0)</code> внутри <code>try-catch</code>: поймайте <code>ArithmeticException</code>, напечатайте сообщение исключения, в <code>finally</code> напечатайте <code>"done"</code>.</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans6">Показать ответ</button>
        <div id="ans6" class="answer" role="region" aria-label="Ответ на задание 1">
          <strong>Пример решения:</strong>
<pre><code class="language-java">public class Demo {
    static int divide(int a, int b) {
        return a / b;
    }

    public static void main(String[] args) {
        try {
            System.out.println(divide(10, 0));
        } catch (ArithmeticException e) {
            System.out.println("Ошибка деления: " + e.getMessage());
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
            <div class="task-num">Задание 2</div>
            <p class="task-text">Напишите метод <code>void setAge(int age)</code>: если <code>age &lt; 0</code>, выбросьте <code>IllegalArgumentException</code> с понятным текстом, иначе сохраните возраст в поле. В <code>main</code> вызовите с <code>-1</code> и поймайте исключение.</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans7">Показать ответ</button>
        <div id="ans7" class="answer" role="region" aria-label="Ответ на задание 2">
          <strong>Пример решения:</strong>
<pre><code class="language-java">class Person {
    private int age;

    void setAge(int age) {
        if (age &lt; 0) {
            throw new IllegalArgumentException("Возраст не может быть отрицательным");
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
            <div class="task-num">Задание 3</div>
            <p class="task-text">В одном <code>try</code> выполните два рискованных действия (например, деление на ноль и доступ к несуществующему индексу массива — можно по очереди через флаг или два отдельных вызова). Обработайте <code>ArithmeticException</code> и <code>ArrayIndexOutOfBoundsException</code> разными <code>catch</code>, а общий <code>Exception</code> поставьте последним. Затем перепишите два узких catch в один multi-catch с одинаковым сообщением.</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans8">Показать ответ</button>
        <div id="ans8" class="answer" role="region" aria-label="Ответ на задание 3">
          <strong>Пример решения:</strong>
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
        // раздельные catch
        try {
            risky(1);
        } catch (ArithmeticException e) {
            System.out.println("Арифметическая ошибка");
        } catch (ArrayIndexOutOfBoundsException e) {
            System.out.println("Индекс вне границ");
        } catch (Exception e) {
            System.out.println("Другая ошибка");
        }

        // multi-catch
        try {
            risky(2);
        } catch (ArithmeticException | ArrayIndexOutOfBoundsException e) {
            System.out.println("Одна из двух ошибок: " + e.getMessage());
        }
    }
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 4</div>
            <p class="task-text">Создайте checked-исключение <code>InsufficientFundsException extends Exception</code> с конструктором от сообщения. Класс <code>Account</code> с полем <code>double balance</code> и методом <code>void withdraw(double amount) throws InsufficientFundsException</code>: если <code>amount &gt; balance</code> — выбросьте исключение, иначе уменьшите баланс. В <code>main</code> обработайте его.</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans9">Показать ответ</button>
        <div id="ans9" class="answer" role="region" aria-label="Ответ на задание 4">
          <strong>Пример решения:</strong>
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
            throw new InsufficientFundsException("Недостаточно средств на счёте");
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
            <div class="task-num">Задание 5</div>
            <p class="task-text">Напишите метод <code>static void readFirstLine(String path) throws IOException</code>, который в <code>try-with-resources</code> открывает <code>BufferedReader</code> вокруг <code>FileReader</code> и печатает первую строку файла. В <code>main</code> вызовите метод для несуществующего файла и обработайте <code>IOException</code>.</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans10">Показать ответ</button>
        <div id="ans10" class="answer" role="region" aria-label="Ответ на задание 5">
          <strong>Пример решения:</strong>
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
            System.out.println("Ошибка чтения файла");
        }
    }
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 6</div>
            <p class="task-text">Исправьте антипаттерн: метод ловит <code>IOException</code> и выбрасывает новое <code>RuntimeException</code> <em>без</em> передачи причины. Перепишите так, чтобы исходное исключение передавалось как <code>cause</code>. Кратко в комментарии: зачем это нужно.</p>
<pre><code class="language-java">static void load() {
    try {
        throw new IOException("disk");
    } catch (IOException e) {
        throw new RuntimeException("Не удалось загрузить конфигурацию");
    }
}</code></pre>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans11">Показать ответ</button>
        <div id="ans11" class="answer" role="region" aria-label="Ответ на задание 6">
          <strong>Пример решения:</strong>
<pre><code class="language-java">import java.io.IOException;

public class Demo {
    static void load() {
        try {
            throw new IOException("disk");
        } catch (IOException e) {
            // передаём cause — stack trace исходной ошибки не теряется (Caused by: ...)
            throw new RuntimeException("Не удалось загрузить конфигурацию", e);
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

src = SRC.read_text(encoding="utf-8")
head = src[: src.index("<body>")]
top_and_open = src[src.index("<body>") : src.index('<div class="lesson-card">') + len('<div class="lesson-card">')]
script = src[src.index("  <script>") :]

html = (
    head.replace("Задания — Class Types", "Задания — Exceptions")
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
