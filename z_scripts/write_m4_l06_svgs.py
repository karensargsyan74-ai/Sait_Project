# -*- coding: utf-8 -*-
"""Write M4 L06 Indexes SVG diagrams (clean UTF-8)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "lessons" / "004 Database" / "RU" / "images"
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
    "l06_01_scan_vs_index.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="32" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Поиск без индекса и с индексом</text>
  <rect x="40" y="55" width="300" height="200" rx="12" fill="#fff" stroke="#c0392b" stroke-width="2"/>
  <text x="190" y="90" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#c0392b">Seq Scan</text>
  <text x="190" y="125" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">просмотр почти</text>
  <text x="190" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">всех строк таблицы</text>
  <text x="70" y="185" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">■ ■ ■ ■ ■ ■ ■ ■</text>
  <text x="70" y="210" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">■ ■ ■ ★ ■ ■ ■ ■</text>
  <text x="190" y="235" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#c0392b">O(N) по объёму</text>
  <rect x="420" y="55" width="300" height="200" rx="12" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="570" y="90" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#1450d1">Index Scan</text>
  <text x="570" y="125" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">по указателю</text>
  <text x="570" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">сразу к нужным</text>
  <text x="480" y="185" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">email → row id</text>
  <text x="480" y="210" font-family="Arial, sans-serif" font-size="12" fill="#1450d1">★ найдено быстро</text>
  <text x="570" y="235" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#1450d1">≈ O(log N)</text>
</svg>
""",
)

w(
    "l06_02_what_index.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 280" role="img">
  <rect width="760" height="280" fill="#f4f8ff"/>
  <text x="380" y="34" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Индекс — отдельная структура «ключ → строки»</text>
  <rect x="60" y="70" width="280" height="150" rx="12" fill="#0e2a63"/>
  <text x="200" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#fff">Таблица students</text>
  <text x="200" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">неупорядоченные</text>
  <text x="200" y="170" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">страницы данных</text>
  <path d="M360 145 H420" stroke="#1450d1" stroke-width="3"/>
  <polygon points="420,138 438,145 420,152" fill="#1450d1"/>
  <rect x="450" y="70" width="250" height="150" rx="12" fill="#1450d1"/>
  <text x="575" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#fff">Индекс по email</text>
  <text x="575" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">отсортированные</text>
  <text x="575" y="170" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">ключи + ссылки</text>
  <text x="380" y="255" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Как оглавление книги: данные не копируют целиком, хранят путь к ним</text>
</svg>
""",
)

w(
    "l06_03_btree.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 320" role="img">
  <rect width="760" height="320" fill="#f4f8ff"/>
  <text x="380" y="30" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">B-Tree (схема идеи)</text>
  <rect x="310" y="50" width="140" height="44" rx="8" fill="#1450d1"/>
  <text x="380" y="78" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">корень: 50</text>
  <path d="M340 94 L200 130" stroke="#0e2a63" stroke-width="2"/>
  <path d="M420 94 L560 130" stroke="#0e2a63" stroke-width="2"/>
  <rect x="120" y="135" width="160" height="44" rx="8" fill="#0e2a63"/>
  <text x="200" y="163" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">&lt; 50</text>
  <rect x="480" y="135" width="160" height="44" rx="8" fill="#0e2a63"/>
  <text x="560" y="163" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">≥ 50</text>
  <path d="M160 179 L100 220" stroke="#2f6fed" stroke-width="2"/>
  <path d="M240 179 L280 220" stroke="#2f6fed" stroke-width="2"/>
  <path d="M520 179 L480 220" stroke="#2f6fed" stroke-width="2"/>
  <path d="M600 179 L660 220" stroke="#2f6fed" stroke-width="2"/>
  <rect x="40" y="225" width="100" height="40" rx="6" fill="#e8f0fe" stroke="#1450d1"/>
  <text x="90" y="250" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">10, 20</text>
  <rect x="230" y="225" width="100" height="40" rx="6" fill="#e8f0fe" stroke="#1450d1"/>
  <text x="280" y="250" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">30, 40</text>
  <rect x="430" y="225" width="100" height="40" rx="6" fill="#e8f0fe" stroke="#1450d1"/>
  <text x="480" y="250" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">50, 60</text>
  <rect x="610" y="225" width="100" height="40" rx="6" fill="#e8f0fe" stroke="#1450d1"/>
  <text x="660" y="250" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">70, 90</text>
  <text x="380" y="295" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Сбалансированное дерево: поиск, диапазон BETWEEN / ORDER BY по ключу</text>
</svg>
""",
)

w(
    "l06_04_composite.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="32" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Составной индекс (a, b, c) — правило левого префикса</text>
  <rect x="80" y="70" width="600" height="50" rx="10" fill="#1450d1"/>
  <text x="180" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">a</text>
  <text x="380" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">b</text>
  <text x="580" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">c</text>
  <rect x="80" y="150" width="180" height="70" rx="10" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="170" y="180" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#1450d1">WHERE a=?</text>
  <text x="170" y="200" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">использует</text>
  <rect x="290" y="150" width="180" height="70" rx="10" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="380" y="180" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#1450d1">a=? AND b=?</text>
  <text x="380" y="200" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">использует</text>
  <rect x="500" y="150" width="180" height="70" rx="10" fill="#fff" stroke="#c0392b" stroke-width="2"/>
  <text x="590" y="180" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#c0392b">только b=?</text>
  <text x="590" y="200" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">обычно нет</text>
  <text x="380" y="260" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Порядок столбцов в индексе должен совпадать с типичными фильтрами</text>
</svg>
""",
)

w(
    "l06_05_tradeoff.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 280" role="img">
  <rect width="760" height="280" fill="#f4f8ff"/>
  <text x="380" y="34" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Индекс ускоряет чтение, замедляет запись</text>
  <rect x="80" y="70" width="250" height="140" rx="12" fill="#1450d1"/>
  <text x="205" y="125" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#fff">SELECT</text>
  <text x="205" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#dbe7ff">часто быстрее</text>
  <rect x="430" y="70" width="250" height="140" rx="12" fill="#0e2a63"/>
  <text x="555" y="115" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#fff">INSERT / UPDATE</text>
  <text x="555" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#fff">DELETE</text>
  <text x="555" y="175" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#dbe7ff">нужно обновлять индекс</text>
  <text x="380" y="250" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Каждый лишний индекс — плата местом на диске и временем записи</text>
</svg>
""",
)

w(
    "l06_06_when.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="32" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Когда индекс уместен</text>
  <rect x="40" y="60" width="330" height="200" rx="12" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="205" y="95" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#1450d1">Да, часто</text>
  <text x="70" y="130" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">• PK / UNIQUE / FK</text>
  <text x="70" y="155" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">• частый WHERE / JOIN</text>
  <text x="70" y="180" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">• высокая селективность</text>
  <text x="70" y="205" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">• большие таблицы</text>
  <text x="70" y="230" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">• ORDER BY по ключу</text>
  <rect x="390" y="60" width="330" height="200" rx="12" fill="#fff" stroke="#c0392b" stroke-width="2"/>
  <text x="555" y="95" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#c0392b">Осторожно / нет</text>
  <text x="420" y="130" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">• крошечные таблицы</text>
  <text x="420" y="155" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">• низкая селективность</text>
  <text x="420" y="180" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">• (status = true у 90%)</text>
  <text x="420" y="205" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">• редкие запросы</text>
  <text x="420" y="230" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">• «индекс на всё»</text>
</svg>
""",
)
