# -*- coding: utf-8 -*-
"""Write M5 L04 Thread Management SVG diagrams (clean UTF-8)."""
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
    "l04_01_lifecycle.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 340" role="img">
  <rect width="760" height="340" fill="#f4f8ff"/>
  <text x="380" y="30" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Жизненный цикл Thread (Java)</text>
  <rect x="40" y="70" width="110" height="50" rx="10" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="95" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#0e2a63">NEW</text>
  <path d="M155 95 H195" stroke="#0e2a63" stroke-width="2"/>
  <text x="175" y="85" text-anchor="middle" font-family="Arial, sans-serif" font-size="10" fill="#4b5768">start()</text>
  <rect x="200" y="70" width="130" height="50" rx="10" fill="#1450d1"/>
  <text x="265" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">RUNNABLE</text>
  <rect x="200" y="180" width="130" height="50" rx="10" fill="#2f6fed"/>
  <text x="265" y="210" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">BLOCKED</text>
  <rect x="380" y="180" width="130" height="50" rx="10" fill="#2f6fed"/>
  <text x="445" y="210" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">WAITING</text>
  <rect x="560" y="180" width="150" height="50" rx="10" fill="#0e2a63"/>
  <text x="635" y="210" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" font-weight="700" fill="#fff">TIMED_WAITING</text>
  <rect x="560" y="70" width="150" height="50" rx="10" fill="#fff" stroke="#c0392b" stroke-width="2"/>
  <text x="635" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#c0392b">TERMINATED</text>
  <path d="M330 95 H550" stroke="#0e2a63" stroke-width="2"/>
  <text x="440" y="85" text-anchor="middle" font-family="Arial, sans-serif" font-size="10" fill="#4b5768">run() ended</text>
  <path d="M265 120 V180" stroke="#2f6fed" stroke-width="2"/>
  <path d="M265 230 H380 V180" stroke="#2f6fed" stroke-width="2" fill="none"/>
  <path d="M445 180 V120 H265" stroke="#2f6fed" stroke-width="2" fill="none"/>
  <path d="M635 180 V120" stroke="#2f6fed" stroke-width="2"/>
  <text x="380" y="280" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">NEW → RUNNABLE ↔ WAITING/BLOCKED/TIMED_WAITING → TERMINATED</text>
  <text x="380" y="310" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">sleep/join → TIMED_WAITING; wait() → WAITING; монитор → BLOCKED</text>
</svg>
""",
)

w(
    "l04_02_interrupt.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="32" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Прерывание потока (interrupt)</text>
  <rect x="60" y="70" width="220" height="140" rx="12" fill="#1450d1"/>
  <text x="170" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Управляющий</text>
  <text x="170" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">t.interrupt()</text>
  <path d="M290 140 H370" stroke="#c0392b" stroke-width="3"/>
  <polygon points="370,133 388,140 370,147" fill="#c0392b"/>
  <text x="330" y="125" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#c0392b">флаг</text>
  <rect x="400" y="70" width="300" height="140" rx="12" fill="#0e2a63"/>
  <text x="550" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Рабочий поток</text>
  <text x="550" y="140" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">isInterrupted()</text>
  <text x="550" y="160" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">или InterruptedException</text>
  <text x="550" y="185" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#fff">корректно завершается</text>
  <text x="380" y="270" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">interrupt — кооперативная отмена, не принудительный kill</text>
</svg>
""",
)

w(
    "l04_03_daemon.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="32" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">User threads и daemon threads</text>
  <rect x="60" y="70" width="280" height="150" rx="12" fill="#1450d1"/>
  <text x="200" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#fff">User threads</text>
  <text x="200" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">держат JVM живой</text>
  <text x="200" y="175" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">main, workers</text>
  <rect x="420" y="70" width="280" height="150" rx="12" fill="#0e2a63"/>
  <text x="560" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#fff">Daemon threads</text>
  <text x="560" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">не держат JVM</text>
  <text x="560" y="175" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">GC, фоновый мониторинг</text>
  <text x="380" y="260" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">JVM завершается, когда не осталось живых user-потоков</text>
</svg>
""",
)

w(
    "l04_04_join.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="32" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">join(): дождаться завершения другого потока</text>
  <rect x="60" y="70" width="200" height="50" rx="10" fill="#1450d1"/>
  <text x="160" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">main: start workers</text>
  <path d="M160 125 V155" stroke="#0e2a63" stroke-width="2"/>
  <rect x="40" y="160" width="110" height="50" rx="8" fill="#0e2a63"/>
  <text x="95" y="190" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">worker-1</text>
  <rect x="170" y="160" width="110" height="50" rx="8" fill="#0e2a63"/>
  <text x="225" y="190" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">worker-2</text>
  <path d="M95 210 V240 H380" stroke="#2f6fed" stroke-width="2" fill="none"/>
  <path d="M225 210 V240" stroke="#2f6fed" stroke-width="2"/>
  <rect x="400" y="160" width="280" height="90" rx="12" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="540" y="195" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#0e2a63">main: t1.join(); t2.join()</text>
  <text x="540" y="225" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">ждёт, пока оба закончат</text>
  <text x="380" y="280" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">join связывает потоки без busy-wait</text>
</svg>
""",
)

w(
    "l04_05_interrupt_loop.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 320" role="img">
  <rect width="760" height="320" fill="#f4f8ff"/>
  <text x="380" y="30" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Цикл с проверкой interrupt</text>
  <rect x="200" y="55" width="360" height="50" rx="10" fill="#1450d1"/>
  <text x="380" y="85" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">while (!isInterrupted())</text>
  <path d="M380 105 V130" stroke="#0e2a63" stroke-width="2"/>
  <rect x="200" y="130" width="360" height="50" rx="10" fill="#0e2a63"/>
  <text x="380" y="160" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">сделать порцию работы</text>
  <path d="M380 180 V205" stroke="#0e2a63" stroke-width="2"/>
  <rect x="200" y="205" width="360" height="50" rx="10" fill="#2f6fed"/>
  <text x="380" y="235" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">sleep / wait → ловит InterruptedException</text>
  <path d="M180 160 H120 V80 H380" stroke="#c0392b" stroke-width="2" fill="none"/>
  <text x="100" y="130" font-family="Arial, sans-serif" font-size="11" fill="#c0392b">interrupt</text>
  <text x="380" y="295" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">Кооперативная отмена: проверяйте флаг и не глотайте InterruptedException</text>
</svg>
""",
)

w(
    "l04_06_uncaught.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 280" role="img">
  <rect width="760" height="280" fill="#f4f8ff"/>
  <text x="380" y="32" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">UncaughtExceptionHandler</text>
  <rect x="60" y="70" width="280" height="140" rx="12" fill="#1450d1"/>
  <text x="200" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Рабочий поток</text>
  <text x="200" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">throw RuntimeException</text>
  <path d="M350 140 H420" stroke="#c0392b" stroke-width="3"/>
  <polygon points="420,133 438,140 420,147" fill="#c0392b"/>
  <rect x="450" y="70" width="250" height="140" rx="12" fill="#0e2a63"/>
  <text x="575" y="115" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">UncaughtException</text>
  <text x="575" y="140" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Handler</text>
  <text x="575" y="170" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">лог / метрика / алерт</text>
  <text x="380" y="250" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Без handler исключение в потоке часто просто «проглатывается» логами по умолчанию</text>
</svg>
""",
)
