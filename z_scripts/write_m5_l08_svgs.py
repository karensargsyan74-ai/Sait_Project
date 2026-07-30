# -*- coding: utf-8 -*-
"""Write M5 L08 Thread Pools SVG diagrams (clean UTF-8)."""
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
    "l08_01_why_pool.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="30" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">new Thread на каждый раз vs пул</text>
  <rect x="40" y="55" width="300" height="180" rx="12" fill="#fff" stroke="#c0392b" stroke-width="2"/>
  <text x="190" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#c0392b">Без пула</text>
  <text x="70" y="140" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">задача → новый поток</text>
  <text x="70" y="165" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">тысячи потоков</text>
  <text x="70" y="190" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">память + context switch</text>
  <rect x="420" y="55" width="300" height="180" rx="12" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="570" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#1450d1">С пулом</text>
  <text x="450" y="140" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">задача → очередь</text>
  <text x="450" y="165" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">N рабочих потоков</text>
  <text x="450" y="190" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">контроль нагрузки</text>
  <text x="380" y="270" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Пул ограничивает параллелизм и переиспользует потоки</text>
</svg>
""",
)

w(
    "l08_02_architecture.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="28" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Архитектура ThreadPoolExecutor</text>
  <rect x="40" y="70" width="140" height="120" rx="12" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="110" y="125" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#0e2a63">submit()</text>
  <path d="M190 130 H240" stroke="#0e2a63" stroke-width="2"/>
  <rect x="250" y="70" width="200" height="120" rx="12" fill="#1450d1"/>
  <text x="350" y="115" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Очередь задач</text>
  <text x="350" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">BlockingQueue</text>
  <path d="M460 130 H510" stroke="#0e2a63" stroke-width="2"/>
  <rect x="520" y="55" width="200" height="150" rx="12" fill="#0e2a63"/>
  <text x="620" y="95" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Workers</text>
  <text x="620" y="125" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">core … max</text>
  <text x="620" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">берут задачи</text>
  <text x="620" y="175" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#fff">и исполняют</text>
  <text x="380" y="260" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Если очередь полна и потоков max — rejection policy</text>
</svg>
""",
)

w(
    "l08_03_factory.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="28" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Фабрики Executors (обзор)</text>
  <rect x="20" y="55" width="170" height="170" rx="10" fill="#1450d1"/>
  <text x="105" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">fixed</text>
  <text x="105" y="140" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">N потоков</text>
  <text x="105" y="165" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">очередь без</text>
  <text x="105" y="185" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">лимита*</text>
  <rect x="205" y="55" width="170" height="170" rx="10" fill="#0e2a63"/>
  <text x="290" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">cached</text>
  <text x="290" y="140" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">растёт при</text>
  <text x="290" y="160" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">нагрузке</text>
  <text x="290" y="185" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">осторожно</text>
  <rect x="390" y="55" width="170" height="170" rx="10" fill="#2f6fed"/>
  <text x="475" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">single</text>
  <text x="475" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">1 поток</text>
  <text x="475" y="165" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">порядок задач</text>
  <rect x="575" y="55" width="165" height="170" rx="10" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="657" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#0e2a63">scheduled</text>
  <text x="657" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">delay /</text>
  <text x="657" y="165" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">periodic</text>
  <text x="380" y="260" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">* unbounded queue у fixed — риск OOM; в проде часто свой ThreadPoolExecutor</text>
</svg>
""",
)

w(
    "l08_04_rejection.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="28" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Когда пул переполнен: rejection</text>
  <rect x="40" y="60" width="160" height="140" rx="10" fill="#1450d1"/>
  <text x="120" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">AbortPolicy</text>
  <text x="120" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">исключение</text>
  <rect x="215" y="60" width="160" height="140" rx="10" fill="#0e2a63"/>
  <text x="295" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">CallerRuns</text>
  <text x="295" y="140" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">выполнит</text>
  <text x="295" y="160" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">caller</text>
  <rect x="390" y="60" width="160" height="140" rx="10" fill="#2f6fed"/>
  <text x="470" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">Discard</text>
  <text x="470" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">молча drop</text>
  <rect x="565" y="60" width="160" height="140" rx="10" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="645" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#0e2a63">Discard</text>
  <text x="645" y="135" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#0e2a63">Oldest</text>
  <text x="645" y="165" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">вытеснить</text>
  <text x="380" y="250" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Политика отказа — часть контракта сервиса при перегрузке</text>
</svg>
""",
)

w(
    "l08_05_sizing.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="28" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Размер пула: CPU-bound vs I/O-bound</text>
  <rect x="50" y="60" width="300" height="160" rx="12" fill="#1450d1"/>
  <text x="200" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">CPU-bound</text>
  <text x="200" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">≈ число ядер</text>
  <text x="200" y="170" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">(иногда N+1)</text>
  <rect x="410" y="60" width="300" height="160" rx="12" fill="#0e2a63"/>
  <text x="560" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">I/O-bound</text>
  <text x="560" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">больше ядер:</text>
  <text x="560" y="170" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">потоки часто ждут</text>
  <text x="380" y="260" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Формула — ориентир; финал — по метрикам latency/CPU/очереди</text>
</svg>
""",
)

w(
    "l08_06_shutdown.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="28" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Остановка пула</text>
  <rect x="40" y="70" width="200" height="100" rx="12" fill="#1450d1"/>
  <text x="140" y="115" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">shutdown()</text>
  <text x="140" y="140" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">новые задачи нет</text>
  <path d="M250 120 H300" stroke="#0e2a63" stroke-width="2"/>
  <rect x="310" y="70" width="200" height="100" rx="12" fill="#0e2a63"/>
  <text x="410" y="115" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">awaitTermination</text>
  <text x="410" y="140" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">ждём доделки</text>
  <path d="M520 120 H570" stroke="#0e2a63" stroke-width="2"/>
  <rect x="580" y="70" width="140" height="100" rx="12" fill="#fff" stroke="#c0392b" stroke-width="2"/>
  <text x="650" y="115" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#c0392b">shutdownNow</text>
  <text x="650" y="140" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">interrupt</text>
  <text x="380" y="220" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Graceful stop: shutdown → await → при необходимости shutdownNow</text>
  <text x="380" y="255" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">Задачи должны корректно реагировать на interrupt</text>
</svg>
""",
)
