# -*- coding: utf-8 -*-
"""Assemble RU lesson M6 L04 Behavioral Design Patterns."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "lessons" / "004 Database" / "RU" / "01_database_fundamentals.html"
OUT_DIR = ROOT / "lessons" / "006 Design Patterns" / "RU"
OUT = OUT_DIR / "04_behavioral_design_patterns.html"

BODY = r"""
      <h1>Модуль 6: Шаблоны проектирования</h1>
      <h2>Поведенческие шаблоны проектирования<br><span style="font-size:20px; font-weight:400; color:var(--ink-soft);">Behavioral Design Patterns</span></h2>

<p>Creational отвечали «как создать», Structural — «как собрать». <strong>Behavioral (поведенческие)</strong> паттерны описывают <strong>взаимодействие</strong>: как распределить алгоритмы, события, запросы и состояния между объектами, чтобы код оставался гибким.</p>
<p>Фокус урока: <strong>Strategy</strong>, <strong>Observer</strong>, <strong>Command</strong>, <strong>Template Method</strong>, <strong>State</strong> — плюс краткий обзор Chain of Responsibility, Iterator, Mediator, Visitor, Memento. Это финальный урок модуля 6 и всего текущего курса по outline.</p>
<hr />

<h3>4.1. Зачем поведенческие паттерны</h3>
<figure class="figure">
  <img src="images/l04_01_why.svg" alt="Зачем behavioral паттерны">
  <figcaption>Рис. 1. Вместо гигантских switch и жёстких связей — сменные роли и слабая связанность.</figcaption>
</figure>

<p>Типичные боли:</p>
<ul>
<li>выбор алгоритма через разрастающийся <code>if/else</code>;</li>
<li>один объект знает слишком много о других;</li>
<li>нужны undo, очередь задач, подписки на события;</li>
<li>поведение объекта резко меняется в разных режимах (статусы заказа, соединение).</li>
</ul>
<hr />

<h3>4.2. Strategy</h3>
<figure class="figure">
  <img src="images/l04_02_strategy.svg" alt="Strategy">
  <figcaption>Рис. 2. Context делегирует работу объекту Strategy; стратегии взаимозаменяемы.</figcaption>
</figure>

<p><strong>Intent:</strong> определить семейство алгоритмов, инкапсулировать каждый и сделать их взаимозаменяемыми.</p>
<pre><code>interface PayStrategy {
    void pay(int amount);
}

class CardPay implements PayStrategy {
    public void pay(int amount) { /* банк */ }
}
class CryptoPay implements PayStrategy {
    public void pay(int amount) { /* кошелёк */ }
}

class Checkout {
    private PayStrategy strategy;
    void setStrategy(PayStrategy s) { this.strategy = s; }
    void process(int amount) { strategy.pay(amount); }
}</code></pre>
<p><strong>В Java:</strong> <code>Comparator</code>, Streams с передаваемой функцией, выбор сериализатора/валидатора. Лямбды часто заменяют однометодные strategy-классы.</p>
<p><strong>vs Template Method:</strong> Strategy — композиция (сменить алгоритм снаружи); Template Method — наследование (задать шаги в подклассе).</p>
<hr />

<h3>4.3. Observer</h3>
<figure class="figure">
  <img src="images/l04_03_observer.svg" alt="Observer">
  <figcaption>Рис. 3. Subject уведомляет всех зарегистрированных Observer о изменении.</figcaption>
</figure>

<p><strong>Intent:</strong> при изменении одного объекта автоматически оповестить всех зависимых.</p>
<pre><code>interface Observer { void update(String event); }

class EventBus {
    private final List&lt;Observer&gt; observers = new ArrayList&lt;&gt;();
    void subscribe(Observer o) { observers.add(o); }
    void publish(String event) {
        for (Observer o : observers) o.update(event);
    }
}</code></pre>
<p><strong>В Java / экосистеме:</strong> слушатели UI, <code>PropertyChangeSupport</code>, реактивные потоки, Spring <code>ApplicationEventPublisher</code>, message brokers (масштабнее, но та же идея pub/sub).</p>
<p><strong>Риски:</strong> порядок уведомлений, утечки подписок (забыли unsubscribe), тяжёлая работа в callback на потоке издателя.</p>
<hr />

<h3>4.4. Command</h3>
<figure class="figure">
  <img src="images/l04_04_command.svg" alt="Command">
  <figcaption>Рис. 4. Запрос становится объектом: Invoker вызывает Command, тот — Receiver.</figcaption>
</figure>

<p><strong>Intent:</strong> инкапсулировать запрос как объект — чтобы ставить в очередь, логировать, поддерживать отмену.</p>
<pre><code>interface Command {
    void execute();
    void undo();
}

class LightOnCommand implements Command {
    private final Light light;
    public void execute() { light.on(); }
    public void undo() { light.off(); }
}

class Remote {
    private Command slot;
    void setCommand(Command c) { slot = c; }
    void press() { slot.execute(); }
}</code></pre>
<p><strong>Когда:</strong> кнопки UI, макросы, job queue, undo/redo в редакторе. Связь с пулами потоков: <code>Runnable</code>/<code>Callable</code> — упрощённая «команда без undo».</p>
<hr />

<h3>4.5. Template Method</h3>
<figure class="figure">
  <img src="images/l04_05_template_state.svg" alt="Template Method и State">
  <figcaption>Рис. 5. Template Method фиксирует каркас; State меняет поведение вместе с режимом объекта.</figcaption>
</figure>

<p><strong>Intent:</strong> определить скелет алгоритма в базовом классе, отложив некоторые шаги подклассам.</p>
<pre><code>abstract class DataImporter {
    public final void importFile(Path path) { // template
        byte[] raw = read(path);
        Object data = parse(raw);   // hook
        validate(data);             // hook
        save(data);
    }
    protected abstract Object parse(byte[] raw);
    protected void validate(Object data) { /* default ok */ }
    protected abstract void save(Object data);
}</code></pre>
<p>Ключ — <code>final</code> на шаблоне: порядок шагов не ломают. Хуки могут быть абстрактными или с default-реализацией.</p>
<p><strong>В Java:</strong> каркасы в servlet/`HttpServlet` (service → doGet), многие abstract-классы библиотек.</p>
<hr />

<h3>4.6. State</h3>
<p><strong>Intent:</strong> позволить объекту менять поведение при смене внутреннего состояния — так, будто сменился класс.</p>
<pre><code>interface OrderState {
    void pay(Order ctx);
    void ship(Order ctx);
}

class NewState implements OrderState {
    public void pay(Order ctx) { ctx.setState(new PaidState()); }
    public void ship(Order ctx) { throw new IllegalStateException(); }
}

class Order {
    private OrderState state = new NewState();
    void setState(OrderState s) { state = s; }
    void pay() { state.pay(this); }
    void ship() { state.ship(this); }
}</code></pre>
<p><strong>vs Strategy:</strong> оба делегируют «объекту поведения». Strategy обычно выбирает клиент; State часто <em>сам</em> переключает следующее состояние внутри переходов.</p>
<p><strong>Когда:</strong> конечные автоматы, протоколы, UI-режимы, статусы документа/заказа.</p>
<hr />

<h3>4.7. Обзор остальных GoF behavioral</h3>
<figure class="figure">
  <img src="images/l04_06_others.svg" alt="Другие behavioral паттерны">
  <figcaption>Рис. 6. Цепочки, итераторы, посредники, посетители и снимки состояния.</figcaption>
</figure>

<table>
<thead>
<tr><th>Паттерн</th><th>Суть</th><th>Где встретить</th></tr>
</thead>
<tbody>
<tr><td>Chain of Responsibility</td><td>Запрос идёт по цепочке обработчиков, пока кто-то не обработает</td><td>фильтры servlet, middleware, логгеры</td></tr>
<tr><td>Iterator</td><td>Последовательный доступ к элементам без раскрытия структуры</td><td><code>java.util.Iterator</code>, for-each</td></tr>
<tr><td>Mediator</td><td>Объекты общаются через посредника, а не напрямую</td><td>UI-диалоги, chat hub, иногда event bus</td></tr>
<tr><td>Memento</td><td>Снимок внутреннего состояния для отката</td><td>undo, черновики</td></tr>
<tr><td>Visitor</td><td>Новая операция над структурой без изменения элементов</td><td>обход AST, отчёты по дереву</td></tr>
<tr><td>Interpreter</td><td>Грамматика → объекты, интерпретация выражений</td><td>простые DSL, редко «в лоб»</td></tr>
</tbody>
</table>
<hr />

<h3>4.8. Как выбирать behavioral-паттерн</h3>
<table>
<thead>
<tr><th>Нужно</th><th>Частый выбор</th></tr>
</thead>
<tbody>
<tr><td>Сменить алгоритм на лету</td><td>Strategy</td></tr>
<tr><td>Оповестить многих о событии</td><td>Observer</td></tr>
<tr><td>Очередь / undo / макрос действий</td><td>Command</td></tr>
<tr><td>Общий каркас, разные шаги</td><td>Template Method</td></tr>
<tr><td>Поведение = текущий режим</td><td>State</td></tr>
<tr><td>Цепочка фильтров</td><td>Chain of Responsibility</td></tr>
<tr><td>Убрать «каждый знает каждого»</td><td>Mediator (или события)</td></tr>
</tbody>
</table>
<hr />

<h3>4.9. Углублённый уровень: для Middle/Senior</h3>
<p><strong>1. Лямбды vs классы.</strong> Однометодные Strategy/Command часто = functional interface; именованные классы нужны, когда есть состояние, undo или несколько методов.</p>
<p><strong>2. Observer и порядок.</strong> Документируйте синхронность; для тяжёлой работы — отдельный executor, иначе блокируете издателя.</p>
<p><strong>3. State explosion.</strong> Много состояний × много событий → таблица переходов или библиотека FSM, а не десятки классов «на глаз».</p>
<p><strong>4. Visitor и double dispatch.</strong> Мощен на стабильных структурах; хрупок, если часто добавляют новые типы элементов.</p>
<p><strong>5. События вместо Mediator.</strong> В больших системах pub/sub масштабируется лучше «божественного» посредника — но появляется сложность трассировки.</p>
<hr />

<h3>4.10. Основные термины этой темы</h3>
<table>
<thead>
<tr><th>Термин</th><th>Значение</th></tr>
</thead>
<tbody>
<tr><td>Behavioral pattern</td><td>Паттерн взаимодействия и распределения обязанностей</td></tr>
<tr><td>Strategy</td><td>Взаимозаменяемый алгоритм</td></tr>
<tr><td>Observer</td><td>Подписка на уведомления Subject</td></tr>
<tr><td>Command</td><td>Запрос как объект</td></tr>
<tr><td>Template Method</td><td>Каркас алгоритма в базовом классе</td></tr>
<tr><td>State</td><td>Поведение зависит от текущего состояния</td></tr>
<tr><td>Invoker / Receiver</td><td>Роли в Command: кто запускает / кто исполняет</td></tr>
<tr><td>Publish–subscribe</td><td>Модель событий, родственная Observer</td></tr>
</tbody>
</table>
<hr />

<h3>4.11. Краткое резюме модуля 6</h3>
<ul>
<li><strong>Intro</strong> — паттерн как язык и каталог; без overengineering.</li>
<li><strong>Creational</strong> — гибкое создание объектов.</li>
<li><strong>Structural</strong> — сборка структур и обёрток.</li>
<li><strong>Behavioral</strong> — алгоритмы, события, команды, состояния.</li>
</ul>
<ul>
<li>Strategy / Observer / Command / Template Method / State — рабочий минимум для большинства Java-проектов.</li>
<li>Многие паттерны уже «вшиты» в JDK и Spring: Comparator, Iterator, события, proxy/AOP, очереди задач.</li>
<li>Имя паттерна на ревью полезно, только если структура действительно ему соответствует.</li>
</ul>

      <div class="next-topic">
        <em>Курс по текущему оглавлению завершён.</em> Модули 1–6 закрыты на RU. При необходимости дальше — задания (Tasks), переводы EN/AM или новые темы.
      </div>
"""

src = SRC.read_text(encoding="utf-8")
head = src[: src.index("<body>")]
head = head.replace(
    "Database Fundamentals — Lesson 1",
    "Behavioral Design Patterns — Lesson 4",
)
top_and_open = src[
    src.index("<body>") : src.index('<div class="lesson-card">')
    + len('<div class="lesson-card">')
]
script = src[src.index("  <script>") :]

html = (
    head
    + top_and_open
    + "\n"
    + BODY.rstrip()
    + "\n    </div>\n  </div>\n\n"
    + script
)

if "\ufffd" in html:
    raise SystemExit("U+FFFD in output")

OUT_DIR.mkdir(parents=True, exist_ok=True)
for name in re.findall(r'src="images/([^"]+)"', html):
    p = OUT_DIR / "images" / name
    if not p.exists():
        raise SystemExit(f"missing image {name}")
    bad = sum(1 for c in p.read_bytes() if c < 32 and c not in (9, 10, 13))
    if bad:
        raise SystemExit(f"bad svg {name}: {bad} ctrl")

OUT.write_text(html, encoding="utf-8")
print("OK", OUT.name, "bytes=", OUT.stat().st_size, "figures=", html.count('class="figure"'))
