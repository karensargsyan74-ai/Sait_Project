# -*- coding: utf-8 -*-
"""Assemble RU tasks for M3 L02 Communication Protocols from M3 T01 shell."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = (
    ROOT
    / "Tasks"
    / "003 Client server architecture"
    / "RU"
    / "01_client_server_model_basic_tasks.html"
)
OUT = (
    ROOT
    / "Tasks"
    / "003 Client server architecture"
    / "RU"
    / "02_communication_protocols_tasks.html"
)

BODY = r"""
      <h1>Модуль 3: Клиент-серверная архитектура (задания)</h1>
      <h2>Протоколы связи<br><span style="font-size:20px;font-weight:400;color:var(--ink-soft);">Communication Protocols</span></h2>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 1</div>
            <p class="task-text">Что такое протокол связи? Зачем нужны уровни стека TCP/IP? Назовите четыре уровня и по одному примеру протокола/технологии на каждом.</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans1">Показать ответ</button>
        <div id="ans1" class="answer" role="region" aria-label="Ответ на вопрос 1">
          <strong>Ответ:</strong> Протокол — набор правил обмена сообщениями (формат, кто начинает, ошибки, завершение). Уровни разделяют ответственность: приложение не собирает Ethernet-кадры вручную. <strong>Application</strong> (HTTP/DNS), <strong>Transport</strong> (TCP/UDP), <strong>Internet</strong> (IP), <strong>Link</strong> (Ethernet/Wi‑Fi).
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 2</div>
            <p class="task-text">Чем IP-адрес отличается от порта? Что такое «адрес сокета» в бытовом смысле? Зачем нужен DNS?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans2">Показать ответ</button>
        <div id="ans2" class="answer" role="region" aria-label="Ответ на вопрос 2">
          <strong>Ответ:</strong> IP указывает <em>какой узел</em> в сети; порт — <em>какая программа/служба</em> на этом узле (0–65535). Сокет часто описывают как <code>IP:порт</code> (например <code>203.0.113.10:443</code>). DNS переводит имя хоста (<code>example.com</code>) в IP, которым реально пользуется сеть.
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 3</div>
            <p class="task-text">Сравните TCP и UDP: надёжность, соединение, типичные применения. Почему поверх TCP обычно делают HTTP API?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans3">Показать ответ</button>
        <div id="ans3" class="answer" role="region" aria-label="Ответ на вопрос 3">
          <strong>Ответ:</strong> TCP — соединение (handshake), порядок и повтор при потере, контроль перегрузки; для API, SSH, большинства «важных» потоков. UDP — датаграммы без встроенных гарантий; DNS, стриминг, игры, где важнее свежесть. HTTP API нужны целые сообщения без потери кусков «по дороге» — TCP это обеспечивает (а TLS/HTTPS строится поверх него).
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 4</div>
            <p class="task-text">Из каких частей состоит HTTP-сообщение? Чем <code>GET</code> отличается от <code>POST</code> по смыслу? Что означают классы кодов 2xx, 4xx, 5xx?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans4">Показать ответ</button>
        <div id="ans4" class="answer" role="region" aria-label="Ответ на вопрос 4">
          <strong>Ответ:</strong> Start line + headers + (опционально) body. <code>GET</code> — прочитать ресурс (не должен менять состояние); <code>POST</code> — создать/выполнить действие (часто не идемпотентен). 2xx — успех; 4xx — ошибка клиента (запрос/права/URL); 5xx — ошибка сервера.
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 5</div>
            <p class="task-text">Что такое HTTPS? Чем он отличается от HTTP? Когда уместен WebSocket вместо классических пар HTTP request/response?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans5">Показать ответ</button>
        <div id="ans5" class="answer" role="region" aria-label="Ответ на вопрос 5">
          <strong>Ответ:</strong> HTTPS = HTTP внутри TLS: шифрование, целостность, проверка сервера (сертификат); обычно порт 443. HTTP без TLS — открытый текст (порт 80), риск перехвата. WebSocket — после upgrade постоянный двусторонний канал (чат, тикер, игра), когда серверу нужно часто пушить данные без нового полного HTTP-цикла каждый раз.
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 1</div>
            <p class="task-text">Сопоставьте порт и типичную службу: <code>80</code>, <code>443</code>, <code>22</code>, <code>5432</code>, <code>8080</code>. Для каждого кратко напишите, зачем разработчик это помнит.</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans6">Показать ответ</button>
        <div id="ans6" class="answer" role="region" aria-label="Ответ на задание 1">
          <strong>Ответ:</strong>
          <ul>
            <li><code>80</code> — HTTP (часто редирект на HTTPS);</li>
            <li><code>443</code> — HTTPS (прод-веб и API);</li>
            <li><code>22</code> — SSH (вход на сервер);</li>
            <li><code>5432</code> — PostgreSQL (часто);</li>
            <li><code>8080</code> — HTTP в разработке (Tomcat/Spring).</li>
          </ul>
          Нужно читать URL, конфиги, firewall и ошибку «Address already in use».
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 2</div>
            <p class="task-text">Разберите URL по частям и подпишите каждую:</p>
<pre><code>https://shop.example.com:443/cart/items?id=15&amp;sort=name#top</code></pre>
            <p class="task-text">Какие части браузер обычно не показывает явно, если они «стандартные»?</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans7">Показать ответ</button>
        <div id="ans7" class="answer" role="region" aria-label="Ответ на задание 2">
          <strong>Ответ:</strong>
          <ul>
            <li>scheme: <code>https</code></li>
            <li>host: <code>shop.example.com</code></li>
            <li>port: <code>443</code></li>
            <li>path: <code>/cart/items</code></li>
            <li>query: <code>id=15&amp;sort=name</code></li>
            <li>fragment: <code>top</code> (на клиенте, обычно не уходит на сервер)</li>
          </ul>
          Порт <code>443</code> для HTTPS часто скрыт в адресной строке как «стандартный».
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 3</div>
            <p class="task-text">Опишите упрощённую последовательность шагов, когда пользователь впервые открывает <code>https://example.com</code> (DNS → соединение → HTTP). На каком шаге появляется IP, на каком — HTML?</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans8">Показать ответ</button>
        <div id="ans8" class="answer" role="region" aria-label="Ответ на задание 3">
          <strong>Пример решения:</strong>
          <ol>
            <li>Кэш/hosts, затем DNS → получаем <strong>IP</strong>.</li>
            <li>TCP (+ TLS для HTTPS) к IP:443.</li>
            <li>HTTP-запрос (с <code>Host: example.com</code>).</li>
            <li>Ответ сервера с телом → браузер получает <strong>HTML</strong> (и дальше CSS/JS).</li>
          </ol>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 4</div>
            <p class="task-text">Для ситуаций выберите скорее TCP или UDP и кратко почему:</p>
            <ol>
              <li>Скачивание файла обновления приложения.</li>
              <li>Онлайн-игра: позиция игрока 30 раз в секунду.</li>
              <li>REST API банка «создать перевод».</li>
              <li>Простой DNS-запрос имени.</li>
            </ol>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans9">Показать ответ</button>
        <div id="ans9" class="answer" role="region" aria-label="Ответ на задание 4">
          <strong>Ответ:</strong>
          <ol>
            <li>TCP — нужна целостность файла.</li>
            <li>Часто UDP (или UDP-подобные) — важнее свежая позиция, чем догнать устаревший пакет; поверх могут быть свои гарантии.</li>
            <li>TCP (+ HTTPS) — нельзя «потерять» или перепутать куски перевода.</li>
            <li>Обычно UDP — короткий запрос/ответ; при необходимости есть TCP fallback.</li>
          </ol>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 5</div>
            <p class="task-text">Подберите подходящий HTTP-метод и ожидаемый класс кода (2xx/4xx/5xx) для сценариев:</p>
            <ol>
              <li>Прочитать профиль пользователя по id.</li>
              <li>Создать новый заказ из корзины.</li>
              <li>Клиент забыл токен авторизации.</li>
              <li>На сервере упала база при обработке.</li>
            </ol>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans10">Показать ответ</button>
        <div id="ans10" class="answer" role="region" aria-label="Ответ на задание 5">
          <strong>Пример решения:</strong>
          <ol>
            <li><code>GET</code> → 2xx (например 200); если нет пользователя — 4xx (404).</li>
            <li><code>POST</code> → 2xx (200/201); при невалидных данных — 4xx (400).</li>
            <li>Любой метод → 4xx (часто 401).</li>
            <li>Любой метод → 5xx (500/503).</li>
          </ol>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 6</div>
            <p class="task-text">Дан черновик запроса. Исправьте/дополните его до осмысленного HTTPS GET JSON API и кратко поясните каждый заголовок:</p>
<pre><code>GET /api/users/42
Host: ???
Accept: ???
</code></pre>
            <p class="task-text">Затем напишите пример стартовой строки успешного ответа.</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans11">Показать ответ</button>
        <div id="ans11" class="answer" role="region" aria-label="Ответ на задание 6">
          <strong>Пример решения:</strong>
<pre><code>GET /api/users/42 HTTP/1.1
Host: api.example.com
Accept: application/json
</code></pre>
          <ul>
            <li><code>Host</code> — какой виртуальный хост на IP;</li>
            <li><code>Accept</code> — клиент ждёт JSON, не HTML.</li>
          </ul>
          Ответ: <code>HTTP/1.1 200 OK</code> (далее заголовки и JSON-тело).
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
        "Задания — Client-Server Model Basic",
        "Задания — Communication Protocols",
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
