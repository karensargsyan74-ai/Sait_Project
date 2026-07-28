# -*- coding: utf-8 -*-
"""Assemble RU tasks for M3 L01 Client-Server Model Basic from M1 L14 shell."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "Tasks" / "001 Java programming language" / "RU" / "14_exceptions_tasks.html"
OUT = (
    ROOT
    / "Tasks"
    / "003 Client server architecture"
    / "RU"
    / "01_client_server_model_basic_tasks.html"
)

BODY = r"""
      <h1>Модуль 3: Клиент-серверная архитектура (задания)</h1>
      <h2>Основы модели «клиент–сервер»<br><span style="font-size:20px;font-weight:400;color:var(--ink-soft);">Client-Server Model Basic</span></h2>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 1</div>
            <p class="task-text">Что такое клиент и что такое сервер в модели client–server? Почему это <em>роли</em>, а не «виды железа»? Кто обычно <strong>инициирует</strong> обмен?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans1">Показать ответ</button>
        <div id="ans1" class="answer" role="region" aria-label="Ответ на вопрос 1">
          <strong>Ответ:</strong> Клиент — сторона, которая запрашивает услугу; сервер — сторона, которая ожидает запросы и обрабатывает их. Один и тот же компьютер/программа может быть клиентом в одном разговоре (например, JDBC → БД) и сервером в другом (браузер → ваш API). В классической модели обмен <strong>инициирует клиент</strong>.
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 2</div>
            <p class="task-text">Опишите цикл «запрос–ответ». Может ли «ошибка» быть нормальным ответом сервера? Чем это отличается от «сеть упала»?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans2">Показать ответ</button>
        <div id="ans2" class="answer" role="region" aria-label="Ответ на вопрос 2">
          <strong>Ответ:</strong> Клиент формирует request → передаёт по сети → сервер обрабатывает → возвращает response → клиент его использует. Осмысленный отказ («неверный пароль», «недостаточно средств», «не найдено») — это тоже ответ в рамках протокола. «Сеть упала» / таймаут — сбой доставки или недоступность, а не бизнес-ответ с кодом/телом от приложения.
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 3</div>
            <p class="task-text">Чем тонкий клиент отличается от толстого? Почему критичные правила (деньги, права) нельзя оставлять только на клиенте?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans3">Показать ответ</button>
        <div id="ans3" class="answer" role="region" aria-label="Ответ на вопрос 3">
          <strong>Ответ:</strong> Тонкий — мало бизнес-логики, в основном UI и вызовы сервера. Толстый — много логики/кэша/офлайна на клиенте. Клиент под контролем пользователя (его можно подделать/обойти), поэтому проверки прав и денег должны выполняться на сервере.
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 4</div>
            <p class="task-text">Что такое 2-tier и 3-tier? Назовите три уровня классической трёхуровневой схемы и кратко задачу каждого.</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans4">Показать ответ</button>
        <div id="ans4" class="answer" role="region" aria-label="Ответ на вопрос 4">
          <strong>Ответ:</strong> 2-tier — клиент напрямую к серверу данных (часто desktop → БД). 3-tier: <strong>Presentation</strong> (UI), <strong>Application/Business</strong> (правила, API), <strong>Data</strong> (БД и хранилища). Слои позволяют менять UI, логику и хранение относительно независимо и обслуживать несколько клиентов одним API.
        </div>
      </div>

      <div class="task task-theory">
        <div class="task-header">
          <div>
            <div class="task-num">Вопрос 5</div>
            <p class="task-text">Чем stateful отличается от stateless? Что такое scale up и scale out? Зачем при горизонтальном масштабировании часто любят stateless?</p>
          </div>
          <span class="task-badge badge-theory">Вопрос</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans5">Показать ответ</button>
        <div id="ans5" class="answer" role="region" aria-label="Ответ на вопрос 5">
          <strong>Ответ:</strong> Stateful — сервер «помнит» предыдущие шаги разговора с клиентом. Stateless — каждый запрос самодостаточен (или состояние во внешнем хранилище). Scale up — усилить одну машину; scale out — добавить машины за балансировщиком. При scale out любой инстанс может взять следующий запрос, если нет уникальной «памяти только в этом процессе».
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 1</div>
            <p class="task-text">Для каждого сценария укажите, кто клиент, а кто сервер (роль в <em>этом</em> разговоре):</p>
            <ol>
              <li>Браузер открывает сайт интернет-магазина.</li>
              <li>Java-приложение через JDBC выполняет <code>SELECT</code> в PostgreSQL.</li>
              <li>Мобильный банк запрашивает баланс у бэкенда банка.</li>
              <li>Ваш Spring-сервис вызывает внешний платёжный HTTP API.</li>
            </ol>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans6">Показать ответ</button>
        <div id="ans6" class="answer" role="region" aria-label="Ответ на задание 1">
          <strong>Ответ:</strong>
          <ol>
            <li>Клиент — браузер; сервер — веб-сервер/бэкенд магазина.</li>
            <li>Клиент — Java-приложение; сервер — PostgreSQL.</li>
            <li>Клиент — мобильное приложение; сервер — бэкенд банка.</li>
            <li>Клиент — ваш Spring-сервис; сервер — платёжный API (при этом для браузера пользователей ваш Spring сам является сервером).</li>
          </ol>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 2</div>
            <p class="task-text">Опишите по шагам цикл запрос–ответ для действия «положить товар в корзину» в интернет-магазине (что делает клиент, что делает сервер, что возвращается). Укажите хотя бы один пример <em>осмысленной ошибки</em> как ответа.</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans7">Показать ответ</button>
        <div id="ans7" class="answer" role="region" aria-label="Ответ на задание 2">
          <strong>Пример решения:</strong>
          <ol>
            <li>Клиент (браузер/приложение) отправляет запрос: id товара, количество, токен сессии.</li>
            <li>Сервер проверяет авторизацию, наличие товара, лимиты.</li>
            <li>Сервер обновляет корзину в БД/хранилище и формирует ответ (новая корзина / OK).</li>
            <li>Клиент обновляет UI.</li>
          </ol>
          Осмысленная ошибка-ответ: «товар закончился», «нужно войти», «количество &gt; остатка» — это не обрыв сети, а отказ приложения.
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 3</div>
            <p class="task-text">Классифицируйте как <strong>тонкий</strong> или <strong>толстый</strong> клиент (кратко почему):</p>
            <ol>
              <li>Простая HTML-форма, все расчёты скидок только на сервере.</li>
              <li>Desktop JavaFX с офлайн-режимом и локальной БД, редкая синхронизация.</li>
              <li>Мобильное приложение с богатым UI, но оплата только через API банка.</li>
            </ol>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans8">Показать ответ</button>
        <div id="ans8" class="answer" role="region" aria-label="Ответ на задание 3">
          <strong>Ответ:</strong>
          <ol>
            <li>Тонкий — UI + отправка данных, логика на сервере.</li>
            <li>Толстый — много логики и данных локально.</li>
            <li>Гибрид / скорее толще по UI, но критичная оплата на сервере; часто называют «smart client», не чисто thin.</li>
          </ol>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 4</div>
            <p class="task-text">Спроектируйте <strong>3-tier</strong> для сервиса «заметки пользователя»: что относится к Presentation, Application и Data? Назовите по одному примеру компонента на каждом уровне.</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans9">Показать ответ</button>
        <div id="ans9" class="answer" role="region" aria-label="Ответ на задание 4">
          <strong>Пример решения:</strong>
          <ul>
            <li><strong>Presentation:</strong> веб-страница / мобильный экран списка заметок.</li>
            <li><strong>Application:</strong> API <code>/notes</code>, проверка владельца заметки, валидация текста.</li>
            <li><strong>Data:</strong> таблица <code>notes</code> в PostgreSQL (или аналог).</li>
          </ul>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 5</div>
            <p class="task-text">Для каждого случая выберите скорее <strong>stateful</strong> или <strong>stateless</strong> подход на сервере и кратко обоснуйте:</p>
            <ol>
              <li>Мастер из 5 шагов регистрации, сервер помнит номер шага в памяти процесса.</li>
              <li>REST API «получить товар по id», любой сервер может ответить одинаково.</li>
              <li>Корзина хранится в Redis по session id, а приложение само по себе не держит корзину в поле объекта.</li>
            </ol>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans10">Показать ответ</button>
        <div id="ans10" class="answer" role="region" aria-label="Ответ на задание 5">
          <strong>Ответ:</strong>
          <ol>
            <li>Stateful (состояние в памяти конкретного процесса) — плохо масштабируется без sticky sessions.</li>
            <li>Stateless — идеальный простой случай.</li>
            <li>Приложение ближе к <strong>stateless</strong> (состояние вынесено во внешнее хранилище); сессия как данные есть, но не «приклеена» к одному JVM-процессу.</li>
          </ol>
        </div>
      </div>

      <div class="task task-practice">
        <div class="task-header">
          <div>
            <div class="task-num">Задание 6</div>
            <p class="task-text">Нагрузка на сайт выросла: один сервер приложений не успевает. Предложите план из 3–4 шагов (используйте термины scale up / scale out / load balancer). Укажите одну проблему, если сессии хранятся только в памяти одного процесса.</p>
          </div>
          <span class="task-badge badge-practice">Практика</span>
        </div>
        <button type="button" class="answer-toggle" aria-expanded="false" data-target="ans11">Показать ответ</button>
        <div id="ans11" class="answer" role="region" aria-label="Ответ на задание 6">
          <strong>Пример решения:</strong>
          <ol>
            <li>Измерить, где узкое место (CPU, БД, сеть).</li>
            <li>Краткосрочно — scale up (больше CPU/RAM), если есть запас.</li>
            <li>Устойчиво — scale out: несколько инстансов приложения за load balancer.</li>
            <li>Вынести сессии/состояние во внешнее хранилище или сделать API ближе к stateless.</li>
          </ol>
          Проблема памяти процесса: следующий запрос пользователя может попасть на другой инстанс без его сессии → «разлогинило» / пустая корзина (нужны sticky sessions или общее хранилище сессий).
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
    head.replace("Задания — Exceptions", "Задания — Client-Server Model Basic")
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
print("OK", OUT.relative_to(ROOT), "tasks=", html.count('class="task '))
