# -*- coding: utf-8 -*-
"""Assemble RU tasks for M3 L03 Client-Side Components from M3 T02 shell."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = (
    ROOT
    / "Tasks"
    / "003 Client server architecture"
    / "RU"
    / "02_communication_protocols_tasks.html"
)
OUT = (
    ROOT
    / "Tasks"
    / "003 Client server architecture"
    / "RU"
    / "03_client_side_components_tasks.html"
)

BODY = r"""
      <h1>Модуль 3: Клиент-серверная архитектура (задания)</h1>
      <h2>Компоненты на стороне клиента<br><span style="font-size:20px;font-weight:400;color:var(--ink-soft);">Client-Side Components</span></h2>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 1</div>
            <p class="task-text">Что обычно входит в «клиентскую сторону» (перечислите слои)? Почему проверку «можно ли списать деньги» нельзя оставлять только в UI?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans1">Показать ответ</button>
        <div id="ans1" class="answer" role="region" aria-label="Ответ на вопрос 1">
          <strong>Ответ:</strong> UI, клиентская логика, сетевой слой, локальное состояние (cookies/storage…), аспекты безопасности на клиенте. UI под контролем пользователя — его можно обойти или подделать; критичные правила должны проверяться на сервере.
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 2</div>
            <p class="task-text">Какие бывают типы клиентов? Почему один бэкенд часто обслуживает сразу веб, mobile и другой сервис?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans2">Показать ответ</button>
        <div id="ans2" class="answer" role="region" aria-label="Ответ на вопрос 2">
          <strong>Ответ:</strong> Браузер, мобильное приложение, desktop, сервис-как-клиент (машина к API), CLI/скрипты. Общий API позволяет не дублировать бизнес-правила для каждого UI: разные клиенты — один контракт на сервере.
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 3</div>
            <p class="task-text">Чем MPA отличается от SPA? Как это обычно влияет на то, что отдаёт сервер (HTML vs JSON)?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans3">Показать ответ</button>
        <div id="ans3" class="answer" role="region" aria-label="Ответ на вопрос 3">
          <strong>Ответ:</strong> MPA — переходы часто дают новую HTML-страницу с сервера. SPA — одна оболочка + JS, навигация без полной перезагрузки, данные подгружаются через API. Сервер для MPA чаще отдаёт HTML; для SPA-бэкенда — чаще JSON API.
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 4</div>
            <p class="task-text">Сравните cookie, localStorage и sessionStorage: кто читает данные и типичное применение. Почему access-токен в localStorage считают рискованным при XSS?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans4">Показать ответ</button>
        <div id="ans4" class="answer" role="region" aria-label="Ответ на вопрос 4">
          <strong>Ответ:</strong> Cookie — браузер часто сам отправляет на сервер (сессия). localStorage — только JS, долгоживущие данные UI/кэш. sessionStorage — только JS до закрытия вкладки. При XSS вредоносный скрипт читает localStorage и крадёт токен; httpOnly-cookie JS прочитать не может.
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 5</div>
            <p class="task-text">Как Java-приложение становится HTTP-клиентом? Какие классы JDK для этого используют с Java 11? Что обязательно учесть кроме «happy path» (таймауты, ошибки)?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans5">Показать ответ</button>
        <div id="ans5" class="answer" role="region" aria-label="Ответ на вопрос 5">
          <strong>Ответ:</strong> Любой код, который инициирует HTTP-запрос к API, играет роль клиента (платёжка, другой микросервис). В JDK: <code>java.net.http.HttpClient</code>, <code>HttpRequest</code>, <code>HttpResponse</code>. Нужны таймауты, обработка 4xx/5xx, осторожные retry только для идемпотентных операций, отмена, понятные ошибки пользователю/логам.
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 1</div>
            <p class="task-text">Для каждого примера назовите тип клиента (браузер / mobile / desktop / сервис-клиент / CLI):</p>
            <ol>
              <li>Пользователь открывает ваш сайт в Chrome.</li>
              <li>Приложение банка в App Store ходит в <code>/api/balance</code>.</li>
              <li>JavaFX-касса в магазине синхронизирует продажи.</li>
              <li>Ваш бэкенд вызывает API SMS-шлюза.</li>
              <li>Вы отлаживаете API через <code>curl</code>.</li>
            </ol>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans6">Показать ответ</button>
        <div id="ans6" class="answer" role="region" aria-label="Ответ на задание 1">
          <strong>Ответ:</strong>
          <ol>
            <li>Браузер</li>
            <li>Mobile</li>
            <li>Desktop</li>
            <li>Сервис-клиент</li>
            <li>CLI</li>
          </ol>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 2</div>
            <p class="task-text">Опишите путь в браузере от ввода URL до отрисовки страницы (5–7 шагов). Где здесь HTTP, где DOM?</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans7">Показать ответ</button>
        <div id="ans7" class="answer" role="region" aria-label="Ответ на задание 2">
          <strong>Пример решения:</strong>
          <ol>
            <li>Ввод URL</li>
            <li>DNS → IP</li>
            <li>TCP/TLS</li>
            <li><strong>HTTP(S)</strong>-запрос/ответ (HTML, CSS, JS…)</li>
            <li>Построение <strong>DOM</strong>, применение CSS</li>
            <li>Выполнение JS, возможные доп. fetch к API</li>
            <li>Отрисовка (render) на экране</li>
          </ol>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 3</div>
            <p class="task-text">Для продукта выберите скорее MPA или SPA и кратко обоснуйте:</p>
            <ol>
              <li>Новостной портал с тысячами статей и упором на SEO.</li>
              <li>Панель аналитики с частыми обновлениями графиков без перезагрузки.</li>
              <li>Корпоративная форма из 3 полей «оставить заявку».</li>
            </ol>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans8">Показать ответ</button>
        <div id="ans8" class="answer" role="region" aria-label="Ответ на задание 3">
          <strong>Пример решения:</strong>
          <ol>
            <li>MPA (или SSR) — проще SEO и контентные страницы.</li>
            <li>SPA — богатый интерактив без полной перезагрузки, данные через API.</li>
            <li>MPA/простая страница — SPA избыточен.</li>
          </ol>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 4</div>
            <p class="task-text">Куда положить данные на клиенте (cookie / localStorage / sessionStorage) и почему:</p>
            <ol>
              <li>Id сессии, который сервер должен видеть на каждом запросе.</li>
              <li>Выбранная тема оформления (светлая/тёмная).</li>
              <li>Черновик шага 2 из 5 в мастере, пока вкладка открыта.</li>
              <li>Пароль пользователя после логина.</li>
            </ol>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans9">Показать ответ</button>
        <div id="ans9" class="answer" role="region" aria-label="Ответ на задание 4">
          <strong>Ответ:</strong>
          <ol>
            <li>Cookie (лучше httpOnly + Secure + SameSite) — уходит на сервер автоматически.</li>
            <li>localStorage — только для UI, не секрет.</li>
            <li>sessionStorage — живёт до закрытия вкладки.</li>
            <li><strong>Никуда на клиенте не хранить</strong> пароль после логина; на сервере — хеш, в браузере — сессия/токен по безопасной схеме.</li>
          </ol>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 5</div>
            <p class="task-text">Допишите Java-фрагмент: GET на <code>https://httpbin.org/get</code> с заголовком <code>Accept: application/json</code>, выведите status code. Используйте <code>HttpClient</code>.</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans10">Показать ответ</button>
        <div id="ans10" class="answer" role="region" aria-label="Ответ на задание 5">
          <strong>Пример решения:</strong>
<pre><code class="language-java">import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;

public class Demo {
    public static void main(String[] args) throws Exception {
        HttpClient client = HttpClient.newHttpClient();
        HttpRequest request = HttpRequest.newBuilder()
                .uri(URI.create("https://httpbin.org/get"))
                .header("Accept", "application/json")
                .GET()
                .build();
        HttpResponse&lt;String&gt; response =
                client.send(request, HttpResponse.BodyHandlers.ofString());
        System.out.println(response.statusCode());
    }
}</code></pre>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 6</div>
            <p class="task-text">Клиент вызывает API создания платежа. Перечислите 4 меры «хорошего клиента»: таймаут, как реагировать на 401 vs 500, можно ли слепо retry, что с секретами API в мобильном приложении.</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans11">Показать ответ</button>
        <div id="ans11" class="answer" role="region" aria-label="Ответ на задание 6">
          <strong>Пример решения:</strong>
          <ol>
            <li>Задать connect/request timeout — не ждать вечно.</li>
            <li>401 — обновить логин/токен; 500 — показать «попробуйте позже», логировать, не вести себя как при неверном пароле.</li>
            <li>Слепой retry на POST платежа опасен (двойное списание) — только с идемпотентным ключом/безопасной семантикой.</li>
            <li>Private API keys не вшивать в mobile/web — только на сервере; клиент ходит в ваш бэкенд.</li>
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
        "Задания — Communication Protocols",
        "Задания — Client-Side Components",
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
