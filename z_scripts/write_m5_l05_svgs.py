# -*- coding: utf-8 -*-
"""Write M5 L05 Synchronization SVG diagrams (clean UTF-8)."""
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
    "l05_01_race.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="30" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Гонка: оба читают 10, оба пишут 11</text>
  <rect x="280" y="50" width="200" height="50" rx="10" fill="#0e2a63"/>
  <text x="380" y="80" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">counter = 10</text>
  <rect x="40" y="130" width="280" height="100" rx="12" fill="#1450d1"/>
  <text x="180" y="170" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Thread A: read 10</text>
  <text x="180" y="195" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#dbe7ff">write 11</text>
  <rect x="440" y="130" width="280" height="100" rx="12" fill="#2f6fed"/>
  <text x="580" y="170" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Thread B: read 10</text>
  <text x="580" y="195" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#dbe7ff">write 11</text>
  <text x="380" y="270" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" fill="#c0392b">Ожидали 12 — получили 11</text>
</svg>
""",
)

w(
    "l05_02_synchronized.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="30" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">synchronized: один владеет монитором</text>
  <rect x="280" y="55" width="200" height="60" rx="10" fill="#0e2a63"/>
  <text x="380" y="90" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">monitor (lock)</text>
  <rect x="40" y="150" width="280" height="90" rx="12" fill="#1450d1"/>
  <text x="180" y="185" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Thread A — владеет</text>
  <text x="180" y="210" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">критическая секция</text>
  <rect x="440" y="150" width="280" height="90" rx="12" fill="#e8f0fe" stroke="#c0392b" stroke-width="2"/>
  <text x="580" y="185" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#c0392b">Thread B — BLOCKED</text>
  <text x="580" y="210" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">ждёт monitor</text>
  <text x="380" y="275" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">В критическую секцию входит только один поток</text>
</svg>
""",
)

w(
    "l05_03_wait_notify.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="30" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">wait / notify: ожидание условия</text>
  <rect x="40" y="70" width="280" height="160" rx="12" fill="#1450d1"/>
  <text x="180" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Consumer</text>
  <text x="180" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">queue пуста → wait()</text>
  <text x="180" y="175" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">отпускает монитор</text>
  <rect x="440" y="70" width="280" height="160" rx="12" fill="#0e2a63"/>
  <text x="580" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Producer</text>
  <text x="580" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">положил элемент</text>
  <text x="580" y="175" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">notify() / notifyAll()</text>
  <path d="M330 150 H430" stroke="#2f6fed" stroke-width="3"/>
  <text x="380" y="270" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">wait всегда в цикле while (условие) — не в if</text>
</svg>
""",
)

w(
    "l05_04_volatile.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 280" role="img">
  <rect width="760" height="280" fill="#f4f8ff"/>
  <text x="380" y="30" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">volatile: видимость, не атомарность</text>
  <rect x="60" y="70" width="280" height="130" rx="12" fill="#1450d1"/>
  <text x="200" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Writer</text>
  <text x="200" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">flag = true</text>
  <path d="M350 135 H410" stroke="#0e2a63" stroke-width="3"/>
  <rect x="300" y="55" width="160" height="50" rx="8" fill="#0e2a63"/>
  <text x="380" y="85" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">volatile flag</text>
  <rect x="420" y="70" width="280" height="130" rx="12" fill="#2f6fed"/>
  <text x="560" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Reader</text>
  <text x="560" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">видит true</text>
  <text x="380" y="240" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">volatile гарантирует видимость чтения/записи флага</text>
  <text x="380" y="265" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">НО counter++ всё равно не атомарно — нужен AtomicInteger или lock</text>
</svg>
""",
)

w(
    "l05_05_deadlock.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="30" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Deadlock: круговое ожидание</text>
  <rect x="80" y="70" width="220" height="100" rx="12" fill="#1450d1"/>
  <text x="190" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Thread A</text>
  <text x="190" y="140" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">держит Lock1, ждёт Lock2</text>
  <rect x="460" y="70" width="220" height="100" rx="12" fill="#0e2a63"/>
  <text x="570" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Thread B</text>
  <text x="570" y="140" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">держит Lock2, ждёт Lock1</text>
  <path d="M300 100 H450" stroke="#c0392b" stroke-width="2"/>
  <path d="M450 140 H300" stroke="#c0392b" stroke-width="2"/>
  <text x="380" y="220" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" fill="#c0392b">оба ждут навсегда</text>
  <text x="380" y="260" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Лечение: один порядок захвата замков, tryLock, меньше вложенных lock</text>
</svg>
""",
)

w(
    "l05_06_toolkit.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="30" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Инструменты java.util.concurrent</text>
  <rect x="30" y="60" width="160" height="160" rx="12" fill="#1450d1"/>
  <text x="110" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">synchronized</text>
  <text x="110" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">монитор</text>
  <rect x="210" y="60" width="160" height="160" rx="12" fill="#0e2a63"/>
  <text x="290" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Lock /</text>
  <text x="290" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">ReentrantLock</text>
  <text x="290" y="175" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">явные замки</text>
  <rect x="390" y="60" width="160" height="160" rx="12" fill="#2f6fed"/>
  <text x="470" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Atomic*</text>
  <text x="470" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">CAS без lock</text>
  <rect x="570" y="60" width="160" height="160" rx="12" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="650" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#0e2a63">Concurrent</text>
  <text x="650" y="135" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#0e2a63">Collections</text>
  <text x="650" y="165" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">ConcurrentHashMap</text>
  <text x="650" y="185" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">BlockingQueue</text>
  <text x="380" y="260" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Выбирайте самый простой инструмент, который решает задачу</text>
</svg>
""",
)
