# -*- coding: utf-8 -*-
"""Assemble RU lesson M6 L02 Creational Design Patterns."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "lessons" / "004 Database" / "RU" / "01_database_fundamentals.html"
OUT_DIR = ROOT / "lessons" / "006 Design Patterns" / "RU"
OUT = OUT_DIR / "02_creational_design_patterns.html"

BODY = r"""
      <h1>Модуль 6: Шаблоны проектирования</h1>
      <h2>Порождающие шаблоны проектирования<br><span style="font-size:20px; font-weight:400; color:var(--ink-soft);">Creational Design Patterns</span></h2>

<p>Создание объекта через <code>new ConcreteClass()</code> в десяти местах кода жёстко привязывает клиентов к реализации. <strong>Порождающие (creational) паттерны</strong> выносят правила создания в отдельное место: фабрику, строителя, прототип или контролируемый единственный экземпляр.</p>
<p>Цель урока — разобрать пять паттернов GoF: <strong>Factory Method</strong>, <strong>Abstract Factory</strong>, <strong>Builder</strong>, <strong>Prototype</strong>, <strong>Singleton</strong> — с Java-примерами, плюсами/минусами и критериями выбора. Structural — в следующем уроке.</p>
<hr />

<h3>2.1. Зачем отделять создание</h3>
<figure class="figure">
  <img src="images/l02_01_why.svg" alt="Зачем creational паттерны">
  <figcaption>Рис. 1. Creational отделяет «нужен продукт» от «какой класс и с какими параметрами создать».</figcaption>
</figure>

<p>Типичные боли «голого» <code>new</code>:</p>
<ul>
<li>смена реализации требует правок во всех клиентах;</li>
<li>сложная инициализация дублируется;</li>
<li>в тестах трудно подставить fake/mock;</li>
<li>нужны семейства согласованных объектов (UI theme, SQL dialect).</li>
</ul>
<p>Паттерны не запрещают <code>new</code> — они <strong>локализуют</strong> его.</p>
<hr />

<h3>2.2. Factory Method</h3>
<figure class="figure">
  <img src="images/l02_02_factory_method.svg" alt="Factory Method">
  <figcaption>Рис. 2. Creator объявляет factoryMethod; конкретный подкласс решает, какой Product вернуть.</figcaption>
</figure>

<p><strong>Intent:</strong> определить интерфейс создания объекта, но позволить подклассам решать, экземпляр какого класса создавать.</p>
<pre><code>interface Document { void open(); }

abstract class Application {
    // фабричный метод
    protected abstract Document createDocument();

    public void newDocument() {
        Document doc = createDocument();
        doc.open();
    }
}

class TextApp extends Application {
    @Override protected Document createDocument() {
        return new TextDocument();
    }
}</code></pre>
<p><strong>Когда:</strong> каркас знает <em>когда</em> создавать, но не знает <em>какой</em> конкретный тип; вариации — через наследование.</p>
<p><strong>В Java:</strong> похожий дух у фабричных методов в коллекциях (<code>List.of</code>), у <code>ExecutorService</code>-фабрик, у framework hooks («переопредели create…»).</p>
<p><strong>Минус:</strong> на каждое семейство продуктов может расти иерархия Creator — не путайте с простой static-factory функцией (это родственная идея, но не полный GoF-паттерн).</p>
<hr />

<h3>2.3. Abstract Factory</h3>
<figure class="figure">
  <img src="images/l02_03_abstract_factory.svg" alt="Abstract Factory">
  <figcaption>Рис. 3. Фабрика создаёт целое семейство согласованных продуктов (тема Win / Mac).</figcaption>
</figure>

<p><strong>Intent:</strong> предоставить интерфейс для создания <em>семейств</em> связанных объектов без указания конкретных классов.</p>
<pre><code>interface UIFactory {
    Button createButton();
    Checkbox createCheckbox();
}

class WinFactory implements UIFactory {
    public Button createButton() { return new WinButton(); }
    public Checkbox createCheckbox() { return new WinCheckbox(); }
}

// клиент зависит только от UIFactory + Button/Checkbox
void render(UIFactory f) {
    f.createButton().paint();
    f.createCheckbox().paint();
}</code></pre>
<p><strong>Отличие от Factory Method:</strong> FM — один продукт (часто через наследование Creator); AF — <strong>несколько</strong> продуктов одной «линейки», клиент работает с абстрактной фабрикой.</p>
<p><strong>Когда:</strong> темы UI, драйверы БД + диалекты SQL, платформенные адаптеры, набор codec’ов одного формата.</p>
<hr />

<h3>2.4. Builder</h3>
<figure class="figure">
  <img src="images/l02_04_builder.svg" alt="Builder">
  <figcaption>Рис. 4. Пошаговая сборка сложного Product; Director опционален.</figcaption>
</figure>

<p><strong>Intent:</strong> отделить конструирование сложного объекта от его представления, чтобы один процесс сборки мог давать разные представления (или просто собрать immutable-объект с кучей полей).</p>
<pre><code>public final class HttpRequest {
    private final String url;
    private final String method;
    private final Map&lt;String, String&gt; headers;

    private HttpRequest(Builder b) { /* copy fields */ }

    public static class Builder {
        private String url;
        private String method = "GET";
        private Map&lt;String, String&gt; headers = new HashMap&lt;&gt;();

        public Builder url(String url) { this.url = url; return this; }
        public Builder method(String m) { this.method = m; return this; }
        public Builder header(String k, String v) { headers.put(k, v); return this; }
        public HttpRequest build() {
            Objects.requireNonNull(url);
            return new HttpRequest(this);
        }
    }
}

HttpRequest req = new HttpRequest.Builder()
    .url("https://api.example")
    .method("POST")
    .header("Accept", "application/json")
    .build();</code></pre>
<p><strong>Когда:</strong> много опциональных параметров, телескопические конструкторы, нужна валидация перед созданием, immutable DTO.</p>
<p><strong>В экосистеме:</strong> <code>StringBuilder</code> (имя!), Lombok <code>@Builder</code>, билдеры в JDBC/HTTP-клиентах.</p>
<hr />

<h3>2.5. Prototype</h3>
<figure class="figure">
  <img src="images/l02_05_singleton_proto.svg" alt="Singleton и Prototype">
  <figcaption>Рис. 5. Singleton — один экземпляр; Prototype — новые объекты копированием образца.</figcaption>
</figure>

<p><strong>Intent:</strong> создавать объекты путём копирования существующего прототипа, когда создание «с нуля» дорого или сложно сконфигурировать.</p>
<pre><code>class Shape implements Cloneable {
    int x, y;
    public Shape copy() {
        try { return (Shape) super.clone(); } // shallow!
        catch (CloneNotSupportedException e) { throw new AssertionError(e); }
    }
}</code></pre>
<p>В современной Java чаще предпочитают <strong>copy-конструктор</strong>, фабрику <code>copyOf</code> или явное глубокое копирование — <code>Object.clone()</code> капризен (shallow copy, Cloneable).</p>
<p><strong>Когда:</strong> редакторы с «дублировать объект», игровые сущности из шаблона, дорогая инициализация (загрузка ресурсов) уже сделана на прототипе.</p>
<hr />

<h3>2.6. Singleton</h3>
<p><strong>Intent:</strong> гарантировать, что у класса есть только один экземпляр, и предоставить глобальную точку доступа.</p>
<pre><code>public enum AppConfig {
    INSTANCE;
    public String getDbUrl() { /* ... */ }
}</code></pre>
<p>Enum-singleton в Java — простой и относительно безопасный способ (защита от рефлексии/сериализации лучше наивного lazy-поля).</p>
<p><strong>Плюсы:</strong> единый ресурс (логгер, кеш конфигурации «на процесс»).</p>
<p><strong>Минусы (часто решающие):</strong></p>
<ul>
<li>скрытая глобальная зависимость — тесты и параллельные сценарии страдают;</li>
<li>жизненный цикл сложно контролировать (когда инициализировать, как сбросить);</li>
<li>в многопоточности наивная реализация ошибочна без correct publication;</li>
<li>в Spring/DI тот же смысл часто даёт <strong>bean scope singleton</strong> контейнера — без ручного паттерна.</li>
</ul>
<p><strong>Правило:</strong> сначала спросите, нужен ли именно глобальный единственный объект или достаточно «один на контекст приложения» через DI.</p>
<hr />

<h3>2.7. Как выбирать</h3>
<figure class="figure">
  <img src="images/l02_06_choose.svg" alt="Выбор creational паттерна">
  <figcaption>Рис. 6. Краткая карта выбора; Singleton — с особой осторожностью.</figcaption>
</figure>

<table>
<thead>
<tr><th>Нужно</th><th>Частый выбор</th></tr>
</thead>
<tbody>
<tr><td>Подкласс решает тип продукта</td><td>Factory Method</td></tr>
<tr><td>Согласованное семейство продуктов</td><td>Abstract Factory</td></tr>
<tr><td>Много шагов / опций сборки</td><td>Builder</td></tr>
<tr><td>Новый объект ≈ копия настроенного</td><td>Prototype</td></tr>
<tr><td>Строго один экземпляр на JVM/процесс</td><td>Singleton (или DI-scope)</td></tr>
<tr><td>Просто «удобный конструктор»</td><td>static factory method (не обязательно GoF)</td></tr>
</tbody>
</table>
<hr />

<h3>2.8. Связь с DI и Spring</h3>
<p>Контейнер зависимостей — мощная «фабрика приложения»: он создаёт граф объектов по конфигурации. Многие ручные Abstract Factory / Singleton в enterprise-коде заменяются на:</p>
<ul>
<li>инъекцию интерфейса;</li>
<li><code>@Configuration</code> + <code>@Bean</code>;</li>
<li>профили / conditional beans вместо ручного выбора фабрики.</li>
</ul>
<p>Паттерны всё равно полезны: вы понимаете, <em>какую проблему</em> решает контейнер, и когда нужна локальная фабрика внутри домена (не всё должно быть Spring-бином).</p>
<hr />

<h3>2.9. Углублённый уровень: для Middle/Senior</h3>
<p><strong>1. Static factory vs Factory Method.</strong> <code>Integer.valueOf</code> — static factory (кэш, имена); GoF Factory Method — полиморфизм через наследование/переопределение.</p>
<p><strong>2. Телескопический конструктор → Builder → record.</strong> Для простых DTO records + компактные конструкторы иногда достаточны; Builder — когда опций много.</p>
<p><strong>3. Thread-safe Singleton.</strong> Initialization-on-demand holder, enum; double-checked locking требует <code>volatile</code> (исторический грабель).</p>
<p><strong>4. Deep vs shallow copy.</strong> Prototype ломается на вложенных мутабельных полях — документируйте семантику копирования.</p>
<p><strong>5. Abstract Factory + DI.</strong> Часто одна реализация фабрики регистрируется на профиль окружения (dev/prod UI или vendor).</p>
<hr />

<h3>2.10. Основные термины этой темы</h3>
<table>
<thead>
<tr><th>Термин</th><th>Значение</th></tr>
</thead>
<tbody>
<tr><td>Creational pattern</td><td>Паттерн, управляющий созданием объектов</td></tr>
<tr><td>Factory Method</td><td>Создание делегируется подклассу / методу</td></tr>
<tr><td>Abstract Factory</td><td>Фабрика семейств связанных продуктов</td></tr>
<tr><td>Builder</td><td>Пошаговая сборка сложного объекта</td></tr>
<tr><td>Prototype</td><td>Создание копированием образца</td></tr>
<tr><td>Singleton</td><td>Единственный экземпляр + глобальный доступ</td></tr>
<tr><td>Product</td><td>Создаваемый объект (роль в паттерне)</td></tr>
<tr><td>Static factory method</td><td>Статический метод создания (близкая практика)</td></tr>
</tbody>
</table>
<hr />

<h3>2.11. Краткое резюме</h3>
<ul>
<li>Creational-паттерны локализуют и гибко организуют создание объектов.</li>
<li>Factory Method — тип продукта выбирает подкласс; Abstract Factory — семейства продуктов.</li>
<li>Builder — сложная/пошаговая сборка; Prototype — копирование; Singleton — один экземпляр (осторожно).</li>
<li>В современном Java многие задачи закрывает DI; паттерны остаются языком проектирования и точечным инструментом.</li>
<li>Выбирайте по потребности, а не по желанию «использовать паттерн».</li>
</ul>

      <div class="next-topic">
        <em>Следующая тема:</em> <strong>Structural Design Patterns</strong> — Adapter, Decorator, Facade, Proxy, Composite и другие способы собирать структуры классов.
      </div>
"""

src = SRC.read_text(encoding="utf-8")
head = src[: src.index("<body>")]
head = head.replace(
    "Database Fundamentals — Lesson 1",
    "Creational Design Patterns — Lesson 2",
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
