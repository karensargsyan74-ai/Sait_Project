# -*- coding: utf-8 -*-
"""Assemble RU lesson M3 L03 Client-Side Components from L02 shell."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = (
    ROOT
    / "lessons"
    / "003 Client server architecture"
    / "RU"
    / "02_communication_protocols.html"
)
OUT = (
    ROOT
    / "lessons"
    / "003 Client server architecture"
    / "RU"
    / "03_client_side_components.html"
)

BODY = r"""
      <h1>Модуль 3: Клиент-серверная архитектура</h1>
      <h2>Компоненты на стороне клиента<br><span style="font-size:20px; font-weight:400; color:var(--ink-soft);">Client-Side Components</span></h2>

<p>Урок 1 дал роли, урок 2 — язык общения (протоколы). Теперь смотрим на <strong>клиентскую сторону</strong>: кто именно «стучится» к серверу, из чего состоит типичный клиент, где хранятся данные у пользователя и как <strong>ваше Java-приложение само становится клиентом</strong> чужого API.</p>
<p>Важно: «клиент» — не только браузер. Любая программа, которая <em>инициирует</em> запрос, играет роль клиента.</p>

<figure class="figure">
  <img src="images/m3_l03_clients.png" alt="Разные устройства-клиенты обращаются к серверу">
  <figcaption>Рис. 1. Клиенты бывают разными: браузер, телефон, десктоп, другой сервис — у всех одна роль: инициировать запрос.</figcaption>
</figure>

<hr />

<h3>3.1. Что входит в «клиентскую сторону»</h3>
<p>На стороне клиента обычно есть несколько слоёв ответственности:</p>
<ul>
<li><strong>UI (интерфейс)</strong> — экраны, формы, кнопки, таблица результатов;</li>
<li><strong>клиентская логика</strong> — валидация полей, навигация, кэш, офлайн-сценарии;</li>
<li><strong>сетевой слой</strong> — HTTP/WebSocket-клиент, сериализация JSON, обработка ошибок сети;</li>
<li><strong>локальное состояние</strong> — cookies, storage, файлы, база на устройстве;</li>
<li><strong>безопасность на клиенте</strong> — хранение токенов, HTTPS, защита от XSS (в вебе).</li>
</ul>
<p>Сервер по-прежнему решает «можно ли списать деньги». Клиент решает «как удобно показать пользователю» и «как корректно вызвать API». Путать эти роли опасно: всё критичное, что проверили только в UI, злоумышленник обойдёт.</p>
<hr />

<h3>3.2. Типы клиентов</h3>
<figure class="figure">
  <img src="images/l03_01_client_types.svg" alt="Браузер, мобильный, desktop и сервис как клиент">
  <figcaption>Рис. 2. Четыре распространённых облика клиента в современных системах.</figcaption>
</figure>

<table>
<thead>
<tr><th>Тип</th><th>Примеры</th><th>Особенности</th></tr>
</thead>
<tbody>
<tr><td>Веб (браузер)</td><td>Chrome, Firefox</td><td>Не нужно ставить приложение; ограничения песочницы и CORS</td></tr>
<tr><td>Мобильный</td><td>Android / iOS</td><td>Свой UI-стек, push, офлайн; ходит в API по HTTPS</td></tr>
<tr><td>Desktop</td><td>JavaFX, Electron</td><td>Часто «толще»; может работать с локальными файлами</td></tr>
<tr><td>Сервис как клиент</td><td>Java-бэкенд → платёжный API</td><td>Нет UI; машинный HTTP-клиент, ключи, retry</td></tr>
<tr><td>CLI / скрипты</td><td><code>curl</code>, утилиты</td><td>Для отладки и автоматизации</td></tr>
</tbody>
</table>
<p>Один бэкенд часто обслуживает <strong>несколько</strong> клиентов сразу: сайт, мобильное приложение и внутренний сервис. Отсюда идея общего API (урок 4 разовьёт серверную сторону).</p>
<hr />

<h3>3.3. Браузер как главный веб-клиент</h3>
<p>Браузер — это готовый сложный клиент:</p>
<ol>
<li>пользователь вводит URL;</li>
<li>DNS + TCP/TLS (урок 2);</li>
<li>HTTP-запрос;</li>
<li>получение HTML/CSS/JS/картинок;</li>
<li>построение <strong>DOM</strong> и отрисовка;</li>
<li>выполнение JavaScript (события, fetch к API).</li>
</ol>

<figure class="figure">
  <img src="images/l03_02_browser_flow.svg" alt="От URL до отрисовки страницы">
  <figcaption>Рис. 3. Упрощённый путь: адрес → сеть → ресурсы → render.</figcaption>
</figure>

<p><strong>Компоненты внутри браузера, о которых стоит знать разработчику:</strong></p>
<ul>
<li><strong>Движок рендеринга</strong> — превращает HTML/CSS в картинку на экране;</li>
<li><strong>JS-движок</strong> — логика страницы;</li>
<li><strong>сетевой стек</strong> — HTTP/2, кэш, cookies;</li>
<li><strong>хранилище</strong> — cookies, localStorage, IndexedDB;</li>
<li><strong>DevTools</strong> — вкладка Network: лучший учебный стенд по протоколам.</li>
</ul>
<p>Для Java-бэкенд разработчика браузер — и пользователь вашего API, и инструмент отладки (<code>F12 → Network</code>).</p>
<hr />

<h3>3.4. MPA и SPA</h3>
<figure class="figure">
  <img src="images/l03_03_mpa_spa.svg" alt="Сравнение многостраничного и одностраничного приложения">
  <figcaption>Рис. 4. MPA: сервер отдаёт новые HTML-страницы. SPA: оболочка одна, данные подгружаются через API.</figcaption>
</figure>

<p><strong>MPA (Multi-Page Application)</strong> — классика: каждый переход часто означает новый HTML с сервера. Проще понять, хорошо для контентных сайтов, SEO «из коробки» проще.</p>
<p><strong>SPA (Single-Page Application)</strong> — React/Vue/Angular и аналоги: браузер один раз загружает приложение, дальше меняет экран сам и ходит за JSON на API. UI отзывчивее, но нужно отдельно думать про SEO, маршрутизацию, безопасность токенов.</p>
<p>С точки зрения сервера разница огромна: MPA часто отдаёт HTML; SPA-бэкенд чаще отдаёт <strong>JSON API</strong>. Java на сервере отлично подходит под оба варианта.</p>
<hr />

<h3>3.5. Формы, запросы из браузера, JSON</h3>
<p>Пользователь заполняет форму — клиент собирает данные и отправляет:</p>
<ul>
<li>классика: <code>POST application/x-www-form-urlencoded</code> или <code>multipart/form-data</code> (файлы);</li>
<li>современные SPA: <code>fetch</code> / <code>axios</code> с телом <code>application/json</code>.</li>
</ul>
<p>Пример JSON, который клиент может отправить:</p>
<pre><code>{
  "email": "user@example.com",
  "password": "secret"
}
</code></pre>
<p>Сервер отвечает JSON или HTML. Клиент обязан обработать не только <code>200</code>, но и <code>400/401/500</code> — показать понятную ошибку, не «молча сломаться».</p>
<hr />

<h3>3.6. Состояние на клиенте: cookies и storage</h3>
<figure class="figure">
  <img src="images/l03_04_storage.svg" alt="Cookies, localStorage, sessionStorage">
  <figcaption>Рис. 5. Разные «ящики» памяти в браузере ведут себя по-разному относительно сервера.</figcaption>
</figure>

<table>
<thead>
<tr><th>Механизм</th><th>Кто читает</th><th>Типичное применение</th></tr>
</thead>
<tbody>
<tr><td><strong>Cookie</strong></td><td>Браузер <em>автоматически</em> шлёт на сервер (по правилам)</td><td>Сессия, предпочтения, трекинг (осторожно с GDPR)</td></tr>
<tr><td><strong>localStorage</strong></td><td>Только JS в браузере</td><td>Тема UI, черновики, кэш (не секреты!)</td></tr>
<tr><td><strong>sessionStorage</strong></td><td>Только JS, до закрытия вкладки</td><td>Временный wizard, черновик шага</td></tr>
<tr><td><strong>IndexedDB</strong></td><td>JS, большой объём</td><td>Офлайн-приложения, сложный кэш</td></tr>
</tbody>
</table>
<p><strong>Важные флаги cookie:</strong> <code>HttpOnly</code> (JS не читает — защита от XSS-кражи сессии), <code>Secure</code> (только HTTPS), <code>SameSite</code> (ограничение cross-site отправки — связано с CSRF).</p>
<p>Правило: <strong>пароли и access-токены в localStorage — плохая привычка</strong> при XSS. Для веба часто предпочтительнее httpOnly-cookie или аккуратная схема с short-lived access token.</p>
<hr />

<h3>3.7. Мобильные и desktop-клиенты (обзор)</h3>
<p><strong>Мобильные приложения</strong> рисуют UI нативно или через кроссплатформу, а с сервером говорят почти всегда по HTTPS + JSON (иногда gRPC). Добавляются: push-уведомления, биометрия, офлайн-очередь запросов, обновление через магазины приложений.</p>
<p><strong>Desktop на Java</strong> (Swing/JavaFX) — классический толстый клиент: может держать сложную логику локально и периодически синхронизироваться с сервером. Тот же <code>HttpClient</code> работает и здесь.</p>
<p>Общий знаменатель: UI-стек разный, <strong>сетевой контракт с сервером</strong> желательно один.</p>
<hr />

<h3>3.8. Java-приложение как HTTP-клиент</h3>
<p>В модуле 1–2 вы писали логику «внутри одной JVM». В распределённых системах ваш сервис часто сам является клиентом: платёжка, карта, почтовый шлюз, другой микросервис.</p>

<figure class="figure">
  <img src="images/l03_05_java_http_client.svg" alt="Java-код отправляет HTTP-запрос к API">
  <figcaption>Рис. 6. С точки зрения API ваш бэкенд — такой же клиент, как браузер, только без кнопок.</figcaption>
</figure>

<p>С Java 11 стандарт — <code>java.net.http.HttpClient</code>:</p>
<pre><code class="language-java">import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;

public class ApiClientDemo {
    public static void main(String[] args) throws Exception {
        HttpClient client = HttpClient.newBuilder()
                .followRedirects(HttpClient.Redirect.NORMAL)
                .build();

        HttpRequest request = HttpRequest.newBuilder()
                .uri(URI.create("https://httpbin.org/get"))
                .header("Accept", "application/json")
                .GET()
                .build();

        HttpResponse&lt;String&gt; response =
                client.send(request, HttpResponse.BodyHandlers.ofString());

        System.out.println("status = " + response.statusCode());
        System.out.println(response.body());
    }
}
</code></pre>
<p>Асинхронный вариант — <code>sendAsync</code> + <code>CompletableFuture</code> (связка с тем, что вы знаете про исключения и потоки пригодится в модуле про multithreading).</p>
<p>В экосистеме Spring часто используют <code>RestClient</code> / <code>WebClient</code> — те же идеи HTTP, удобнее для JSON и DI. Смысл один: собрать request → отправить → разобрать response → обработать ошибки.</p>
<hr />

<h3>3.9. Обработка ошибок и таймаутов на клиенте</h3>
<p>Хороший клиент думает не только об «happy path»:</p>
<ul>
<li><strong>таймаут</strong> — сервер не отвечает вечно;</li>
<li><strong>повторы (retry)</strong> — только для безопасных/идемпотентных операций;</li>
<li><strong>коды 4xx/5xx</strong> — разные стратегии (не логиниться заново на каждый 500);</li>
<li><strong>офлайн</strong> — очередь действий или понятное сообщение пользователю;</li>
<li><strong>отмена</strong> — пользователь ушёл со страницы, запрос можно cancel.</li>
</ul>
<pre><code class="language-java">HttpClient client = HttpClient.newBuilder()
        .connectTimeout(java.time.Duration.ofSeconds(5))
        .build();

HttpRequest request = HttpRequest.newBuilder()
        .uri(URI.create("https://example.com/api/items"))
        .timeout(java.time.Duration.ofSeconds(10))
        .GET()
        .build();
</code></pre>
<hr />

<h3>3.10. Безопасность с точки зрения клиента</h3>
<ul>
<li>Всегда <strong>HTTPS</strong> для логинов и персональных данных.</li>
<li>Не доверяйте данным формы: сервер всё равно валидирует (клиентская проверка — для UX).</li>
<li>Остерегайтесь <strong>XSS</strong>: вредоносный JS на странице читает storage и действует от имени пользователя.</li>
<li>Помните про <strong>CSRF</strong> для cookie-сессий: сервер должен защищаться токенами/SameSite.</li>
<li>Секреты API (private keys) <strong>нельзя</strong> вшивать в мобильный/веб-клиент — только на сервере.</li>
</ul>
<hr />

<h3>3.11. Углублённый уровень: для Middle/Senior разработчиков</h3>
<p><strong>1. BFF (Backend for Frontend).</strong> Отдельный сервер «под мобильный клиент» агрегирует несколько внутренних API, чтобы телефон не делал 15 запросов и не знал внутреннюю топологию.</p>
<p><strong>2. Optimistic UI.</strong> Клиент сразу показывает результат, а сервер подтверждает позже; при ошибке — откат. Ускоряет UX, усложняет согласованность.</p>
<p><strong>3. Кэш и ETag / If-None-Match.</strong> Клиент и CDN могут не качать тело повторно (<code>304 Not Modified</code>) — меньше трафик и latency.</p>
<p><strong>4. Service Worker и PWA.</strong> Веб-клиент перехватывает сеть, кэширует shell, работает частично офлайн — уже не «просто HTML».</p>
<p><strong>5. mTLS и device attestation</strong> в мобильных/enterprise-клиентах: не только пользователь, но и устройство доказывает легитимность.</p>
<p><strong>6. Контракт-тесты клиента.</strong> Consumer-driven contracts (Pact и аналоги): клиент фиксирует ожидания API, сервер не ломает их незаметно.</p>
<p><strong>7. Observability с клиента.</strong> RUM-метрики, correlation id в заголовке запроса — чтобы связать жалобу пользователя с логом сервера.</p>
<hr />

<h3>3.12. Основные термины этой темы</h3>
<table>
<thead>
<tr><th>Термин</th><th>Значение</th></tr>
</thead>
<tbody>
<tr><td>Client-side</td><td>Всё, что выполняется у инициатора запроса (UI, логика, storage)</td></tr>
<tr><td>Browser</td><td>Готовый веб-клиент с DOM, JS и сетевым стеком</td></tr>
<tr><td>DOM</td><td>Дерево объектов страницы в памяти браузера</td></tr>
<tr><td>MPA / SPA</td><td>Многостраничное / одностраничное веб-приложение</td></tr>
<tr><td>Cookie</td><td>Данные, которые браузер хранит и часто шлёт на сервер</td></tr>
<tr><td>localStorage</td><td>Локальное ключ–значение без автоотправки на сервер</td></tr>
<tr><td>HttpClient</td><td>API Java для исходящих HTTP-запросов</td></tr>
<tr><td>CORS</td><td>Ограничения браузера на cross-origin запросы из JS</td></tr>
<tr><td>XSS / CSRF</td><td>Атаки через скрипт на странице / поддельный запрос от имени пользователя</td></tr>
<tr><td>BFF</td><td>Сервер-адаптер под конкретный тип клиента</td></tr>
</tbody>
</table>
<hr />

<h3>3.13. Краткое резюме</h3>
<ul>
<li>Клиентская сторона — UI + логика + сеть + локальное состояние; критичные правила всё равно на сервере.</li>
<li>Клиенты разные (браузер, mobile, desktop, другой сервис), API желательно общий.</li>
<li>Браузер = HTTP-клиент + render + JS; MPA и SPA по-разному нагружают сервер.</li>
<li>Cookies и storage решают разные задачи; секреты хранить нужно осторожно.</li>
<li>Java отлично работает как HTTP-клиент (<code>HttpClient</code>) к внешним и внутренним API.</li>
<li>Таймауты, ошибки, HTTPS и защита от XSS/CSRF — часть профессиональной клиентской работы.</li>
<li>На продвинутом уровне: BFF, optimistic UI, кэш/ETag, PWA, контракт-тесты, RUM.</li>
</ul>

      <div class="next-topic">
        <em>Следующая тема:</em> <strong>Server-Side Components</strong> — что живёт на сервере: веб-сервер, приложение, бизнес-логика, доступ к данным, потоки запросов и как Java принимает HTTP «с другой стороны».
      </div>
"""

src = SRC.read_text(encoding="utf-8")
head = src[: src.index("<body>")]
head = head.replace(
    "Communication Protocols — Lesson 2",
    "Client-Side Components — Lesson 3",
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
