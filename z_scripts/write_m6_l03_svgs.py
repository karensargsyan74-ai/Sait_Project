# -*- coding: utf-8 -*-
"""Write M6 L03 Structural Design Patterns SVG diagrams (clean UTF-8)."""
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
    "l03_01_why.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="28" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Зачем структурные паттерны</text>
  <rect x="40" y="55" width="300" height="180" rx="12" fill="#fff" stroke="#c0392b" stroke-width="2"/>
  <text x="190" y="95" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#c0392b">Жёсткая склейка</text>
  <text x="70" y="135" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">несовместимые API</text>
  <text x="70" y="160" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">раздутые классы</text>
  <text x="70" y="185" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">сложно добавить поведение</text>
  <rect x="420" y="55" width="300" height="180" rx="12" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="570" y="95" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#1450d1">Гибкая структура</text>
  <text x="450" y="135" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">адаптация интерфейсов</text>
  <text x="450" y="160" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">композиция вместо копипаста</text>
  <text x="450" y="185" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">обёртки и фасады</text>
  <text x="380" y="270" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Structural: как собрать классы и объекты в удобные структуры</text>
</svg>
""",
)

w(
    "l03_02_adapter.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="28" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Adapter — переводчик интерфейсов</text>
  <rect x="40" y="90" width="160" height="90" rx="10" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="120" y="140" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#0e2a63">Client</text>
  <path d="M210 135 H250" stroke="#0e2a63" stroke-width="2"/>
  <rect x="260" y="80" width="200" height="110" rx="10" fill="#1450d1"/>
  <text x="360" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Adapter</text>
  <text x="360" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">Target API</text>
  <path d="M470 135 H510" stroke="#0e2a63" stroke-width="2"/>
  <rect x="520" y="90" width="200" height="90" rx="10" fill="#0e2a63"/>
  <text x="620" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Adaptee</text>
  <text x="620" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">чужой API</text>
  <text x="380" y="250" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Клиент вызывает привычный интерфейс; адаптер зовёт сторонний класс</text>
</svg>
""",
)

w(
    "l03_03_decorator.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="28" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Decorator — обёртки поведения</text>
  <rect x="80" y="100" width="120" height="70" rx="10" fill="#0e2a63"/>
  <text x="140" y="140" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">Component</text>
  <path d="M210 135 H250" stroke="#0e2a63" stroke-width="2"/>
  <rect x="260" y="85" width="140" height="100" rx="10" fill="#1450d1"/>
  <text x="330" y="125" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">+ logging</text>
  <text x="330" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">Decorator</text>
  <path d="M410 135 H450" stroke="#0e2a63" stroke-width="2"/>
  <rect x="460" y="85" width="140" height="100" rx="10" fill="#2f6fed"/>
  <text x="530" y="125" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">+ compress</text>
  <text x="530" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">Decorator</text>
  <path d="M610 135 H640" stroke="#0e2a63" stroke-width="2"/>
  <rect x="640" y="100" width="90" height="70" rx="10" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="685" y="140" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" font-weight="700" fill="#0e2a63">Client</text>
  <text x="380" y="240" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Поведение наращивается композицией, без взрыва подклассов</text>
</svg>
""",
)

w(
    "l03_04_facade_proxy.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="28" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Facade и Proxy</text>
  <rect x="40" y="55" width="320" height="180" rx="12" fill="#1450d1"/>
  <text x="200" y="95" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Facade</text>
  <text x="200" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">упростить вход</text>
  <text x="200" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">в подсистему</text>
  <text x="200" y="185" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#fff">один метод → много шагов</text>
  <rect x="400" y="55" width="320" height="180" rx="12" fill="#0e2a63"/>
  <text x="560" y="95" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Proxy</text>
  <text x="560" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">заместитель объекта</text>
  <text x="560" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">доступ / кэш / lazy</text>
  <text x="560" y="185" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#fff">тот же интерфейс</text>
  <text x="380" y="270" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Facade упрощает API; Proxy контролирует доступ к тому же API</text>
</svg>
""",
)

w(
    "l03_05_composite.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="28" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Composite — дерево «часть–целое»</text>
  <rect x="300" y="50" width="160" height="55" rx="10" fill="#1450d1"/>
  <text x="380" y="82" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Folder</text>
  <path d="M380 105 V130" stroke="#0e2a63" stroke-width="2"/>
  <path d="M200 130 H560" stroke="#0e2a63" stroke-width="2"/>
  <path d="M200 130 V150" stroke="#0e2a63" stroke-width="2"/>
  <path d="M380 130 V150" stroke="#0e2a63" stroke-width="2"/>
  <path d="M560 130 V150" stroke="#0e2a63" stroke-width="2"/>
  <rect x="120" y="155" width="160" height="50" rx="8" fill="#0e2a63"/>
  <text x="200" y="185" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">File</text>
  <rect x="300" y="155" width="160" height="50" rx="8" fill="#1450d1"/>
  <text x="380" y="185" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">Folder</text>
  <rect x="480" y="155" width="160" height="50" rx="8" fill="#0e2a63"/>
  <text x="560" y="185" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">File</text>
  <text x="380" y="250" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Клиент одинаково вызывает operation() у листа и у узла</text>
</svg>
""",
)

w(
    "l03_06_bridge_fly.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="28" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Bridge и Flyweight</text>
  <rect x="40" y="55" width="320" height="180" rx="12" fill="#1450d1"/>
  <text x="200" y="95" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Bridge</text>
  <text x="200" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">абстракция</text>
  <text x="200" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">≠ реализация</text>
  <text x="200" y="185" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#fff">две иерархии независимо</text>
  <rect x="400" y="55" width="320" height="180" rx="12" fill="#0e2a63"/>
  <text x="560" y="95" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Flyweight</text>
  <text x="560" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">разделить состояние</text>
  <text x="560" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">shared / unique</text>
  <text x="560" y="185" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#fff">экономия памяти</text>
  <text x="380" y="270" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Bridge — гибкость иерархий; Flyweight — много похожих мелких объектов</text>
</svg>
""",
)
