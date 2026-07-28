# -*- coding: utf-8 -*-
"""Assemble RU lesson M3 L02 Communication Protocols from L01 shell."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = (
    ROOT
    / "lessons"
    / "003 Client server architecture"
    / "RU"
    / "01_client_server_model_basic.html"
)
OUT = (
    ROOT
    / "lessons"
    / "003 Client server architecture"
    / "RU"
    / "02_communication_protocols.html"
)

BODY = r"""
      <h1>Модуль 3: Клиент-серверная архитектура</h1>
      <h2>Протоколы связи<br><span style="font-size:20px; font-weight:400; color:var(--ink-soft);">Communication Protocols</span></h2>

<p>В уроке 1 мы разобрали <strong>роли</strong>: клиент просит, сервер отвечает. Остаётся вопрос: <em>на каком «языке» они говорят</em>? Без договорённости о формате сообщений две программы не поймут друг друга — как люди без общего языка.</p>
<p><strong>Протокол</strong> — это набор правил общения: что считать началом сообщения, какие поля обязательны, кто первым говорит, как сообщать об ошибке, когда разговор закончен. В этом уроке — путь от общей идеи сети к тому, с чем вы каждый день сталкиваетесь как Java-разработчик: <strong>TCP/IP, DNS, порты, HTTP/HTTPS</strong> и кратко WebSocket.</p>

<figure class="figure">
  <img src="images/m3_l02_stack.png" alt="Слои сетевого стека">
  <figcaption>Рис. 1. Сеть удобно представлять слоями: сверху — смысл для приложения, снизу — доставка «по проводам».</figcaption>
</figure>

<hr />

<h3>2.1. Что такое протокол (с нуля)</h3>
<p>Представьте почту. Правила примерно такие: на конверте адрес, марка, формат письма. Если написать адрес в произвольном месте без индекса — письмо может не дойти. В компьютерах то же самое, только правила записаны в стандартах (RFC и др.).</p>
<p>Протокол отвечает на вопросы:</p>
<ul>
<li>как выглядит сообщение (структура);</li>
<li>кто начинает обмен;</li>
<li>как подтверждать получение;</li>
<li>что делать при потере данных;</li>
<li>как обозначить успех и ошибку.</li>
</ul>
<p>Протоколы бывают <strong>низкоуровневые</strong> (доставка байтов) и <strong>высокоуровневые</strong> (смысл для приложений: «дай страницу», «сохрани заказ»). Приложения почти всегда опираются на готовый стек ОС и библиотек — вам редко нужно руками собирать Ethernet-кадры, но понимать уровни необходимо, иначе HTTP, сокеты и «порт занят» останутся магией.</p>
<hr />

<h3>2.2. Стек протоколов: модель слоёв</h3>
<p>Исторически есть модель <strong>OSI</strong> (7 уровней) — полезна как учебная карта. На практике интернет живёт по модели <strong>TCP/IP</strong> (обычно 4 уровня):</p>

<figure class="figure">
  <img src="images/l02_01_tcpip_stack.svg" alt="Четыре уровня TCP/IP">
  <figcaption>Рис. 2. Упрощённый стек TCP/IP: Application → Transport → Internet → Link.</figcaption>
</figure>

<table>
<thead>
<tr><th>Уровень</th><th>Задача</th><th>Примеры</th></tr>
</thead>
<tbody>
<tr><td>Application</td><td>Смысл для программ</td><td>HTTP, HTTPS, DNS, SMTP, FTP, WebSocket</td></tr>
<tr><td>Transport</td><td>Доставка процессу, порты</td><td>TCP, UDP</td></tr>
<tr><td>Internet</td><td>Адресация и маршрут пакетов</td><td>IP (IPv4 / IPv6), ICMP</td></tr>
<tr><td>Link</td><td>Кадр в локальной сети / среде</td><td>Ethernet, Wi‑Fi</td></tr>
</tbody>
</table>
<p><strong>Инкапсуляция.</strong> Данные приложения «заворачиваются» в заголовки нижних уровней, как письмо в конверт, конверт в пакет, пакет в контейнер. На приёме заголовки снимаются в обратном порядке. Поэтому в Wireshark вы видите кадр → IP → TCP → HTTP.</p>
<hr />

<h3>2.3. IP-адрес: «где» находится узел</h3>
<p><strong>IP-адрес</strong> — числовой идентификатор узла в сети (упрощённо: «какой компьютер»). Примеры IPv4: <code>192.168.1.5</code>, <code>203.0.113.10</code>. IPv6 длиннее и нужен из‑за нехватки адресов IPv4.</p>
<p>Частные (локальные) диапазоны вроде <code>192.168.x.x</code>, <code>10.x.x.x</code> не маршрутизируются в интернет «как есть» — ими пользуются домашние и корпоративные сети. Публичный адрес «виден» снаружи (часто через NAT роутера).</p>
<p>Для разработчика важно: клиент должен знать, <strong>куда</strong> стучаться. Люди помнят <code>example.com</code>, машины — IP. Мост между ними — DNS (ниже).</p>
<hr />

<h3>2.4. Порт: «какая программа» на этом компьютере</h3>
<p>На одной машине одновременно работают браузер, IDE, СУБД, ваш Spring-сервер. IP один — программ много. <strong>Порт</strong> — число от 0 до 65535, которое уточняет: «пакет для <em>этой</em> службы».</p>

<figure class="figure">
  <img src="images/l02_02_ip_port.svg" alt="IP-адрес и порт образуют адрес сокета">
  <figcaption>Рис. 3. Сокет на стороне сервера часто описывают как IP:порт — например, 203.0.113.10:443.</figcaption>
</figure>

<p><strong>Хорошо известные порты</strong> (запомните как ориентир):</p>
<table>
<thead>
<tr><th>Порт</th><th>Служба</th></tr>
</thead>
<tbody>
<tr><td>80</td><td>HTTP</td></tr>
<tr><td>443</td><td>HTTPS</td></tr>
<tr><td>22</td><td>SSH</td></tr>
<tr><td>25 / 587</td><td>почта (SMTP)</td></tr>
<tr><td>3306</td><td>MySQL (часто)</td></tr>
<tr><td>5432</td><td>PostgreSQL (часто)</td></tr>
<tr><td>8080</td><td>часто HTTP в разработке (Tomcat, Spring)</td></tr>
</tbody>
</table>
<p>Порты &lt; 1024 на Unix обычно требуют прав администратора для прослушивания. Ошибка «Address already in use» значит: другой процесс уже слушает этот порт.</p>
<hr />

<h3>2.5. DNS: имя → адрес</h3>
<p><strong>DNS (Domain Name System)</strong> — распределённый «телефонный справочник» интернета: по имени хоста возвращает IP (и другую информацию).</p>

<figure class="figure">
  <img src="images/l02_03_dns.svg" alt="Клиент спрашивает DNS, затем идёт на сервер">
  <figcaption>Рис. 4. Сначала резолвинг имени, потом уже прикладной запрос к серверу.</figcaption>
</figure>

<p>Упрощённый путь при открытии сайта:</p>
<ol>
<li>Браузер смотрит кэш / файл hosts.</li>
<li>Спрашивает DNS-резолвер (часто у провайдера или 8.8.8.8).</li>
<li>Получает IP.</li>
<li>Устанавливает соединение с этим IP на нужном порту (443 для HTTPS).</li>
<li>Отправляет HTTP-запрос (в заголовке <code>Host</code> всё ещё имя сайта — на одном IP может жить много сайтов).</li>
</ol>
<p>Для Java: при сбое «UnknownHostException» проблема часто в DNS/сети, а не в вашем JSON-парсере.</p>
<hr />

<h3>2.6. TCP и UDP: два характера доставки</h3>
<p>На транспортном уровне два главных героя:</p>
<p><strong>TCP (Transmission Control Protocol)</strong> — надёжный поток байтов:</p>
<ul>
<li>устанавливает соединение (handshake);</li>
<li>гарантирует порядок и повтор при потере;</li>
<li>контролирует перегрузку.</li>
</ul>
<p>Именно поверх TCP работают HTTP/1.x, HTTPS, большинство API, SSH, JDBC-подключения к СУБД.</p>

<figure class="figure">
  <img src="images/l02_04_tcp_handshake.svg" alt="Трёхстороннее рукопожатие TCP">
  <figcaption>Рис. 5. Three-way handshake: SYN → SYN-ACK → ACK. После этого канал готов к данным.</figcaption>
</figure>

<p><strong>UDP (User Datagram Protocol)</strong> — «отправил датаграмму и не жду гарантий»:</p>
<ul>
<li>быстрее и проще;</li>
<li>нет встроенной надёжности и порядка;</li>
<li>удобен для DNS-запросов, стриминга, игр, VoIP — там, где важнее свежесть, чем каждый потерянный пакет.</li>
</ul>
<p>Правило новичка: <strong>если не уверены — почти наверняка вам нужен TCP</strong> (через HTTP-клиент / сервер). UDP появится, когда вы сознательно выберете низкую задержку ценой возможных потерь.</p>
<hr />

<h3>2.7. HTTP — главный протокол веба</h3>
<p><strong>HTTP (HyperText Transfer Protocol)</strong> — прикладной протокол запрос–ответ поверх (обычно) TCP. Клиент отправляет запрос, сервер — ответ. Классический веб, REST API, многие мобильные бэкенды — это HTTP.</p>

<h4 style="font-family:'Source Serif 4',serif;font-size:18px;color:var(--ink);margin:28px 0 12px;">Строение сообщения</h4>
<figure class="figure">
  <img src="images/l02_05_http_message.svg" alt="Start line, headers, body">
  <figcaption>Рис. 6. И запрос, и ответ: стартовая строка + заголовки + (опционально) тело.</figcaption>
</figure>

<p><strong>Пример запроса (упрощённо):</strong></p>
<pre><code>GET /hello HTTP/1.1
Host: example.com
Accept: text/html
</code></pre>
<p><strong>Пример ответа:</strong></p>
<pre><code>HTTP/1.1 200 OK
Content-Type: text/html; charset=UTF-8
Content-Length: 13

Hello, world!
</code></pre>

<h4 style="font-family:'Source Serif 4',serif;font-size:18px;color:var(--ink);margin:28px 0 12px;">Методы</h4>
<table>
<thead>
<tr><th>Метод</th><th>Идея</th><th>Типично идемпотентен?</th></tr>
</thead>
<tbody>
<tr><td><code>GET</code></td><td>Прочитать ресурс</td><td>Да (не должен менять состояние)</td></tr>
<tr><td><code>POST</code></td><td>Создать / выполнить действие</td><td>Обычно нет</td></tr>
<tr><td><code>PUT</code></td><td>Заменить ресурс целиком</td><td>Да</td></tr>
<tr><td><code>PATCH</code></td><td>Частично обновить</td><td>Зависит от дизайна</td></tr>
<tr><td><code>DELETE</code></td><td>Удалить</td><td>Да (повторный DELETE того же — тот же итог)</td></tr>
</tbody>
</table>
<p>В браузере формы чаще дают GET/POST; в API вы свободно используете весь набор через клиенты.</p>

<h4 style="font-family:'Source Serif 4',serif;font-size:18px;color:var(--ink);margin:28px 0 12px;">Коды статуса</h4>
<p>Первая цифра — класс:</p>
<ul>
<li><strong>1xx</strong> — информационные (редко видны вручную);</li>
<li><strong>2xx</strong> — успех (<code>200 OK</code>, <code>201 Created</code>, <code>204 No Content</code>);</li>
<li><strong>3xx</strong> — перенаправление (<code>301</code>, <code>302</code>, <code>304 Not Modified</code>);</li>
<li><strong>4xx</strong> — ошибка клиента (<code>400</code> плохой запрос, <code>401</code> не авторизован, <code>403</code> запрещено, <code>404</code> не найдено, <code>409</code> конфликт);</li>
<li><strong>5xx</strong> — ошибка сервера (<code>500</code>, <code>502</code>, <code>503</code>).</li>
</ul>
<p>Правило отладки: <strong>4xx — смотри запрос/токен/URL; 5xx — смотри логи сервера</strong>.</p>

<h4 style="font-family:'Source Serif 4',serif;font-size:18px;color:var(--ink);margin:28px 0 12px;">Важные заголовки</h4>
<ul>
<li><code>Host</code> — какой виртуальный хост нужен;</li>
<li><code>Content-Type</code> / <code>Accept</code> — формат тела (<code>application/json</code>, <code>text/html</code>…);</li>
<li><code>Authorization</code> — кто вы (часто <code>Bearer &lt;token&gt;</code>);</li>
<li><code>Cookie</code> / <code>Set-Cookie</code> — состояние сессии в браузере;</li>
<li><code>Cache-Control</code> — можно ли кэшировать.</li>
</ul>
<hr />

<h3>2.8. HTTPS = HTTP + TLS</h3>
<figure class="figure">
  <img src="images/l02_06_http_https.svg" alt="Сравнение HTTP и HTTPS">
  <figcaption>Рис. 7. HTTPS — это не «другой язык страниц», а HTTP внутри защищённого канала TLS.</figcaption>
</figure>

<p><strong>TLS (Transport Layer Security)</strong> даёт:</p>
<ul>
<li><strong>шифрование</strong> — перехватчик в кафе не читает пароль простым текстом;</li>
<li><strong>целостность</strong> — данные не подменят по дороге незаметно;</li>
<li><strong>аутентификацию сервера</strong> — сертификат подтверждает, что вы говорите с нужным сайтом (при правильной проверке цепочки).</li>
</ul>
<p>URL <code>https://...</code> обычно идёт на порт <strong>443</strong>. В Java современные клиенты (<code>java.net.http.HttpClient</code>) по умолчанию умеют HTTPS; для самоподписанных сертификатов в разработке нужны отдельные настройки — в проде так делать нельзя.</p>
<hr />

<h3>2.9. HTTP/1.1, HTTP/2, HTTP/3 — кратко</h3>
<ul>
<li><strong>HTTP/1.1</strong> — классика: текстовые сообщения, keep-alive, но проблема «очередь запросов» на одном соединении (head-of-line).</li>
<li><strong>HTTP/2</strong> — бинарный фрейминг, мультиплексирование многих запросов в одном TCP-соединении, сжатие заголовков.</li>
<li><strong>HTTP/3</strong> — поверх <strong>QUIC</strong> (обычно UDP): ещё лучше переживает потери и смену сети (мобильный интернет).</li>
</ul>
<p>Для вашей логики API методы и коды остаются теми же; меняется «труба» под капотом. Браузер и сервер договариваются о версии автоматически.</p>
<hr />

<h3>2.10. WebSocket и другие протоколы рядом</h3>
<figure class="figure">
  <img src="images/l02_07_http_vs_ws.svg" alt="HTTP запрос-ответ против двустороннего WebSocket">
  <figcaption>Рис. 8. HTTP — пары запрос/ответ; WebSocket — постоянный двусторонний канал после рукопожатия.</figcaption>
</figure>

<p><strong>WebSocket</strong> начинается с HTTP-upgrade, затем стороны шлют сообщения в обе стороны без нового «полного» HTTP-цикла каждый раз. Удобно для чатов, онлайн-игр, тикеров. Не заменяет REST целиком — дополняет там, где нужен push с сервера.</p>
<p>Рядом по смыслу (знать названия):</p>
<ul>
<li><strong>gRPC</strong> — RPC поверх HTTP/2, часто с Protobuf;</li>
<li><strong>SMTP/IMAP</strong> — почта;</li>
<li><strong>FTP/SFTP</strong> — файлы (SFTP — по SSH);</li>
<li><strong>AMQP / Kafka-протокол</strong> — очереди и стримы сообщений (другая модель, не классический request/response страницы).</li>
</ul>
<hr />

<h3>2.11. URL: как прочитать адрес целиком</h3>
<pre><code>https://www.example.com:443/shop/items?id=42&amp;sort=price#reviews
│       │               │    │           │              │
│       │               │    │           │              └ fragment (на клиенте)
│       │               │    │           └ query string
│       │               │    └ path
│       │               └ port (часто скрыт, если стандартный)
│       └ host
└ scheme (http / https / …)
</code></pre>
<p>В Java удобно разбирать через <code>URI</code> / <code>URL</code>, а собирать запросы — через HTTP-клиент, не конкатенируя строки вручную с ошибками кодирования.</p>
<hr />

<h3>2.12. Мини-пример: HTTP из Java (забегая вперёд)</h3>
<p>Полный клиентский стек — в уроке 3, но чтобы протокол «ожил»:</p>
<pre><code class="language-java">import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;

public class QuickGet {
    public static void main(String[] args) throws Exception {
        HttpClient client = HttpClient.newHttpClient();
        HttpRequest request = HttpRequest.newBuilder()
                .uri(URI.create("https://example.com"))
                .GET()
                .build();
        HttpResponse&lt;String&gt; response =
                client.send(request, HttpResponse.BodyHandlers.ofString());
        System.out.println(response.statusCode());
        System.out.println(response.body().substring(0, Math.min(200, response.body().length())));
    }
}
</code></pre>
<p>Здесь видны слои: ваш код (application) → HTTP → TLS/TCP → IP → сеть. Вы пишете только верх, ОС и библиотека делают остальное.</p>
<hr />

<h3>2.13. Углублённый уровень: для Middle/Senior разработчиков</h3>
<p><strong>1. Идемпотентность и безопасные методы.</strong> GET не должен менять состояние (кэши, повторы прокси). Для платежей используют идемпотентные ключи на POST.</p>
<p><strong>2. At-least-once и повторы.</strong> Сеть врёт: клиент мог не получить 200, хотя сервер уже создал заказ. Дизайн API обязан переживать retry.</p>
<p><strong>3. CORS</strong> — политика браузера: JS с origin A не может свободно читать ответы origin B без заголовков с сервера. Это не «баг Java», а защита пользователя.</p>
<p><strong>4. TLS termination.</strong> Часто сертификат заканчивается на балансировщике/ingress; до приложения внутри кластера идёт HTTP. Безопасность периметра ≠ шифрование всего пути — проектируйте осознанно.</p>
<p><strong>5. HTTP/2 multiplexing vs TCP HOL.</strong> HTTP/2 лечит очередь на уровне HTTP, но потеря пакета в TCP всё ещё бьёт по всем потокам; HTTP/3/QUIC уменьшает эту боль.</p>
<p><strong>6. Контракт и версия.</strong> Менять семантику <code>/v1/orders</code> без версии — ломать клиентов. Лучше явная версия или совместимое расширение полей.</p>
<p><strong>7. Наблюдаемость протокола.</strong> Логируйте method, path, status, latency, correlation-id. Для отладки — <code>curl -v</code>, DevTools → Network, иногда Wireshark/mitmproxy (только на своих стендах).</p>
<hr />

<h3>2.14. Основные термины этой темы</h3>
<table>
<thead>
<tr><th>Термин</th><th>Значение</th></tr>
</thead>
<tbody>
<tr><td>Protocol</td><td>Правила обмена сообщениями</td></tr>
<tr><td>TCP/IP stack</td><td>Слои Application / Transport / Internet / Link</td></tr>
<tr><td>IP address</td><td>Адрес узла в сети</td></tr>
<tr><td>Port</td><td>Номер службы на узле (0–65535)</td></tr>
<tr><td>DNS</td><td>Имя хоста → IP</td></tr>
<tr><td>TCP / UDP</td><td>Надёжный поток / лёгкие датаграммы</td></tr>
<tr><td>HTTP</td><td>Прикладной запрос–ответ веба и API</td></tr>
<tr><td>Status code</td><td>Числовой итог обработки запроса</td></tr>
<tr><td>TLS / HTTPS</td><td>Защищённый канал + HTTP внутри</td></tr>
<tr><td>WebSocket</td><td>Двусторонний канал после upgrade</td></tr>
<tr><td>URL / URI</td><td>Адрес ресурса (схема, хост, путь, query…)</td></tr>
</tbody>
</table>
<hr />

<h3>2.15. Краткое резюме</h3>
<ul>
<li>Протокол — общий язык; сеть устроена слоями (TCP/IP).</li>
<li>IP говорит <em>куда</em>, порт — <em>какой программе</em>; DNS переводит имя в IP.</li>
<li>TCP — надёжное соединение; UDP — быстрые датаграммы без гарантий.</li>
<li>HTTP — методы, заголовки, тело, коды статуса; это основа веба и REST.</li>
<li>HTTPS = HTTP по TLS; для паролей и API это норма по умолчанию.</li>
<li>WebSocket — для постоянного двустороннего обмена; HTTP/2 и HTTP/3 улучшают транспорт.</li>
<li>На продвинутом уровне: идемпотентность, retry, CORS, TLS termination, версия API, наблюдаемость.</li>
</ul>

      <div class="next-topic">
        <em>Следующая тема:</em> <strong>Client-Side Components</strong> — что бывает на стороне клиента: браузер, мобильные и десктопные клиенты, cookies/storage, как Java-приложение само становится HTTP-клиентом.
      </div>
"""

src = SRC.read_text(encoding="utf-8")
head = src[: src.index("<body>")]
head = head.replace(
    "Client-Server Model Basic — Lesson 1",
    "Communication Protocols — Lesson 2",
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
