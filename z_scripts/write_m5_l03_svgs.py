# -*- coding: utf-8 -*-
"""Write M5 L03 Introduction to Multithreading SVG diagrams (clean UTF-8)."""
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
    "l03_01_why.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="32" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Зачем многопоточность</text>
  <rect x="30" y="60" width="220" height="170" rx="12" fill="#1450d1"/>
  <text x="140" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Отзывчивость</text>
  <text x="140" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">UI / сервер не</text>
  <text x="140" y="175" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">«замирает» на I/O</text>
  <rect x="270" y="60" width="220" height="170" rx="12" fill="#0e2a63"/>
  <text x="380" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Пропускная</text>
  <text x="380" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">способность</text>
  <text x="380" y="180" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">много запросов</text>
  <text x="380" y="200" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">одновременно</text>
  <rect x="510" y="60" width="220" height="170" rx="12" fill="#2f6fed"/>
  <text x="620" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Ядра CPU</text>
  <text x="620" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">параллельный</text>
  <text x="620" y="175" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">счёт на multi-core</text>
  <text x="380" y="270" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Три разные цели — не всегда нужны все сразу</text>
</svg>
""",
)

w(
    "l03_02_sequential.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 280" role="img">
  <rect width="760" height="280" fill="#f4f8ff"/>
  <text x="380" y="30" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Один поток: задачи строго по очереди</text>
  <rect x="40" y="70" width="150" height="60" rx="10" fill="#1450d1"/>
  <text x="115" y="105" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Запрос 1</text>
  <path d="M200 100 H240" stroke="#0e2a63" stroke-width="2"/>
  <rect x="245" y="70" width="150" height="60" rx="10" fill="#1450d1"/>
  <text x="320" y="105" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Запрос 2</text>
  <path d="M405 100 H445" stroke="#0e2a63" stroke-width="2"/>
  <rect x="450" y="70" width="150" height="60" rx="10" fill="#1450d1"/>
  <text x="525" y="105" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Запрос 3</text>
  <text x="380" y="180" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Пока ждём БД по запросу 1 — запросы 2 и 3 стоят</text>
  <text x="380" y="220" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#c0392b">Просто, но плохо масштабируется под нагрузку</text>
</svg>
""",
)

w(
    "l03_03_concurrent.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="28" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Несколько потоков: задачи пересекаются во времени</text>
  <text x="40" y="70" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">T1</text>
  <rect x="70" y="50" width="200" height="36" rx="6" fill="#1450d1"/>
  <text x="170" y="73" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">запрос 1 (CPU)</text>
  <rect x="280" y="50" width="180" height="36" rx="6" fill="#e8f0fe" stroke="#1450d1"/>
  <text x="370" y="73" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">ждёт БД</text>
  <rect x="470" y="50" width="140" height="36" rx="6" fill="#1450d1"/>
  <text x="540" y="73" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">ответ</text>
  <text x="40" y="130" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">T2</text>
  <rect x="100" y="110" width="220" height="36" rx="6" fill="#0e2a63"/>
  <text x="210" y="133" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">запрос 2 параллельно</text>
  <text x="40" y="190" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">T3</text>
  <rect x="160" y="170" width="200" height="36" rx="6" fill="#2f6fed"/>
  <text x="260" y="193" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">запрос 3</text>
  <text x="380" y="250" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Пока T1 ждёт I/O, T2 и T3 могут работать — выше утилизация</text>
  <text x="380" y="280" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">На нескольких ядрах куски CPU могут идти по-настоящему параллельно</text>
</svg>
""",
)

w(
    "l03_04_java_start.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="30" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Старт потока в Java (идея)</text>
  <rect x="50" y="60" width="200" height="160" rx="12" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="150" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#0e2a63">1. Задача</text>
  <text x="150" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">Runnable /</text>
  <text x="150" y="170" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">лямбда</text>
  <path d="M260 140 H310" stroke="#0e2a63" stroke-width="2"/>
  <rect x="320" y="60" width="200" height="160" rx="12" fill="#1450d1"/>
  <text x="420" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">2. Thread</text>
  <text x="420" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">объект + start()</text>
  <path d="M530 140 H580" stroke="#0e2a63" stroke-width="2"/>
  <rect x="590" y="60" width="130" height="160" rx="12" fill="#0e2a63"/>
  <text x="655" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">3. ОС</text>
  <text x="655" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">планирует</text>
  <text x="380" y="260" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">run() — просто метод; start() — просит JVM/ОС запустить поток</text>
</svg>
""",
)

w(
    "l03_05_dangers.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="30" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Цена многопоточности: три ловушки</text>
  <rect x="30" y="55" width="220" height="180" rx="12" fill="#fff" stroke="#c0392b" stroke-width="2"/>
  <text x="140" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#c0392b">Race</text>
  <text x="140" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">гонки при записи</text>
  <text x="140" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">в общие данные</text>
  <rect x="270" y="55" width="220" height="180" rx="12" fill="#fff" stroke="#c0392b" stroke-width="2"/>
  <text x="380" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#c0392b">Visibility</text>
  <text x="380" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">один поток не</text>
  <text x="380" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">видит запись</text>
  <text x="380" y="180" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">другого вовремя</text>
  <rect x="510" y="55" width="220" height="180" rx="12" fill="#fff" stroke="#c0392b" stroke-width="2"/>
  <text x="620" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#c0392b">Deadlock</text>
  <text x="620" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">взаимное ожидание</text>
  <text x="620" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">замков / ресурсов</text>
  <text x="380" y="270" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Синхронизация и аккуратное проектирование — следующие уроки модуля</text>
</svg>
""",
)

w(
    "l03_06_when.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="30" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Когда потоки уместны — и когда нет</text>
  <rect x="40" y="55" width="320" height="200" rx="12" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="200" y="95" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#1450d1">Да</text>
  <text x="70" y="135" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">• много независимых задач</text>
  <text x="70" y="160" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">• ожидание сети / диска</text>
  <text x="70" y="185" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">• параллельный CPU-счёт</text>
  <text x="70" y="210" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">• фоновые job'ы сервера</text>
  <rect x="400" y="55" width="320" height="200" rx="12" fill="#fff" stroke="#c0392b" stroke-width="2"/>
  <text x="560" y="95" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#c0392b">Осторожно / нет</text>
  <text x="430" y="135" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">• крошечная задача</text>
  <text x="430" y="160" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">• сильная связанность данных</text>
  <text x="430" y="185" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">• «поток на каждый клик»</text>
  <text x="430" y="210" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">• без измерения выгоды</text>
</svg>
""",
)
