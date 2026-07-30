# -*- coding: utf-8 -*-
"""Write M5 L09 Modern Frameworks for Multithreading SVG diagrams (clean UTF-8)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "lessons" / "005 Operating Systems Multithreading" / "RU" / "images"
IMG.mkdir(parents=True, exist_ok=True)


def w(name: str, content: str) -> None:
    path = IMG / name
    path.write_text(content.strip() + "\n", encoding="utf-8")
    raw = path.read_bytes()
    bad = sum(1 for c in raw if c < 32 and c not in (9, 10, 13))
    if bad:
        raise SystemExit(f"{name}: {bad} control chars")
    print("OK", name)


w(
    "l09_01_landscape.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="28" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Современный ландшафт concurrency в Java</text>
  <rect x="30" y="55" width="160" height="160" rx="10" fill="#1450d1"/>
  <text x="110" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Executor</text>
  <text x="110" y="135" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">+ Future</text>
  <text x="110" y="170" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">база JDK</text>
  <rect x="210" y="55" width="160" height="160" rx="10" fill="#0e2a63"/>
  <text x="290" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Completable</text>
  <text x="290" y="135" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Future</text>
  <text x="290" y="170" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">композиция</text>
  <rect x="390" y="55" width="160" height="160" rx="10" fill="#2f6fed"/>
  <text x="470" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Reactive</text>
  <text x="470" y="135" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Streams</text>
  <text x="470" y="170" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">backpressure</text>
  <rect x="570" y="55" width="160" height="160" rx="10" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="650" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#0e2a63">Virtual</text>
  <text x="650" y="135" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#0e2a63">Threads</text>
  <text x="650" y="170" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">Java 21+</text>
  <text x="380" y="260" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Один стек инструментов — разные задачи и trade-off</text>
</svg>
""",
)

w(
    "l09_02_completable.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="28" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Конвейер CompletableFuture</text>
  <rect x="40" y="80" width="140" height="80" rx="10" fill="#1450d1"/>
  <text x="110" y="125" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">supplyAsync</text>
  <path d="M190 120 H230" stroke="#0e2a63" stroke-width="2"/>
  <polygon points="230,114 245,120 230,126" fill="#0e2a63"/>
  <rect x="250" y="80" width="140" height="80" rx="10" fill="#0e2a63"/>
  <text x="320" y="125" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">thenApply</text>
  <path d="M400 120 H440" stroke="#0e2a63" stroke-width="2"/>
  <polygon points="440,114 455,120 440,126" fill="#0e2a63"/>
  <rect x="460" y="80" width="140" height="80" rx="10" fill="#2f6fed"/>
  <text x="530" y="125" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">thenCombine</text>
  <path d="M610 120 H640" stroke="#0e2a63" stroke-width="2"/>
  <polygon points="640,114 655,120 640,126" fill="#0e2a63"/>
  <rect x="660" y="90" width="70" height="60" rx="10" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="695" y="125" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#0e2a63">join</text>
  <text x="380" y="220" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Асинхронные стадии + композиция вместо callback hell</text>
  <text x="380" y="250" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">exceptionally / handle — единая обработка ошибок на цепочке</text>
</svg>
""",
)

w(
    "l09_03_virtual.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="28" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Platform threads vs Virtual threads</text>
  <rect x="40" y="55" width="320" height="180" rx="12" fill="#fff" stroke="#c0392b" stroke-width="2"/>
  <text x="200" y="95" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#c0392b">Platform (OS) thread</text>
  <text x="70" y="135" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">тяжёлый: стек ~MB</text>
  <text x="70" y="160" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">лимит: сотни–тысячи</text>
  <text x="70" y="185" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">блокировка = занятый OS thread</text>
  <rect x="400" y="55" width="320" height="180" rx="12" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="560" y="95" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#1450d1">Virtual thread</text>
  <text x="430" y="135" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">лёгкий: стек по мере нужды</text>
  <text x="430" y="160" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">миллионы «ожидающих»</text>
  <text x="430" y="185" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">блокировка → unmount с carrier</text>
  <text x="380" y="270" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Императивный код + высокая конкуренция I/O без пула на каждую задачу</text>
</svg>
""",
)

w(
    "l09_04_reactive.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="28" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Reactive Streams: Publisher → Subscriber</text>
  <rect x="50" y="80" width="160" height="100" rx="12" fill="#1450d1"/>
  <text x="130" y="125" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Publisher</text>
  <text x="130" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">Flux / Flowable</text>
  <path d="M220 130 H280" stroke="#0e2a63" stroke-width="2"/>
  <rect x="290" y="70" width="180" height="120" rx="12" fill="#0e2a63"/>
  <text x="380" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Operators</text>
  <text x="380" y="140" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">map / flatMap</text>
  <text x="380" y="160" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">filter / buffer</text>
  <path d="M480 130 H540" stroke="#0e2a63" stroke-width="2"/>
  <rect x="550" y="80" width="160" height="100" rx="12" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="630" y="125" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#0e2a63">Subscriber</text>
  <text x="630" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">request(n)</text>
  <text x="380" y="240" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Backpressure: потребитель говорит, сколько данных готов принять</text>
  <text x="380" y="270" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">Reactor / RxJava — реализация модели на небольшом числе потоков</text>
</svg>
""",
)

w(
    "l09_05_choose.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 320" role="img">
  <rect width="760" height="320" fill="#f4f8ff"/>
  <text x="380" y="28" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Как выбирать модель</text>
  <rect x="40" y="55" width="210" height="200" rx="10" fill="#1450d1"/>
  <text x="145" y="95" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Пул + Future</text>
  <text x="145" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">CPU-bound</text>
  <text x="145" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">явный лимит</text>
  <text x="145" y="180" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">простая модель</text>
  <rect x="275" y="55" width="210" height="200" rx="10" fill="#0e2a63"/>
  <text x="380" y="95" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Virtual threads</text>
  <text x="380" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">много блокир. I/O</text>
  <text x="380" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">привычный код</text>
  <text x="380" y="180" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">Tomcat/Servlet 21+</text>
  <rect x="510" y="55" width="210" height="200" rx="10" fill="#2f6fed"/>
  <text x="615" y="95" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Reactive</text>
  <text x="615" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">потоки событий</text>
  <text x="615" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">streaming API</text>
  <text x="615" y="180" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">end-to-end non-block</text>
  <text x="380" y="295" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Не смешивайте три стиля в одном сервисе без причины</text>
</svg>
""",
)

w(
    "l09_06_structured.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="28" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Structured Concurrency (идея)</text>
  <rect x="180" y="55" width="400" height="180" rx="14" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="380" y="90" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#0e2a63">Один scope задачи</text>
  <rect x="220" y="115" width="120" height="70" rx="8" fill="#1450d1"/>
  <text x="280" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">fork A</text>
  <rect x="360" y="115" width="120" height="70" rx="8" fill="#0e2a63"/>
  <text x="420" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">fork B</text>
  <rect x="500" y="115" width="50" height="70" rx="8" fill="#2f6fed"/>
  <text x="525" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" font-weight="700" fill="#fff">…</text>
  <text x="380" y="210" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">join / cancel всех вместе</text>
  <text x="380" y="270" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Нет «забытых» потоков: жизнь подзадач = жизнь родительского scope</text>
</svg>
""",
)
