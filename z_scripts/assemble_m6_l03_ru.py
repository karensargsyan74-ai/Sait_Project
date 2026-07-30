# -*- coding: utf-8 -*-
"""Assemble RU lesson M6 L03 Structural Design Patterns."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "lessons" / "004 Database" / "RU" / "01_database_fundamentals.html"
OUT_DIR = ROOT / "lessons" / "006 Design Patterns" / "RU"
OUT = OUT_DIR / "03_structural_design_patterns.html"

BODY = r"""
      <h1>Модуль 6: Шаблоны проектирования</h1>
      <h2>Структурные шаблоны проектирования<br><span style="font-size:20px; font-weight:400; color:var(--ink-soft);">Structural Design Patterns</span></h2>

<p>Порождающие паттерны отвечали на вопрос «как создать». <strong>Структурные (structural)</strong> отвечают: <strong>как собрать</strong> классы и объекты так, чтобы интерфейсы стыковались, поведение наращивалось без взрыва иерархий, а сложные подсистемы выглядели просто снаружи.</p>
<p>Разберём ключевые паттерны GoF: <strong>Adapter</strong>, <strong>Decorator</strong>, <strong>Facade</strong>, <strong>Proxy</strong>, <strong>Composite</strong>, а также кратко <strong>Bridge</strong> и <strong>Flyweight</strong>. Behavioral — в следующем уроке.</p>
<hr />

<h3>3.1. Зачем структурные паттерны</h3>
<figure class="figure">
  <img src="images/l03_01_why.svg" alt="Зачем structural паттерны">
  <figcaption>Рис. 1. Structural помогает стыковать API, упрощать вход в подсистему и наращивать поведение композицией.</figcaption>
</figure>

<p>Типичные ситуации:</p>
<ul>
<li>есть готовая библиотека с «неудобным» интерфейсом;</li>
<li>нужно добавить логирование/кэш/сжатие без правки исходного класса;</li>
<li>клиенту не нужно знать о десятках классов подсистемы;</li>
<li>дерево папок/меню/UI-компонентов должно обрабатываться единообразно.</li>
</ul>
<hr />

<h3>3.2. Adapter</h3>
<figure class="figure">
  <img src="images/l03_02_adapter.svg" alt="Adapter">
  <figcaption>Рис. 2. Adapter приводит Adaptee к интерфейсу Target, который ожидает Client.</figcaption>
</figure>

<p><strong>Intent:</strong> преобразовать интерфейс одного класса в интерфейс, который ожидают клиенты.</p>
<pre><code>interface JsonParser { Map&lt;String, Object&gt; parse(String raw); }

// сторонняя библиотека
class LegacyXmlTool {
    public Document loadXml(String raw) { /* ... */ }
}

class XmlToJsonAdapter implements JsonParser {
    private final LegacyXmlTool tool = new LegacyXmlTool();
    public Map&lt;String, Object&gt; parse(String raw) {
        Document doc = tool.loadXml(raw);
        return convert(doc);
    }
}</code></pre>
<p><strong>Object adapter</strong> (композиция, как выше) vs <strong>class adapter</strong> (множественное наследование — в Java редко, интерфейсы + делегирование).</p>
<p><strong>В Java:</strong> <code>Arrays.asList</code>, <code>InputStreamReader</code> (байты → символы), адаптеры JDBC/JPA к доменным портам.</p>
<p><strong>Не путать с Facade:</strong> Adapter меняет форму API под клиента; Facade упрощает доступ к <em>своей</em> подсистеме.</p>
<hr />

<h3>3.3. Decorator</h3>
<figure class="figure">
  <img src="images/l03_03_decorator.svg" alt="Decorator">
  <figcaption>Рис. 3. Цепочка декораторов оборачивает Component и добавляет обязанности.</figcaption>
</figure>

<p><strong>Intent:</strong> динамически возложить дополнительные обязанности на объект, альтернатива глубокому наследованию.</p>
<pre><code>interface DataSource {
    void write(String data);
    String read();
}

class FileDataSource implements DataSource { /* ... */ }

abstract class DataSourceDecorator implements DataSource {
    protected final DataSource wrappee;
    DataSourceDecorator(DataSource w) { this.wrappee = w; }
}

class EncryptionDecorator extends DataSourceDecorator {
    public void write(String data) { wrappee.write(encrypt(data)); }
    public String read() { return decrypt(wrappee.read()); }
}

DataSource ds = new EncryptionDecorator(
    new CompressionDecorator(new FileDataSource("file.dat")));</code></pre>
<p><strong>Классика JDK:</strong> <code>BufferedInputStream</code>, <code>GZIPInputStream</code>, <code>InputStreamReader</code> — поток оборачивается потоком.</p>
<p><strong>vs Proxy:</strong> оба — обёртки с тем же интерфейсом. Decorator <em>добавляет</em> поведение; Proxy <em>контролирует</em> доступ (часто один к одному с real subject).</p>
<hr />

<h3>3.4. Facade</h3>
<figure class="figure">
  <img src="images/l03_04_facade_proxy.svg" alt="Facade и Proxy">
  <figcaption>Рис. 4. Facade — простой фасад над сложным; Proxy — заместитель с тем же контрактом.</figcaption>
</figure>

<p><strong>Intent:</strong> предоставить унифицированный простой интерфейс к набору интерфейсов подсистемы.</p>
<pre><code>class VideoConversionFacade {
    public File convert(String fileName, String format) {
        VideoFile file = new VideoFile(fileName);
        Codec source = CodecFactory.extract(file);
        Codec dest = CodecFactory.forFormat(format);
        Buffer buffer = BitrateReader.read(file, source);
        File result = new Converter().convert(buffer, dest);
        return AudioMixer.fix(result);
    }
}</code></pre>
<p>Клиент знает один метод; внутри — оркестрация. Facade не «прячет навсегда» детали: продвинутым клиентам можно дать доступ глубже.</p>
<p><strong>Когда:</strong> библиотека слишком «шумная», нужно стабильное API модуля для остального приложения.</p>
<hr />

<h3>3.5. Proxy</h3>
<p><strong>Intent:</strong> подставить суррогат вместо реального объекта, чтобы контролировать доступ.</p>
<pre><code>interface Image { void display(); }

class RealImage implements Image {
    RealImage(String path) { loadFromDisk(path); }
    public void display() { /* draw */ }
}

class LazyImageProxy implements Image {
    private final String path;
    private RealImage real;
    public void display() {
        if (real == null) real = new RealImage(path);
        real.display();
    }
}</code></pre>
<p>Виды: <strong>virtual</strong> (ленивая загрузка), <strong>protection</strong> (права), <strong>remote</strong> (заглушка сети), <strong>smart reference</strong> (счётчик, кэш, логирование доступа).</p>
<p><strong>В Java/Spring:</strong> динамические прокси JDK/CGLIB, транзакции и security через proxy вокруг бина, <code>java.lang.reflect.Proxy</code>.</p>
<hr />

<h3>3.6. Composite</h3>
<figure class="figure">
  <img src="images/l03_05_composite.svg" alt="Composite">
  <figcaption>Рис. 5. Листья и составные узлы разделяют общий интерфейс Component.</figcaption>
</figure>

<p><strong>Intent:</strong> скомпоновать объекты в дерево и работать с ним так же, как с единичным объектом.</p>
<pre><code>interface FileSystemNode {
    void print(String indent);
}

class FileNode implements FileSystemNode {
    private final String name;
    public void print(String indent) { System.out.println(indent + name); }
}

class FolderNode implements FileSystemNode {
    private final String name;
    private final List&lt;FileSystemNode&gt; children = new ArrayList&lt;&gt;();
    public void add(FileSystemNode n) { children.add(n); }
    public void print(String indent) {
        System.out.println(indent + name + "/");
        for (FileSystemNode c : children) c.print(indent + "  ");
    }
}</code></pre>
<p><strong>Когда:</strong> UI-деревья, меню, выражения, оргструктуры, файловые системы.</p>
<p><strong>Нюанс:</strong> методы <code>add/remove</code> только у составных узлов — либо в общем интерфейсе (проще клиенту, слабее типобезопасность), либо только у Composite (строже).</p>
<hr />

<h3>3.7. Bridge (кратко)</h3>
<figure class="figure">
  <img src="images/l03_06_bridge_fly.svg" alt="Bridge и Flyweight">
  <figcaption>Рис. 6. Bridge разделяет абстракцию и реализацию; Flyweight делит общее состояние.</figcaption>
</figure>

<p><strong>Intent:</strong> отделить абстракцию от реализации, чтобы обе могли меняться независимо (избежать «картезианского произведения» подклассов: Shape×Color×Renderer).</p>
<pre><code>interface Renderer { void drawCircle(float r); }
class VectorRenderer implements Renderer { /* ... */ }
class RasterRenderer implements Renderer { /* ... */ }

abstract class Shape {
    protected final Renderer renderer;
    Shape(Renderer r) { this.renderer = r; }
}
class Circle extends Shape {
    void draw() { renderer.drawCircle(radius); }
}</code></pre>
<p>На практике часто выглядит как «абстракция держит ссылку на implementor» — близко к хорошему DIP.</p>
<hr />

<h3>3.8. Flyweight (кратко)</h3>
<p><strong>Intent:</strong> эффективно поддерживать множество мелких объектов, разделяя общее (<em>intrinsic</em>) состояние и вынося уникальное (<em>extrinsic</em>) наружу.</p>
<p>Пример: символы в текстовом редакторе — глиф/шрифт shared, позиция на экране — внешняя. В Java идея близка к пулу строк (<code>String</code> pool) и кэшу immutable value-объектов.</p>
<p><strong>Когда:</strong> миллионы похожих объектов, память критична. <strong>Не когда:</strong> объектов мало или состояние почти не разделяется — усложнение без выигрыша.</p>
<hr />

<h3>3.9. Как не перепутать похожие паттерны</h3>
<table>
<thead>
<tr><th>Паттерн</th><th>Главный вопрос</th></tr>
</thead>
<tbody>
<tr><td>Adapter</td><td>Как стыковать <em>несовместимые</em> интерфейсы?</td></tr>
<tr><td>Decorator</td><td>Как <em>добавить</em> поведение, сохранив интерфейс?</td></tr>
<tr><td>Proxy</td><td>Как <em>контролировать</em> доступ к объекту?</td></tr>
<tr><td>Facade</td><td>Как <em>упростить</em> вход в подсистему?</td></tr>
<tr><td>Composite</td><td>Как единообразно работать с деревом?</td></tr>
<tr><td>Bridge</td><td>Как развести две оси изменения?</td></tr>
<tr><td>Flyweight</td><td>Как сэкономить память на массе похожих объектов?</td></tr>
</tbody>
</table>
<hr />

<h3>3.10. Углублённый уровень: для Middle/Senior</h3>
<p><strong>1. Decorator vs наследование.</strong> Комбинаторика обязанностей (логирование×шифрование×сжатие) убивает иерархию классов — композиция побеждает.</p>
<p><strong>2. Spring AOP Proxy.</strong> Самовызов метода внутри класса обходит proxy — классическая ловушка транзакций.</p>
<p><strong>3. Facade как граница модуля.</strong> Публичный API пакета часто и есть facade; внутренние классы не экспортируйте без нужды.</p>
<p><strong>4. Adapter на границах.</strong> Anti-Corruption Layer в DDD — по сути адаптеры к чужим моделям.</p>
<p><strong>5. Composite + Visitor.</strong> Обход дерева с новыми операциями без раздувания узлов — мостик к behavioral-уроку.</p>
<hr />

<h3>3.11. Основные термины этой темы</h3>
<table>
<thead>
<tr><th>Термин</th><th>Значение</th></tr>
</thead>
<tbody>
<tr><td>Structural pattern</td><td>Паттерн композиции структур классов/объектов</td></tr>
<tr><td>Adapter</td><td>Преобразование чужого интерфейса к нужному</td></tr>
<tr><td>Decorator</td><td>Динамическое добавление обязанностей обёрткой</td></tr>
<tr><td>Facade</td><td>Упрощённый интерфейс подсистемы</td></tr>
<tr><td>Proxy</td><td>Заместитель, контролирующий доступ</td></tr>
<tr><td>Composite</td><td>Дерево с общим интерфейсом листа и узла</td></tr>
<tr><td>Bridge</td><td>Разделение абстракции и реализации</td></tr>
<tr><td>Flyweight</td><td>Разделение shared-состояния для экономии памяти</td></tr>
</tbody>
</table>
<hr />

<h3>3.12. Краткое резюме</h3>
<ul>
<li>Structural-паттерны собирают систему из частей: стыкуют, оборачивают, упрощают, строят деревья.</li>
<li>Adapter — несовместимые API; Decorator — доп. поведение; Proxy — контроль доступа; Facade — простой вход.</li>
<li>Composite — единообразная работа с деревом; Bridge и Flyweight — независимость иерархий и экономия памяти.</li>
<li>В Java многие идеи «вшиты» в I/O-обёртки, коллекции и Spring-прокси.</li>
<li>Выбирайте по вопросу, который решаете, а не по похожести UML.</li>
</ul>

      <div class="next-topic">
        <em>Следующая тема:</em> <strong>Behavioral Design Patterns</strong> — Strategy, Observer, Command, Template Method, State и другие паттерны взаимодействия объектов.
      </div>
"""

src = SRC.read_text(encoding="utf-8")
head = src[: src.index("<body>")]
head = head.replace(
    "Database Fundamentals — Lesson 1",
    "Structural Design Patterns — Lesson 3",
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
