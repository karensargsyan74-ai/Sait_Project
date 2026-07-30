# -*- coding: utf-8 -*-
"""Write M6 L04 Behavioral Design Patterns SVG diagrams (clean UTF-8)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "lessons" / "006 Design Patterns" / "RU" / "images"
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
    "l04_01_why.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="28" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Зачем поведенческие паттерны</text>
  <rect x="40" y="55" width="300" height="180" rx="12" fill="#fff" stroke="#c0392b" stroke-width="2"/>
  <text x="190" y="95" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#c0392b">Жёсткое поведение</text>
  <text x="70" y="135" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">if/switch на все случаи</text>
  <text x="70" y="160" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">сильная связанность</text>
  <text x="70" y="185" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">сложно менять алгоритм</text>
  <rect x="420" y="55" width="300" height="180" rx="12" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="570" y="95" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#1450d1">Гибкое взаимодействие</text>
  <text x="450" y="135" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">сменные стратегии</text>
  <text x="450" y="160" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">события и команды</text>
  <text x="450" y="185" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">распределение ролей</text>
  <text x="380" y="270" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Behavioral: как объекты общаются и распределяют обязанности</text>
</svg>
""",
)

w(
    "l04_02_strategy.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="28" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Strategy — сменный алгоритм</text>
  <rect x="60" y="80" width="200" height="110" rx="10" fill="#1450d1"/>
  <text x="160" y="125" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Context</text>
  <text x="160" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">держит Strategy</text>
  <path d="M270 135 H320" stroke="#0e2a63" stroke-width="2"/>
  <rect x="330" y="55" width="160" height="70" rx="8" fill="#0e2a63"/>
  <text x="410" y="95" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">Strategy A</text>
  <rect x="330" y="140" width="160" height="70" rx="8" fill="#2f6fed"/>
  <text x="410" y="180" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">Strategy B</text>
  <rect x="520" y="95" width="180" height="70" rx="8" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="610" y="135" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#0e2a63">Strategy C…</text>
  <text x="380" y="260" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Алгоритм вынесен в объект; контекст не раздувается if/else</text>
</svg>
""",
)

w(
    "l04_03_observer.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="28" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Observer — подписка на события</text>
  <rect x="280" y="55" width="200" height="80" rx="10" fill="#1450d1"/>
  <text x="380" y="90" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Subject</text>
  <text x="380" y="115" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">notify()</text>
  <path d="M380 135 V160" stroke="#0e2a63" stroke-width="2"/>
  <path d="M150 160 H610" stroke="#0e2a63" stroke-width="2"/>
  <path d="M150 160 V180" stroke="#0e2a63" stroke-width="2"/>
  <path d="M380 160 V180" stroke="#0e2a63" stroke-width="2"/>
  <path d="M610 160 V180" stroke="#0e2a63" stroke-width="2"/>
  <rect x="70" y="185" width="160" height="55" rx="8" fill="#0e2a63"/>
  <text x="150" y="217" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">Observer 1</text>
  <rect x="300" y="185" width="160" height="55" rx="8" fill="#0e2a63"/>
  <text x="380" y="217" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">Observer 2</text>
  <rect x="530" y="185" width="160" height="55" rx="8" fill="#0e2a63"/>
  <text x="610" y="217" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">Observer 3</text>
  <text x="380" y="275" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Один источник события — много независимых слушателей</text>
</svg>
""",
)

w(
    "l04_04_command.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="28" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Command — действие как объект</text>
  <rect x="40" y="90" width="140" height="80" rx="10" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="110" y="135" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#0e2a63">Invoker</text>
  <path d="M190 130 H230" stroke="#0e2a63" stroke-width="2"/>
  <rect x="240" y="80" width="180" height="100" rx="10" fill="#1450d1"/>
  <text x="330" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Command</text>
  <text x="330" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">execute / undo</text>
  <path d="M430 130 H470" stroke="#0e2a63" stroke-width="2"/>
  <rect x="480" y="90" width="220" height="80" rx="10" fill="#0e2a63"/>
  <text x="590" y="135" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Receiver</text>
  <text x="380" y="240" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Запрос инкапсулирован: очередь, лог, undo, макросы</text>
</svg>
""",
)

w(
    "l04_05_template_state.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="28" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Template Method и State</text>
  <rect x="40" y="55" width="320" height="180" rx="12" fill="#1450d1"/>
  <text x="200" y="95" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Template Method</text>
  <text x="200" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">скелет алгоритма</text>
  <text x="200" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">в базовом классе</text>
  <text x="200" y="185" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#fff">шаги — в подклассах</text>
  <rect x="400" y="55" width="320" height="180" rx="12" fill="#0e2a63"/>
  <text x="560" y="95" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">State</text>
  <text x="560" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">поведение зависит</text>
  <text x="560" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">от текущего состояния</text>
  <text x="560" y="185" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#fff">без гигантского switch</text>
  <text x="380" y="270" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Оба уменьшают ветвления; отличаются «каркас шагов» vs «смена режимов»</text>
</svg>
""",
)

w(
    "l04_06_others.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="28" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Другие behavioral (обзор)</text>
  <rect x="30" y="60" width="160" height="140" rx="10" fill="#1450d1"/>
  <text x="110" y="115" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Chain of</text>
  <text x="110" y="140" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Responsibility</text>
  <rect x="210" y="60" width="160" height="140" rx="10" fill="#0e2a63"/>
  <text x="290" y="125" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Iterator</text>
  <rect x="390" y="60" width="160" height="140" rx="10" fill="#2f6fed"/>
  <text x="470" y="125" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Mediator</text>
  <rect x="570" y="60" width="160" height="140" rx="10" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="650" y="115" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#0e2a63">Visitor /</text>
  <text x="650" y="140" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#0e2a63">Memento</text>
  <text x="380" y="250" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Цепочки обработчиков, обход коллекций, хаб общения, снимок состояния</text>
</svg>
""",
)
