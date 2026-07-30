# -*- coding: utf-8 -*-
"""Write M5 L07 Concurrency Control SVG diagrams (clean UTF-8)."""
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
    "l07_01_pes_opt.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="30" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Пессимистичный vs оптимистичный контроль</text>
  <rect x="40" y="60" width="320" height="170" rx="12" fill="#1450d1"/>
  <text x="200" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#fff">Pessimistic</text>
  <text x="200" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">сначала lock</text>
  <text x="200" y="170" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">потом работа</text>
  <text x="200" y="200" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#fff">мало конфликтов? дорого</text>
  <rect x="400" y="60" width="320" height="170" rx="12" fill="#0e2a63"/>
  <text x="560" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#fff">Optimistic</text>
  <text x="560" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">работа без lock</text>
  <text x="560" y="170" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">проверка версии / CAS</text>
  <text x="560" y="200" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#fff">конфликт → retry</text>
  <text x="380" y="270" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Выбор зависит от частоты конфликтов, не от «моды»</text>
</svg>
""",
)

w(
    "l07_02_starvation.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="30" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Starvation: поток почти никогда не получает ресурс</text>
  <rect x="80" y="70" width="160" height="70" rx="10" fill="#1450d1"/>
  <text x="160" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">T-high</text>
  <rect x="280" y="70" width="160" height="70" rx="10" fill="#1450d1"/>
  <text x="360" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">T-high</text>
  <rect x="480" y="70" width="160" height="70" rx="10" fill="#1450d1"/>
  <text x="560" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">T-high</text>
  <rect x="280" y="170" width="200" height="70" rx="10" fill="#fff" stroke="#c0392b" stroke-width="2"/>
  <text x="380" y="200" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#c0392b">T-low ждёт…</text>
  <text x="380" y="220" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">ресурс всё время у других</text>
  <text x="380" y="275" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Fair lock / ограничение приоритетов / квоты помогают</text>
</svg>
""",
)

w(
    "l07_03_livelock.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="30" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Livelock: все «вежливо» уступают — прогресса нет</text>
  <rect x="80" y="80" width="240" height="120" rx="12" fill="#1450d1"/>
  <text x="200" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Thread A</text>
  <text x="200" y="160" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">отпустил → ждёт B</text>
  <rect x="440" y="80" width="240" height="120" rx="12" fill="#0e2a63"/>
  <text x="560" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Thread B</text>
  <text x="560" y="160" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">отпустил → ждёт A</text>
  <path d="M330 140 H430" stroke="#c0392b" stroke-width="2"/>
  <path d="M430 160 H330" stroke="#c0392b" stroke-width="2"/>
  <text x="380" y="250" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#c0392b">CPU крутится, полезной работы нет</text>
  <text x="380" y="275" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">Лечение: случайный backoff, лимит retry, смена стратегии</text>
</svg>
""",
)

w(
    "l07_04_latch_barrier.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="28" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Координация: Latch и Barrier</text>
  <rect x="40" y="55" width="320" height="180" rx="12" fill="#1450d1"/>
  <text x="200" y="95" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">CountDownLatch</text>
  <text x="200" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">N событий → открыть</text>
  <text x="200" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">одноразовый старт/финиш</text>
  <text x="200" y="190" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#fff">«старт гонки» / «все готовы»</text>
  <rect x="400" y="55" width="320" height="180" rx="12" fill="#0e2a63"/>
  <text x="560" y="95" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">CyclicBarrier</text>
  <text x="560" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">N потоков встречаются</text>
  <text x="560" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">можно повторять циклы</text>
  <text x="560" y="190" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#fff">фазы параллельного алгоритма</text>
  <text x="380" y="270" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Phaser — более гибкие фазы; Semaphore — лимит одновременного доступа</text>
</svg>
""",
)

w(
    "l07_05_semaphore.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 280" role="img">
  <rect width="760" height="280" fill="#f4f8ff"/>
  <text x="380" y="30" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Semaphore: ограничение числа разрешений</text>
  <rect x="250" y="55" width="260" height="50" rx="10" fill="#0e2a63"/>
  <text x="380" y="85" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">permits = 2</text>
  <rect x="40" y="140" width="140" height="70" rx="10" fill="#1450d1"/>
  <text x="110" y="180" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">T1 внутри</text>
  <rect x="200" y="140" width="140" height="70" rx="10" fill="#1450d1"/>
  <text x="270" y="180" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">T2 внутри</text>
  <rect x="420" y="140" width="140" height="70" rx="10" fill="#e8f0fe" stroke="#c0392b" stroke-width="2"/>
  <text x="490" y="170" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#c0392b">T3 ждёт</text>
  <text x="490" y="190" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">acquire()</text>
  <rect x="580" y="140" width="140" height="70" rx="10" fill="#e8f0fe" stroke="#c0392b" stroke-width="2"/>
  <text x="650" y="170" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#c0392b">T4 ждёт</text>
  <text x="650" y="190" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">acquire()</text>
  <text x="380" y="250" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Типично: лимит соединений к БД, rate limit, пул ресурсов</text>
</svg>
""",
)

w(
    "l07_06_strategies.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="28" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Стратегии concurrency control</text>
  <rect x="25" y="55" width="170" height="170" rx="12" fill="#1450d1"/>
  <text x="110" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Изоляция</text>
  <text x="110" y="140" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">меньше общего</text>
  <text x="110" y="160" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">mutable state</text>
  <rect x="210" y="55" width="170" height="170" rx="12" fill="#0e2a63"/>
  <text x="295" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Иммута-</text>
  <text x="295" y="135" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">бельность</text>
  <text x="295" y="165" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">копия вместо</text>
  <text x="295" y="185" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">записи in-place</text>
  <rect x="395" y="55" width="170" height="170" rx="12" fill="#2f6fed"/>
  <text x="480" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Координация</text>
  <text x="480" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">lock / latch /</text>
  <text x="480" y="165" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">queue</text>
  <rect x="580" y="55" width="155" height="170" rx="12" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="657" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#0e2a63">Ограничение</text>
  <text x="657" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">семафор,</text>
  <text x="657" y="165" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">пул, квоты</text>
  <text x="380" y="270" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Лучший контроль — тот, которому не нужен сложный замок</text>
</svg>
""",
)
