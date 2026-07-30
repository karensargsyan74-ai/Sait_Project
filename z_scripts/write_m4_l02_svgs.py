# -*- coding: utf-8 -*-
"""Write M4 L02 Relational DB SVG diagrams (clean UTF-8)."""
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
    "l02_01_relation.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 260" role="img">
  <rect width="760" height="260" fill="#f4f8ff"/>
  <text x="380" y="36" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Отношение (таблица) students</text>
  <rect x="80" y="55" width="600" height="40" fill="#1450d1"/>
  <text x="160" y="80" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">student_id</text>
  <text x="320" y="80" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">name</text>
  <text x="460" y="80" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">group_id</text>
  <text x="600" y="80" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">email</text>
  <rect x="80" y="95" width="600" height="36" fill="#fff" stroke="#e2e7f0"/>
  <text x="160" y="118" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">1</text>
  <text x="320" y="118" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">Anna</text>
  <text x="460" y="118" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">10</text>
  <text x="600" y="118" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">a@ex.com</text>
  <rect x="80" y="131" width="600" height="36" fill="#e8f0fe" stroke="#e2e7f0"/>
  <text x="160" y="154" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">2</text>
  <text x="320" y="154" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">Levon</text>
  <text x="460" y="154" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">10</text>
  <text x="600" y="154" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">l@ex.com</text>
  <text x="380" y="210" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">кортеж = строка · атрибут = столбец · домен = допустимые значения</text>
</svg>
""",
)

w(
    "l02_02_keys.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="36" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Ключи в таблице students</text>
  <rect x="60" y="60" width="640" height="50" fill="#1450d1"/>
  <text x="140" y="90" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">student_id (PK)</text>
  <text x="340" y="90" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">email (UNIQUE)</text>
  <text x="540" y="90" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">group_id (FK)</text>
  <rect x="60" y="130" width="200" height="120" rx="12" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="160" y="175" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#0e2a63">Primary Key</text>
  <text x="160" y="205" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">уникально</text>
  <text x="160" y="225" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">идентифицирует строку</text>
  <rect x="280" y="130" width="200" height="120" rx="12" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="380" y="175" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#0e2a63">Candidate / Unique</text>
  <text x="380" y="205" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">тоже уникален</text>
  <text x="380" y="225" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">но не выбран как PK</text>
  <rect x="500" y="130" width="200" height="120" rx="12" fill="#0e2a63"/>
  <text x="600" y="175" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Foreign Key</text>
  <text x="600" y="205" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">ссылка на PK</text>
  <text x="600" y="225" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">другой таблицы</text>
</svg>
""",
)

w(
    "l02_03_fk_link.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 320" role="img">
  <rect width="760" height="320" fill="#f4f8ff"/>
  <text x="200" y="36" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#0e2a63">groups</text>
  <text x="560" y="36" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#0e2a63">students</text>
  <rect x="60" y="55" width="280" height="40" fill="#1450d1"/>
  <text x="130" y="80" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#fff" font-weight="700">group_id (PK)</text>
  <text x="260" y="80" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#fff" font-weight="700">title</text>
  <rect x="60" y="95" width="280" height="36" fill="#fff" stroke="#e2e7f0"/>
  <text x="130" y="118" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">10</text>
  <text x="260" y="118" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">Java-101</text>
  <rect x="60" y="131" width="280" height="36" fill="#e8f0fe" stroke="#e2e7f0"/>
  <text x="130" y="154" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">20</text>
  <text x="260" y="154" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">SQL-201</text>
  <rect x="420" y="55" width="280" height="40" fill="#1450d1"/>
  <text x="490" y="80" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#fff" font-weight="700">student_id</text>
  <text x="580" y="80" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#fff" font-weight="700">name</text>
  <text x="660" y="80" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#fff" font-weight="700">group_id (FK)</text>
  <rect x="420" y="95" width="280" height="36" fill="#fff" stroke="#e2e7f0"/>
  <text x="490" y="118" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">1</text>
  <text x="580" y="118" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">Anna</text>
  <text x="660" y="118" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#1450d1" font-weight="700">10</text>
  <rect x="420" y="131" width="280" height="36" fill="#e8f0fe" stroke="#e2e7f0"/>
  <text x="490" y="154" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">2</text>
  <text x="580" y="154" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">Levon</text>
  <text x="660" y="154" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#1450d1" font-weight="700">10</text>
  <defs><marker id="fk" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#1450d1"/></marker></defs>
  <path d="M420 118 C380 118, 380 118, 340 118" fill="none" stroke="#1450d1" stroke-width="2" marker-end="url(#fk)"/>
  <text x="380" y="210" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">FK group_id ссылается на PK groups.group_id — без копирования названия группы в каждую строку</text>
  <text x="380" y="240" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Связь: многие студенты → одна группа (N:1)</text>
</svg>
""",
)

w(
    "l02_04_cardinalities.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 280" role="img">
  <rect width="760" height="280" fill="#f4f8ff"/>
  <text x="130" y="40" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#0e2a63">1 : 1</text>
  <text x="380" y="40" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#0e2a63">1 : N</text>
  <text x="630" y="40" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#0e2a63">M : N</text>
  <rect x="50" y="70" width="100" height="50" rx="8" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="100" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">Person</text>
  <rect x="50" y="160" width="100" height="50" rx="8" fill="#1450d1"/>
  <text x="100" y="190" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#fff">Passport</text>
  <line x1="100" y1="120" x2="100" y2="160" stroke="#4b5768" stroke-width="2"/>
  <text x="100" y="240" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">один паспорт</text>
  <rect x="300" y="70" width="100" height="50" rx="8" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="350" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">Group</text>
  <rect x="280" y="160" width="60" height="40" rx="6" fill="#1450d1"/>
  <text x="310" y="185" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#fff">S1</text>
  <rect x="350" y="160" width="60" height="40" rx="6" fill="#1450d1"/>
  <text x="380" y="185" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#fff">S2</text>
  <rect x="420" y="160" width="60" height="40" rx="6" fill="#1450d1"/>
  <text x="450" y="185" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#fff">S3</text>
  <line x1="350" y1="120" x2="310" y2="160" stroke="#4b5768" stroke-width="2"/>
  <line x1="350" y1="120" x2="380" y2="160" stroke="#4b5768" stroke-width="2"/>
  <line x1="350" y1="120" x2="450" y2="160" stroke="#4b5768" stroke-width="2"/>
  <text x="380" y="240" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">много студентов</text>
  <rect x="560" y="70" width="70" height="40" rx="6" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="595" y="95" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#0e2a63">Student</text>
  <rect x="650" y="70" width="70" height="40" rx="6" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="685" y="95" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#0e2a63">Student</text>
  <rect x="580" y="150" width="120" height="50" rx="8" fill="#0e2a63"/>
  <text x="640" y="180" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#fff">Course</text>
  <line x1="595" y1="110" x2="620" y2="150" stroke="#4b5768" stroke-width="2"/>
  <line x1="685" y1="110" x2="660" y2="150" stroke="#4b5768" stroke-width="2"/>
  <text x="640" y="240" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">нужна таблица-связка</text>
</svg>
""",
)

w(
    "l02_05_integrity.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 260" role="img">
  <rect width="760" height="260" fill="#f4f8ff"/>
  <rect x="40" y="50" width="210" height="160" rx="14" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="145" y="95" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#0e2a63">Entity</text>
  <text x="145" y="125" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">строка существует</text>
  <text x="145" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">PK не NULL</text>
  <text x="145" y="175" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">PK уникален</text>
  <rect x="275" y="50" width="210" height="160" rx="14" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="380" y="95" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#0e2a63">Referential</text>
  <text x="380" y="125" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">FK указывает</text>
  <text x="380" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">на существующий PK</text>
  <text x="380" y="175" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">или NULL (если можно)</text>
  <rect x="510" y="50" width="210" height="160" rx="14" fill="#1450d1"/>
  <text x="615" y="95" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#fff">Domain</text>
  <text x="615" y="125" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">типы и CHECK</text>
  <text x="615" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">age &gt;= 0</text>
  <text x="615" y="175" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">email UNIQUE</text>
</svg>
""",
)

w(
    "l02_06_join_idea.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 240" role="img">
  <rect width="760" height="240" fill="#f4f8ff"/>
  <rect x="40" y="70" width="180" height="100" rx="12" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="130" y="115" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#0e2a63">students</text>
  <text x="130" y="140" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">+ groups</text>
  <text x="280" y="125" text-anchor="middle" font-family="Arial, sans-serif" font-size="28" font-weight="700" fill="#1450d1">JOIN</text>
  <rect x="360" y="70" width="360" height="100" rx="12" fill="#1450d1"/>
  <text x="540" y="115" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">результат: имя + группа</text>
  <text x="540" y="140" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">Anna | Java-101</text>
  <text x="380" y="210" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Связь по ключу даёт комбинированный ответ без дублирования справочника</text>
</svg>
""",
)

print("M4 L02 diagrams done")
