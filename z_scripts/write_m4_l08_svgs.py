# -*- coding: utf-8 -*-
"""Write M4 L08 NoSQL Databases SVG diagrams (clean UTF-8)."""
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
    "l08_01_why_nosql.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="32" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Зачем появился NoSQL</text>
  <rect x="40" y="60" width="200" height="170" rx="12" fill="#1450d1"/>
  <text x="140" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Масштаб</text>
  <text x="140" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">миллионы</text>
  <text x="140" y="165" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">записей / RPS</text>
  <rect x="280" y="60" width="200" height="170" rx="12" fill="#0e2a63"/>
  <text x="380" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Гибкая</text>
  <text x="380" y="135" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">схема</text>
  <text x="380" y="170" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">документы,</text>
  <text x="380" y="190" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">разные поля</text>
  <rect x="520" y="60" width="200" height="170" rx="12" fill="#2f6fed"/>
  <text x="620" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Другая</text>
  <text x="620" y="135" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">модель</text>
  <text x="620" y="170" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">граф, кэш,</text>
  <text x="620" y="190" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">широкие строки</text>
  <text x="380" y="270" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">NoSQL ≠ «вместо SQL всегда» — это другие компромиссы под другие задачи</text>
</svg>
""",
)

w(
    "l08_02_four_types.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="32" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Четыре семейства NoSQL</text>
  <rect x="25" y="55" width="165" height="180" rx="12" fill="#1450d1"/>
  <text x="107" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Document</text>
  <text x="107" y="135" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">MongoDB</text>
  <text x="107" y="160" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">JSON/BSON</text>
  <text x="107" y="190" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#fff">документы</text>
  <rect x="205" y="55" width="165" height="180" rx="12" fill="#0e2a63"/>
  <text x="287" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Key-Value</text>
  <text x="287" y="135" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">Redis</text>
  <text x="287" y="160" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">DynamoDB*</text>
  <text x="287" y="190" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#fff">ключ → значение</text>
  <rect x="385" y="55" width="165" height="180" rx="12" fill="#2f6fed"/>
  <text x="467" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Wide-column</text>
  <text x="467" y="135" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">Cassandra</text>
  <text x="467" y="160" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">HBase</text>
  <text x="467" y="190" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#fff">широкие строки</text>
  <rect x="565" y="55" width="165" height="180" rx="12" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="647" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#0e2a63">Graph</text>
  <text x="647" y="135" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">Neo4j</text>
  <text x="647" y="160" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">узлы + рёбра</text>
  <text x="647" y="190" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#0e2a63">связи first-class</text>
  <text x="380" y="270" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">* DynamoDB ближе к key-value / document; границы семейств условны</text>
</svg>
""",
)

w(
    "l08_03_document.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 320" role="img">
  <rect width="760" height="320" fill="#f4f8ff"/>
  <text x="380" y="30" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Документная модель (пример)</text>
  <rect x="120" y="50" width="520" height="230" rx="12" fill="#0e2a63"/>
  <text x="160" y="90" font-family="Consolas, monospace" font-size="14" fill="#dbe7ff">{</text>
  <text x="180" y="120" font-family="Consolas, monospace" font-size="13" fill="#fff">"_id": "s1",</text>
  <text x="180" y="145" font-family="Consolas, monospace" font-size="13" fill="#fff">"name": "Anna",</text>
  <text x="180" y="170" font-family="Consolas, monospace" font-size="13" fill="#fff">"email": "a@ex.com",</text>
  <text x="180" y="195" font-family="Consolas, monospace" font-size="13" fill="#fff">"courses": [</text>
  <text x="200" y="220" font-family="Consolas, monospace" font-size="13" fill="#dbe7ff">{ "title": "SQL", "grade": 5 },</text>
  <text x="200" y="245" font-family="Consolas, monospace" font-size="13" fill="#dbe7ff">{ "title": "OOP", "grade": 4 }</text>
  <text x="180" y="268" font-family="Consolas, monospace" font-size="13" fill="#fff">]</text>
  <text x="380" y="305" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">Вложенность вместо JOIN: удобно читать «как в API», сложнее для произвольных связей</text>
</svg>
""",
)

w(
    "l08_04_keyvalue.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 280" role="img">
  <rect width="760" height="280" fill="#f4f8ff"/>
  <text x="380" y="32" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Key-Value: быстрый доступ по ключу</text>
  <rect x="80" y="70" width="250" height="140" rx="12" fill="#1450d1"/>
  <text x="205" y="125" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#fff">session:42</text>
  <text x="205" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">ключ</text>
  <path d="M350 140 H420" stroke="#0e2a63" stroke-width="3"/>
  <polygon points="420,133 438,140 420,147" fill="#0e2a63"/>
  <rect x="450" y="70" width="250" height="140" rx="12" fill="#0e2a63"/>
  <text x="575" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">{ userId: 7,</text>
  <text x="575" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">  roles: […] }</text>
  <text x="575" y="180" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">значение (BLOB/JSON)</text>
  <text x="380" y="250" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Идеально для кэша, сессий, счётчиков; слабее для сложных запросов «по полям»</text>
</svg>
""",
)

w(
    "l08_05_cap.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 320" role="img">
  <rect width="760" height="320" fill="#f4f8ff"/>
  <text x="380" y="30" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">CAP (упрощённо): при разделении сети — выбор</text>
  <polygon points="380,55 160,250 600,250" fill="none" stroke="#1450d1" stroke-width="2"/>
  <circle cx="380" cy="70" r="28" fill="#1450d1"/>
  <text x="380" y="76" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#fff">C</text>
  <text x="380" y="115" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">Consistency</text>
  <circle cx="175" cy="245" r="28" fill="#0e2a63"/>
  <text x="175" y="251" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#fff">A</text>
  <text x="175" y="295" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">Availability</text>
  <circle cx="585" cy="245" r="28" fill="#2f6fed"/>
  <text x="585" y="251" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#fff">P</text>
  <text x="585" y="295" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">Partition tolerance</text>
  <text x="380" y="195" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">В распределённой системе при разрыве сети</text>
  <text x="380" y="215" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">нельзя одновременно гарантировать все три идеала</text>
</svg>
""",
)

w(
    "l08_06_when.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="30" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Когда что выбирать (эвристика)</text>
  <rect x="30" y="50" width="340" height="210" rx="12" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="200" y="85" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#1450d1">Реляционная СУБД</text>
  <text x="55" y="120" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">• сложные связи и отчёты</text>
  <text x="55" y="145" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">• строгие транзакции ACID</text>
  <text x="55" y="170" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">• единая правда + FK</text>
  <text x="55" y="195" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">• ad-hoc SQL аналитика</text>
  <text x="55" y="225" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">• зрелые инструменты</text>
  <rect x="390" y="50" width="340" height="210" rx="12" fill="#0e2a63"/>
  <text x="560" y="85" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">NoSQL / спецхранилище</text>
  <text x="415" y="120" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">• документ ≈ ответ API</text>
  <text x="415" y="145" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">• кэш / сессии / очереди</text>
  <text x="415" y="170" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">• огромный write scale</text>
  <text x="415" y="195" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">• графовые обходы</text>
  <text x="415" y="225" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">• гибкая эволюция схемы</text>
</svg>
""",
)
