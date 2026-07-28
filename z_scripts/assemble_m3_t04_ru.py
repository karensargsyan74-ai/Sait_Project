# -*- coding: utf-8 -*-
"""Assemble RU tasks for M3 L04 Server-Side Components from M3 T03 shell."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = (
    ROOT
    / "Tasks"
    / "003 Client server architecture"
    / "RU"
    / "03_client_side_components_tasks.html"
)
OUT = (
    ROOT
    / "Tasks"
    / "003 Client server architecture"
    / "RU"
    / "04_server_side_components_tasks.html"
)

BODY = r"""
      <h1>Модуль 3: Клиент-серверная архитектура (задания)</h1>
      <h2>Компоненты на стороне сервера<br><span style="font-size:20px;font-weight:400;color:var(--ink-soft);">Server-Side Components</span></h2>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 1</div>
            <p class="task-text">Что такое server-side? Какие требования к серверному приложению появляются по сравнению с «программой только для себя на ноутбуке»?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans1">Показать ответ</button>
        <div id="ans1" class="answer" role="region" aria-label="Ответ на вопрос 1">
          <strong>Ответ:</strong> Server-side — код и инфраструктура на стороне, <em>принимающей</em> запросы (разбор протокола, права, бизнес-логика, данные, ответ, логи). Нужно обслуживать многих, работать долго, надёжно хранить данные, не доверять входу из сети, уметь обновляться без «убить всех пользователей».
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 2</div>
            <p class="task-text">Опишите путь типичного HTTP-запроса: клиент → … → ответ. Чем веб-сервер (nginx и т.п.) отличается от сервера приложений / servlet container?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans2">Показать ответ</button>
        <div id="ans2" class="answer" role="region" aria-label="Ответ на вопрос 2">
          <strong>Ответ:</strong> Клиент → (часто reverse proxy / LB) → app server → слои приложения → БД → ответ обратно. Веб-сервер силён в статике, TLS, прокси, балансировке. Servlet container / app server выполняет Java-логику (сервлеты, Spring). В Boot контейнер часто встроен в jar.
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 3</div>
            <p class="task-text">Назовите слои Controller / Service / Repository и задачу каждого. Почему SQL не стоит писать прямо в контроллере «навсегда»?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans3">Показать ответ</button>
        <div id="ans3" class="answer" role="region" aria-label="Ответ на вопрос 3">
          <strong>Ответ:</strong> Controller — HTTP ↔ объекты, валидация входа, коды ответа. Service — бизнес-правила и транзакции. Repository — доступ к данным (JDBC/ORM). Иначе API, правила и схема БД слипаются: сложно тестировать, менять UI/API и хранение независимо.
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 4</div>
            <p class="task-text">Как сервер обрабатывает много запросов сразу (thread pool)? Что значит AuthN и AuthZ? Почему «скрыть кнопку Админ» в клиенте — не защита?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans4">Показать ответ</button>
        <div id="ans4" class="answer" role="region" aria-label="Ответ на вопрос 4">
          <strong>Ответ:</strong> Пул потоков берёт запросы параллельно; общий state должен быть потокобезопасным. AuthN — кто вы; AuthZ — что можно. Клиент под контролем пользователя — кнопку можно вернуть; проверка прав обязана быть на сервере.
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 5</div>
            <p class="task-text">Что такое health check и зачем он балансировщику? Чем монолит отличается от нескольких сервисов? Что входит в наблюдаемость?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans5">Показать ответ</button>
        <div id="ans5" class="answer" role="region" aria-label="Ответ на вопрос 5">
          <strong>Ответ:</strong> Health check — проверка «инстанс жив», LB не шлёт трафик на мёртвый. Монолит — один деплой со многими модулями; несколько сервисов — отдельные приложения по сети (сложнее ops). Наблюдаемость: логи + метрики + трассировка (часто с correlation id).
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 1</div>
            <p class="task-text">Разложите компоненты по ролям (reverse proxy / app / БД / кэш) для схемы: пользователь → Cloudflare/nginx → Spring Boot → PostgreSQL, а каталог товаров дополнительно читается из Redis.</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans6">Показать ответ</button>
        <div id="ans6" class="answer" role="region" aria-label="Ответ на задание 1">
          <strong>Ответ:</strong>
          <ul>
            <li>reverse proxy / edge: Cloudflare/nginx</li>
            <li>приложение: Spring Boot</li>
            <li>БД (источник истины): PostgreSQL</li>
            <li>кэш: Redis (ускорение чтения каталога)</li>
          </ul>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 2</div>
            <p class="task-text">Для операции <code>POST /orders</code> распишите шаги внутри сервера: Accept → … → Respond (6–8 пунктов). Где проверка «пользователь залогинен», где запись в БД?</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans7">Показать ответ</button>
        <div id="ans7" class="answer" role="region" aria-label="Ответ на задание 2">
          <strong>Пример решения:</strong>
          <ol>
            <li>Accept соединения / HTTP-запроса</li>
            <li>Parse метода, пути, заголовков, тела</li>
            <li>Route на обработчик <code>/orders</code></li>
            <li><strong>AuthN/AuthZ</strong> — залогинен ли пользователь, можно ли создавать заказ</li>
            <li>Валидация DTO / бизнес-правила в service</li>
            <li><strong>Persist</strong> — запись заказа в БД (транзакция)</li>
            <li>Respond — 201 + JSON заказа (или 4xx/5xx)</li>
            <li>(опционально) лог/метрика по correlation id</li>
          </ol>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 3</div>
            <p class="task-text">Разнесите по слоям (controller / service / repository) ответственности:</p>
            <ol>
              <li>Вернуть HTTP 400, если JSON невалиден</li>
              <li>Проверить, что сумма заказа ≥ минимума доставки</li>
              <li>Выполнить <code>INSERT INTO orders …</code></li>
              <li>Выбрать HTTP 201 и тело ответа</li>
            </ol>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans8">Показать ответ</button>
        <div id="ans8" class="answer" role="region" aria-label="Ответ на задание 3">
          <strong>Ответ:</strong>
          <ol>
            <li>Controller (вход/валидация протокола)</li>
            <li>Service (бизнес-правило)</li>
            <li>Repository</li>
            <li>Controller (формирование HTTP-ответа; данные готовит service)</li>
          </ol>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 4</div>
            <p class="task-text">Напишите минимальный Java-сервер на <code>HttpServer</code>: порт <code>8080</code>, путь <code>/ping</code>, ответ <code>pong</code> с кодом 200 и <code>Content-Type: text/plain; charset=UTF-8</code>.</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans9">Показать ответ</button>
        <div id="ans9" class="answer" role="region" aria-label="Ответ на задание 4">
          <strong>Пример решения:</strong>
<pre><code class="language-java">import com.sun.net.httpserver.HttpServer;
import java.io.IOException;
import java.io.OutputStream;
import java.net.InetSocketAddress;
import java.nio.charset.StandardCharsets;

public class PingServer {
    public static void main(String[] args) throws IOException {
        HttpServer server = HttpServer.create(new InetSocketAddress(8080), 0);
        server.createContext("/ping", exchange -&gt; {
            byte[] body = "pong".getBytes(StandardCharsets.UTF_8);
            exchange.getResponseHeaders().add("Content-Type", "text/plain; charset=UTF-8");
            exchange.sendResponseHeaders(200, body.length);
            try (OutputStream os = exchange.getResponseBody()) {
                os.write(body);
            }
        });
        server.start();
        System.out.println("http://localhost:8080/ping");
    }
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 5</div>
            <p class="task-text">Два инстанса приложения за load balancer. Сессии лежат только в памяти JVM процесса A. Что случится, если следующий запрос пользователя попадёт на процесс B? Предложите 2 исправления.</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans10">Показать ответ</button>
        <div id="ans10" class="answer" role="region" aria-label="Ответ на задание 5">
          <strong>Ответ:</strong> B не знает сессию → пользователь «разлогинен», пустая корзина и т.п. Исправления: (1) общее хранилище сессий (Redis и т.п.) / JWT без серверной session-памяти; (2) sticky sessions на LB (хуже для отказоустойчивости, но быстро как костыль). Лучше проектировать ближе к stateless.
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 6</div>
            <p class="task-text">Составьте короткий чеклист запуска сервиса в prod (5–7 пунктов): артефакт, порт/TLS, секреты, health, логи/метрики, graceful shutdown или идемпотентность — на ваш выбор, но осмысленно.</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans11">Показать ответ</button>
        <div id="ans11" class="answer" role="region" aria-label="Ответ на задание 6">
          <strong>Пример решения:</strong>
          <ol>
            <li>Собрать jar/image одной версии</li>
            <li>Конфиг и секреты из окружения/vault (не из git)</li>
            <li>TLS на proxy, приложение за ним</li>
            <li>Health-check для LB</li>
            <li>Логи + метрики + correlation id</li>
            <li>Пулы потоков/БД подобраны под нагрузку</li>
            <li>Graceful shutdown при деплое; критичные POST — идемпотентны</li>
          </ol>
        </div>
      </div>
"""

src = SRC.read_text(encoding="utf-8")
head = src[: src.index("<body>")]
top_and_open = src[
    src.index("<body>") : src.index('<div class="lesson-card">')
    + len('<div class="lesson-card">')
]
script = src[src.index("  <script>") :]

html = (
    head.replace(
        "Задания — Client-Side Components",
        "Задания — Server-Side Components",
    )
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
print("OK", OUT.name, "tasks=", html.count('class="task '))
