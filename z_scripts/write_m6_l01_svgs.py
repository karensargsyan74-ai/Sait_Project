# -*- coding: utf-8 -*-
"""Write M6 L01 Introduction to Design Patterns SVG diagrams (clean UTF-8)."""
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
    "l01_01_why.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="28" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Зачем нужны паттерны</text>
  <rect x="40" y="55" width="300" height="180" rx="12" fill="#fff" stroke="#c0392b" stroke-width="2"/>
  <text x="190" y="95" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#c0392b">Без общего языка</text>
  <text x="70" y="135" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">каждый раз «изобретаем»</text>
  <text x="70" y="160" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">долго объясняем идею</text>
  <text x="70" y="185" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">легко повторить ошибки</text>
  <rect x="420" y="55" width="300" height="180" rx="12" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="570" y="95" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#1450d1">С паттернами</text>
  <text x="450" y="135" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">коротко: «тут Strategy»</text>
  <text x="450" y="160" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">известные trade-off</text>
  <text x="450" y="185" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">проще ревью и онбординг</text>
  <text x="380" y="270" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Паттерн — общий словарь решений типовых задач проектирования</text>
</svg>
""",
)

w(
    "l01_02_what.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="28" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Что такое design pattern</text>
  <rect x="80" y="70" width="600" height="140" rx="14" fill="#1450d1"/>
  <text x="380" y="115" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#fff">Именованное решение</text>
  <text x="380" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" fill="#dbe7ff">повторяющейся задачи проектирования</text>
  <text x="380" y="175" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" fill="#dbe7ff">в заданном контексте</text>
  <text x="380" y="250" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Не готовый код «скопируй-вставь», а шаблон мысли и структуры</text>
</svg>
""",
)

w(
    "l01_03_vs.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="28" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Паттерн и соседние понятия</text>
  <rect x="25" y="55" width="165" height="170" rx="10" fill="#1450d1"/>
  <text x="107" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Алгоритм</text>
  <text x="107" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">шаги вычисления</text>
  <text x="107" y="170" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">sort, search</text>
  <rect x="207" y="55" width="165" height="170" rx="10" fill="#0e2a63"/>
  <text x="289" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Идиома</text>
  <text x="289" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">приём языка</text>
  <text x="289" y="170" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">try-with-resources</text>
  <rect x="389" y="55" width="165" height="170" rx="10" fill="#2f6fed"/>
  <text x="471" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Паттерн</text>
  <text x="471" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">структура ООП</text>
  <text x="471" y="170" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">Observer, Factory</text>
  <rect x="571" y="55" width="165" height="170" rx="10" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="653" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#0e2a63">Архитектура</text>
  <text x="653" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">система целиком</text>
  <text x="653" y="170" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">микросервисы</text>
  <text x="380" y="260" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Разный масштаб: от строк кода до границ сервисов</text>
</svg>
""",
)

w(
    "l01_04_categories.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="28" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Три категории GoF</text>
  <rect x="40" y="60" width="210" height="170" rx="12" fill="#1450d1"/>
  <text x="145" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#fff">Creational</text>
  <text x="145" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">как создавать</text>
  <text x="145" y="170" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">объекты</text>
  <text x="145" y="200" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#fff">Factory, Singleton…</text>
  <rect x="275" y="60" width="210" height="170" rx="12" fill="#0e2a63"/>
  <text x="380" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#fff">Structural</text>
  <text x="380" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">как собирать</text>
  <text x="380" y="170" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">структуры</text>
  <text x="380" y="200" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#fff">Adapter, Decorator…</text>
  <rect x="510" y="60" width="210" height="170" rx="12" fill="#2f6fed"/>
  <text x="615" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#fff">Behavioral</text>
  <text x="615" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">как объекты</text>
  <text x="615" y="170" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">взаимодействуют</text>
  <text x="615" y="200" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#fff">Strategy, Observer…</text>
  <text x="380" y="270" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Модуль 6: по одному уроку на каждую категорию</text>
</svg>
""",
)

w(
    "l01_05_anatomy.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="28" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Как читать описание паттерна</text>
  <rect x="50" y="55" width="140" height="90" rx="10" fill="#1450d1"/>
  <text x="120" y="105" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Intent</text>
  <rect x="210" y="55" width="140" height="90" rx="10" fill="#0e2a63"/>
  <text x="280" y="105" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Problem</text>
  <rect x="370" y="55" width="140" height="90" rx="10" fill="#2f6fed"/>
  <text x="440" y="105" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Structure</text>
  <rect x="530" y="55" width="180" height="90" rx="10" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="620" y="105" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#0e2a63">Consequences</text>
  <text x="380" y="185" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">+ Participants, Collaborations, Sample code, Known uses</text>
  <text x="380" y="230" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Сначала понять проблему и цену решения — потом копировать UML</text>
  <text x="380" y="260" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">Плюсы и минусы (consequences) важнее «красивой диаграммы»</text>
</svg>
""",
)

w(
    "l01_06_when.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="28" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Когда применять — и когда нет</text>
  <rect x="40" y="55" width="320" height="180" rx="12" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="200" y="95" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#1450d1">Уместно</text>
  <text x="70" y="135" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">задача повторяется в проекте</text>
  <text x="70" y="160" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">нужна гибкость к изменениям</text>
  <text x="70" y="185" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">команда знает имя паттерна</text>
  <rect x="400" y="55" width="320" height="180" rx="12" fill="#fff" stroke="#c0392b" stroke-width="2"/>
  <text x="560" y="95" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#c0392b">Избыточно</text>
  <text x="430" y="135" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">«паттерн ради паттерна»</text>
  <text x="430" y="160" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">простая задача → сложный слой</text>
  <text x="430" y="185" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">преждевременная абстракция</text>
  <text x="380" y="270" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Паттерн — инструмент ясности, а не доказательство «сеньорности»</text>
</svg>
""",
)
