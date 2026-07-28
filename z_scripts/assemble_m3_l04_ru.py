# -*- coding: utf-8 -*-
"""Assemble RU lesson M3 L04 Server-Side Components from L03 shell."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = (
    ROOT
    / "lessons"
    / "003 Client server architecture"
    / "RU"
    / "03_client_side_components.html"
)
OUT = (
    ROOT
    / "lessons"
    / "003 Client server architecture"
    / "RU"
    / "04_server_side_components.html"
)

BODY = r"""
      <h1>Модуль 3: Клиент-серверная архитектура</h1>
      <h2>Компоненты на стороне сервера<br><span style="font-size:20px; font-weight:400; color:var(--ink-soft);">Server-Side Components</span></h2>

<p>Клиент умеет просить. Протокол умеет доставлять. Остаётся главное для Java-разработчика: <strong>что происходит на сервере</strong>, когда прилетает запрос. Этот урок собирает серверную сторону «как в учебнике»: от простого слушателя порта до слоёв приложения, потоков, данных, деплоя и типичных ошибок мышления.</p>

<figure class="figure">
  <img src="images/m3_l04_server_stack.png" alt="Стек серверной стороны: proxy, приложение, база">
  <figcaption>Рис. 1. На практике «сервер» редко один ящик: снаружи прокси/балансировщик, внутри приложение, ниже — данные.</figcaption>
</figure>

<hr />

<h3>4.1. Что такое server-side</h3>
<p><strong>Server-side</strong> — всё, что выполняется на стороне, <em>принимающей</em> запросы: сетевой приём, разбор протокола, проверка прав, бизнес-правила, работа с БД, формирование ответа, логи, метрики.</p>
<p>Пользователь не запускает ваш Spring у себя на телефоне. Он запускает клиент; клиент стучится к машине (или кластеру), где крутится ваше приложение. Отсюда требования, которых нет у «программы для себя»:</p>
<ul>
<li>обслуживать <strong>многих</strong> одновременно;</li>
<li>быть доступным <strong>долго</strong> (недели/месяцы без «перезапустил IDE»);</li>
<li>хранить данные <strong>надёжно</strong>;</li>
<li>не доверять входу (всё с сети — потенциально враждебно);</li>
<li>позволять обновляться без потери всех пользователей.</li>
</ul>
<hr />

<h3>4.2. Путь запроса: от сети до ответа</h3>
<figure class="figure">
  <img src="images/l04_01_request_path.svg" alt="Клиент → proxy → app server → БД">
  <figcaption>Рис. 2. Типичный путь: клиент → reverse proxy / load balancer → приложение → база (и обратно).</figcaption>
</figure>

<ol>
<li><strong>Accept</strong> — ОС/сервер принимает TCP-соединение на порту (например 8080 или 443 на proxy).</li>
<li><strong>Parse</strong> — разбор HTTP: метод, путь, заголовки, тело.</li>
<li><strong>Route</strong> — какой обработчик отвечает за <code>/api/orders</code>.</li>
<li><strong>AuthZ/AuthN</strong> — кто вы и можно ли вам это действие.</li>
<li><strong>Business logic</strong> — правила предметной области.</li>
<li><strong>Persistence</strong> — чтение/запись данных.</li>
<li><strong>Respond</strong> — статус, заголовки, тело (HTML/JSON/файл).</li>
</ol>

<figure class="figure">
  <img src="images/l04_05_lifecycle.svg" alt="Accept Parse Auth Logic Respond">
  <figcaption>Рис. 3. Жизненный цикл одного запроса внутри приложения.</figcaption>
</figure>
<hr />

<h3>4.3. Веб-сервер и сервер приложений</h3>
<p>Термины часто путают. Упрощённо:</p>
<ul>
<li><strong>Веб-сервер</strong> (nginx, Apache httpd, Caddy) — отлично раздаёт статику, терминирует TLS, проксирует на приложение, балансирует.</li>
<li><strong>Сервер приложений / контейнер сервлетов</strong> (Tomcat, Jetty, Undertow; «встроенный» в Spring Boot) — выполняет вашу Java-логику: сервлеты, фильтры, контроллеры.</li>
</ul>
<p>В современных Spring Boot-проектах Tomcat/Jetty часто <strong>встроен</strong> в jar: вы запускаете <code>java -jar app.jar</code> — и уже слушаете HTTP. Снаружи всё равно часто ставят nginx.</p>
<p><strong>Reverse proxy</strong> стоит «лицом» к интернету: клиент думает, что говорит с одним хостом, а внутри proxy решает, на какой инстанс приложения отправить запрос.</p>
<hr />

<h3>4.4. Слои серверного приложения</h3>
<figure class="figure">
  <img src="images/l04_02_app_layers.svg" alt="API, бизнес-логика, persistence, инфраструктура">
  <figcaption>Рис. 4. Слои помогают не смешать HTTP, правила домена и SQL в одном классе на 2000 строк.</figcaption>
</figure>

<table>
<thead>
<tr><th>Слой</th><th>Ответственность</th><th>Примеры в Java</th></tr>
</thead>
<tbody>
<tr><td>API / Controllers</td><td>HTTP ↔ объекты, валидация входа, коды ответа</td><td>Servlet, <code>@RestController</code></td></tr>
<tr><td>Services</td><td>Бизнес-правила, оркестрация, транзакции</td><td>классы <code>*Service</code></td></tr>
<tr><td>Repositories</td><td>доступ к данным</td><td>JDBC, JPA, MyBatis</td></tr>
<tr><td>Infrastructure</td><td>БД, кэш, очередь, почта, файлы</td><td>PostgreSQL, Redis, Kafka</td></tr>
</tbody>
</table>
<p>Это прямое продолжение 3-tier из урока 1, только «внутри» application-уровня.</p>
<hr />

<h3>4.5. Минимальный сервер на чистой Java</h3>
<p>Чтобы снять магию фреймворков, вот крошечный HTTP-сервер на JDK (<code>com.sun.net.httpserver</code> — учебный пример, не «архитектура продакшена»):</p>
<pre><code class="language-java">import com.sun.net.httpserver.HttpServer;
import java.io.IOException;
import java.io.OutputStream;
import java.net.InetSocketAddress;
import java.nio.charset.StandardCharsets;

public class TinyServer {
    public static void main(String[] args) throws IOException {
        HttpServer server = HttpServer.create(new InetSocketAddress(8080), 0);
        server.createContext("/hello", exchange -&gt; {
            byte[] body = "Hello from server".getBytes(StandardCharsets.UTF_8);
            exchange.getResponseHeaders().add("Content-Type", "text/plain; charset=UTF-8");
            exchange.sendResponseHeaders(200, body.length);
            try (OutputStream os = exchange.getResponseBody()) {
                os.write(body);
            }
        });
        server.start();
        System.out.println("Listening on http://localhost:8080/hello");
    }
}
</code></pre>
<p>Откройте в браузере <code>http://localhost:8080/hello</code> — вы увидите ответ. Здесь явно: <strong>порт</strong>, <strong>путь</strong>, <strong>код 200</strong>, <strong>тело</strong>. Spring делает то же qualitatively, но с маршрутизацией, JSON, DI, безопасностью и т.д.</p>
<hr />

<h3>4.6. Сервлеты и фильтры (идея платформы Java EE / Jakarta)</h3>
<p>Классическая модель Java для веба:</p>
<ul>
<li><strong>Servlet</strong> — компонент, который обрабатывает request/response;</li>
<li><strong>Filter</strong> — цепочка «до/после» (логирование, аутентификация, CORS);</li>
<li><strong>Listener</strong> — реакция на события жизненного цикла.</li>
</ul>
<p>Контейнер (Tomcat) создаёт потоки, парсит HTTP и вызывает ваш код. Spring MVC стоит <em>поверх</em> этой модели (DispatcherServlet). Понимание сервлетов помогает читать документацию и стектрейсы.</p>
<hr />

<h3>4.7. Многопоточность на сервере</h3>
<figure class="figure">
  <img src="images/l04_03_thread_pool.svg" alt="Пул потоков обрабатывает параллельные запросы">
  <figcaption>Рис. 5. Сервер не обрабатывает всех строго по одному: пул потоков берёт запросы параллельно.</figcaption>
</figure>

<p>Пока один запрос ждёт БД, другой может считаться на другом потоке. Отсюда:</p>
<ul>
<li>контроллеры/сервисы должны быть <strong>потокобезопасны</strong> относительно разделяемого состояния;</li>
<li>не храните «текущего пользователя» в обычном поле синглтона без <code>ThreadLocal</code>/контекста запроса;</li>
<li>долгие операции лучше не держать в потоке запроса вечно — очереди, async, отдельные воркеры;</li>
<li>размер пула и пула соединений к БД — реальные рычаги производительности (подробнее — в модуле про multithreading / ОС).</li>
</ul>
<hr />

<h3>4.8. Данные, транзакции, кэш</h3>
<p>Сервер почти всегда опирается на <strong>持久нилище</strong> (модуль Database раскроет глубже). Здесь достаточно каркаса:</p>
<ul>
<li><strong>БД</strong> — источник истины для бизнес-данных;</li>
<li><strong>транзакция</strong> — «всё или ничего» для связанных изменений;</li>
<li><strong>кэш</strong> (память / Redis) — ускорение чтений, но появляется проблема устаревания;</li>
<li><strong>файлы / объектное хранилище</strong> — картинки, документы;</li>
<li><strong>очередь сообщений</strong> — отложенная и асинхронная работа (письма, отчёты).</li>
</ul>
<p>Слой repository прячет SQL/ORM от контроллера: API не должен «знать» таблицы.</p>
<hr />

<h3>4.9. Аутентификация и авторизация на сервере</h3>
<ul>
<li><strong>Authentication</strong> — кто вы (логин/пароль, токен, сертификат);</li>
<li><strong>Authorization</strong> — что вам можно (роли, права на ресурс).</li>
</ul>
<p>Сервер <strong>обязан</strong> проверять это сам. Клиентские кнопки «Скрыть админку» — не защита. Типичные механизмы: session cookie, JWT access token, OAuth2/OIDC для делегированного входа.</p>
<hr />

<h3>4.10. Конфигурация, секреты, окружения</h3>
<p>Один и тот же jar запускают в <code>dev</code> / <code>test</code> / <code>prod</code> с разными:</p>
<ul>
<li>URL базы;</li>
<li>ключами API;</li>
<li>уровнем логов;</li>
<li>лимитами пулов.</li>
</ul>
<p>Секреты не коммитят в git. Используют переменные окружения, vault, секреты оркестратора. Путаница «у меня на ноутбуке работает» часто = другая конфигурация, а не другая магия Java.</p>
<hr />

<h3>4.11. Деплой: как сервер «выходит в люди»</h3>
<ol>
<li>Собрали артефакт (jar/war/image).</li>
<li>Запустили на машине/в контейнере.</li>
<li>Открыли порт через firewall / ingress.</li>
<li>Повесили домен и TLS (часто на proxy).</li>
<li>Настроили health-check (<code>/health</code>) для балансировщика.</li>
<li>Смотрим логи и метрики.</li>
</ol>
<p><strong>Горизонтальное масштабирование</strong> (урок 1): несколько копий приложения за LB. Тогда локальная память процесса не подходит для сессий «на всех» — нужна общая сессия/JWT/sticky sessions (осознанно).</p>
<hr />

<h3>4.12. Монолит и разбиение на сервисы</h3>
<figure class="figure">
  <img src="images/l04_04_mono_vs_services.svg" alt="Один монолит против нескольких сервисов">
  <figcaption>Рис. 6. Монолит проще начать; несколько сервисов дают независимость ценой сетевой сложности.</figcaption>
</figure>

<p>Для обучения и большинства продуктов старт с <strong>модульного монолита</strong> рационален. Микросервисы имеют смысл при реальной нужде независимых команд/релизных циклов и готовой платформе (наблюдаемость, деплой, контракты). Сеть между сервисами — это уже client–server <em>внутри</em> бэкенда (урок 3: Java как клиент).</p>
<hr />

<h3>4.13. Наблюдаемость и устойчивость</h3>
<ul>
<li><strong>Логи</strong> — что случилось (с correlation id);</li>
<li><strong>метрики</strong> — RPS, latency, ошибки, размер пулов;</li>
<li><strong>трассировка</strong> — путь запроса по сервисам;</li>
<li><strong>таймауты и circuit breaker</strong> — не висеть вечно на упавшем зависимом API;</li>
<li><strong>идемпотентность</strong> — безопасные повторы оплаты/создания заказа.</li>
</ul>
<p>«Сервер упал» без метрик — гадание. С метриками — инженерия.</p>
<hr />

<h3>4.14. Углублённый уровень: для Middle/Senior разработчиков</h3>
<p><strong>1. Blocking vs non-blocking I/O.</strong> Классический Tomcat thread-per-request прост. Reactive (WebFlux, Netty) лучше на огромном числе ожидающих I/O соединений, но сложнее в коде и отладке. Не берите reactive «для моды».</p>
<p><strong>2. Backpressure и перегрузка.</strong> Если входящий поток выше возможности БД, нужны лимиты, очереди, 503, rate limiting на edge — иначе каскадный отказ.</p>
<p><strong>3. Twelve-Factor / cloud-native.</strong> Конфиг из окружения, диск эфемерен, процессы disposable, логи в stdout — сервер как скот, не как питомец.</p>
<p><strong>4. Graceful shutdown.</strong> При деплое: перестать принимать новые запросы, дождаться текущих, закрыть пулы — иначе 502 у клиентов на релизе.</p>
<p><strong>5. Multi-tenant и изоляция данных.</strong> Один сервер — много клиентов продукта; ошибка в WHERE = утечка данных между тенантами.</p>
<p><strong>6. Defense in depth.</strong> TLS на краю + auth в приложении + права в сервисе + row-level в БД. Один слой защиты недостаточен.</p>
<p><strong>7. Контракт API как продукт.</strong> OpenAPI/JSON Schema, версия, совместимость. Сервер без стабильного контракта ломает всех клиентов урока 3.</p>
<hr />

<h3>4.15. Основные термины этой темы</h3>
<table>
<thead>
<tr><th>Термин</th><th>Значение</th></tr>
</thead>
<tbody>
<tr><td>Server-side</td><td>Код и инфраструктура на принимающей стороне</td></tr>
<tr><td>Reverse proxy</td><td>Посредник «лицом» к клиентам перед приложением</td></tr>
<tr><td>App server / Servlet container</td><td>Среда выполнения веб-компонентов Java</td></tr>
<tr><td>Controller / Service / Repository</td><td>Типичные слои приложения</td></tr>
<tr><td>Thread pool</td><td>Набор рабочих потоков для запросов</td></tr>
<tr><td>AuthN / AuthZ</td><td>Кто вы / что можно</td></tr>
<tr><td>Deployment</td><td>Выкладка приложения в среду выполнения</td></tr>
<tr><td>Health check</td><td>Проверка «жив ли инстанс» для LB</td></tr>
<tr><td>Monolith / Microservices</td><td>Один деплой / много сетевых сервисов</td></tr>
<tr><td>Observability</td><td>Логи + метрики + трассировка</td></tr>
</tbody>
</table>
<hr />

<h3>4.16. Краткое резюме</h3>
<ul>
<li>Server-side принимает запросы, применяет правила, работает с данными и отвечает по протоколу.</li>
<li>Путь запроса: сеть → proxy → приложение → слои → БД → ответ.</li>
<li>Веб-сервер и сервер приложений решают разные задачи; в Boot контейнер часто встроен.</li>
<li>Слои API / business / persistence держат систему понятной.</li>
<li>Параллелизм через пул потоков требует аккуратного состояния.</li>
<li>Безопасность, конфиг, деплой и наблюдаемость — часть серверной работы, не «потом».</li>
<li>На продвинутом уровне: I/O модель, перегрузка, cloud-native, graceful shutdown, multi-tenant, defense in depth.</li>
</ul>
<hr />

<h2>Итоги модуля 3: Client server architecture</h2>
<p>Вы прошли путь от нуля до цельной картины:</p>
<ol>
<li><strong>Модель</strong> — роли клиента и сервера, запрос–ответ, тиры, масштабирование.</li>
<li><strong>Протоколы</strong> — TCP/IP, DNS, порты, HTTP/HTTPS, коды и заголовки.</li>
<li><strong>Клиент</strong> — браузер и другие клиенты, storage, Java как HTTP-клиент.</li>
<li><strong>Сервер</strong> — приём запросов, слои, потоки, данные, деплой и устойчивость.</li>
</ol>
<p><em>Следующий модуль курса:</em> <strong>Database</strong> — как сервер хранит и достаёт данные осознанно: модель, SQL, транзакции, индексы.</p>
"""

src = SRC.read_text(encoding="utf-8")
head = src[: src.index("<body>")]
head = head.replace(
    "Client-Side Components — Lesson 3",
    "Server-Side Components — Lesson 4",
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
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(html, encoding="utf-8")
print("OK", OUT.name, "bytes=", OUT.stat().st_size, "figures=", html.count('class="figure"'))
