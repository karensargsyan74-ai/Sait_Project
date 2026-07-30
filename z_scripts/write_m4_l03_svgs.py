# -*- coding: utf-8 -*-
"""Write M4 L03 SQL Basics SVG diagrams (clean UTF-8)."""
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
    "l03_01_sql_families.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="36" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Семейства команд SQL</text>
  <rect x="30" y="60" width="130" height="160" rx="12" fill="#1450d1"/>
  <text x="95" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#fff">DDL</text>
  <text x="95" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">CREATE</text>
  <text x="95" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">ALTER</text>
  <text x="95" y="170" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">DROP</text>
  <text x="95" y="200" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#fff">схема</text>
  <rect x="175" y="60" width="130" height="160" rx="12" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="240" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#0e2a63">DQL</text>
  <text x="240" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">SELECT</text>
  <text x="240" y="160" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">чтение</text>
  <rect x="320" y="60" width="130" height="160" rx="12" fill="#0e2a63"/>
  <text x="385" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#fff">DML</text>
  <text x="385" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">INSERT</text>
  <text x="385" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">UPDATE</text>
  <text x="385" y="170" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">DELETE</text>
  <text x="385" y="200" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#fff">данные</text>
  <rect x="465" y="60" width="130" height="160" rx="12" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="530" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#0e2a63">DCL</text>
  <text x="530" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">GRANT</text>
  <text x="530" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">REVOKE</text>
  <text x="530" y="180" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">права</text>
  <rect x="610" y="60" width="120" height="160" rx="12" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="670" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#0e2a63">TCL</text>
  <text x="670" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">BEGIN</text>
  <text x="670" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">COMMIT</text>
  <text x="670" y="170" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">ROLLBACK</text>
  <text x="380" y="260" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Один язык — разные задачи: схема, чтение, изменение, доступ, транзакции</text>
</svg>
""",
)

w(
    "l03_02_select_order.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 340" role="img">
  <rect width="760" height="340" fill="#f4f8ff"/>
  <text x="380" y="34" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Порядок выполнения SELECT (логика)</text>
  <rect x="40" y="55" width="100" height="54" rx="10" fill="#1450d1"/>
  <text x="90" y="78" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">1. FROM</text>
  <text x="90" y="96" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">таблицы</text>
  <path d="M145 82 H175" stroke="#2f6fed" stroke-width="2" marker-end="url(#a)"/>
  <rect x="180" y="55" width="100" height="54" rx="10" fill="#1450d1"/>
  <text x="230" y="78" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">2. WHERE</text>
  <text x="230" y="96" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">фильтр строк</text>
  <path d="M285 82 H315" stroke="#2f6fed" stroke-width="2"/>
  <rect x="320" y="55" width="110" height="54" rx="10" fill="#0e2a63"/>
  <text x="375" y="78" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">3. GROUP BY</text>
  <text x="375" y="96" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">группы</text>
  <path d="M435 82 H465" stroke="#2f6fed" stroke-width="2"/>
  <rect x="470" y="55" width="100" height="54" rx="10" fill="#0e2a63"/>
  <text x="520" y="78" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">4. HAVING</text>
  <text x="520" y="96" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">фильтр групп</text>
  <path d="M575 82 H605" stroke="#2f6fed" stroke-width="2"/>
  <rect x="610" y="55" width="110" height="54" rx="10" fill="#1450d1"/>
  <text x="665" y="78" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">5. SELECT</text>
  <text x="665" y="96" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">столбцы</text>
  <path d="M665 115 V145" stroke="#2f6fed" stroke-width="2"/>
  <rect x="280" y="150" width="200" height="54" rx="10" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="380" y="173" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#0e2a63">6. ORDER BY</text>
  <text x="380" y="191" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">сортировка результата</text>
  <path d="M380 210 V240" stroke="#2f6fed" stroke-width="2"/>
  <rect x="280" y="245" width="200" height="54" rx="10" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="380" y="268" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#0e2a63">7. LIMIT / OFFSET</text>
  <text x="380" y="286" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">ограничение строк</text>
  <text x="380" y="325" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">Пишем сверху вниз, СУБД думает в другом порядке — отсюда многие «странности»</text>
</svg>
""",
)

w(
    "l03_03_where_filter.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 280" role="img">
  <rect width="760" height="280" fill="#f4f8ff"/>
  <text x="380" y="34" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">WHERE отбирает строки</text>
  <rect x="40" y="55" width="280" height="180" rx="12" fill="#fff" stroke="#e2e7f0" stroke-width="2"/>
  <text x="180" y="85" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#0e2a63">students (все)</text>
  <text x="80" y="120" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">1 Anna  group 10</text>
  <text x="80" y="145" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">2 Levon group 10</text>
  <text x="80" y="170" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">3 Nare  group 20</text>
  <text x="80" y="195" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">4 Armen group 20</text>
  <path d="M340 145 H400" stroke="#1450d1" stroke-width="3"/>
  <polygon points="400,138 418,145 400,152" fill="#1450d1"/>
  <text x="370" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#1450d1" font-weight="700">WHERE</text>
  <text x="370" y="175" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">group_id = 10</text>
  <rect x="440" y="55" width="280" height="180" rx="12" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="580" y="85" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#0e2a63">результат</text>
  <text x="480" y="130" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">1 Anna  group 10</text>
  <text x="480" y="155" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">2 Levon group 10</text>
  <text x="480" y="195" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">остальные отброшены</text>
</svg>
""",
)

w(
    "l03_04_join_types.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 320" role="img">
  <rect width="760" height="320" fill="#f4f8ff"/>
  <text x="380" y="32" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Типы JOIN (идея множеств)</text>
  <circle cx="130" cy="140" r="55" fill="#1450d1" fill-opacity="0.35" stroke="#1450d1" stroke-width="2"/>
  <circle cx="190" cy="140" r="55" fill="#0e2a63" fill-opacity="0.35" stroke="#0e2a63" stroke-width="2"/>
  <text x="160" y="220" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#0e2a63">INNER</text>
  <text x="160" y="240" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">только пересечение</text>
  <circle cx="380" cy="140" r="55" fill="#1450d1" fill-opacity="0.55" stroke="#1450d1" stroke-width="2"/>
  <circle cx="440" cy="140" r="55" fill="#0e2a63" fill-opacity="0.2" stroke="#0e2a63" stroke-width="2"/>
  <text x="410" y="220" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#0e2a63">LEFT</text>
  <text x="410" y="240" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">все слева + совпадения</text>
  <circle cx="620" cy="140" r="55" fill="#1450d1" fill-opacity="0.2" stroke="#1450d1" stroke-width="2"/>
  <circle cx="680" cy="140" r="55" fill="#0e2a63" fill-opacity="0.55" stroke="#0e2a63" stroke-width="2"/>
  <text x="650" y="220" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#0e2a63">RIGHT</text>
  <text x="650" y="240" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">все справа + совпадения</text>
  <text x="380" y="290" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">FULL OUTER — обе стороны целиком; на практике чаще INNER и LEFT</text>
</svg>
""",
)

w(
    "l03_05_group_by.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="34" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">GROUP BY: строки → группы → агрегаты</text>
  <rect x="40" y="55" width="200" height="200" rx="12" fill="#fff" stroke="#e2e7f0" stroke-width="2"/>
  <text x="140" y="85" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#0e2a63">строки оценок</text>
  <text x="70" y="120" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">course A · 5</text>
  <text x="70" y="145" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">course A · 4</text>
  <text x="70" y="170" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">course B · 3</text>
  <text x="70" y="195" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">course B · 5</text>
  <text x="70" y="220" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">course B · 4</text>
  <path d="M260 155 H310" stroke="#1450d1" stroke-width="3"/>
  <polygon points="310,148 328,155 310,162" fill="#1450d1"/>
  <rect x="340" y="70" width="160" height="70" rx="10" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="420" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#0e2a63">группа A</text>
  <text x="420" y="122" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">5, 4</text>
  <rect x="340" y="160" width="160" height="70" rx="10" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="420" y="190" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#0e2a63">группа B</text>
  <text x="420" y="212" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">3, 5, 4</text>
  <path d="M520 105 H560" stroke="#1450d1" stroke-width="2"/>
  <path d="M520 195 H560" stroke="#1450d1" stroke-width="2"/>
  <rect x="570" y="55" width="160" height="200" rx="12" fill="#0e2a63"/>
  <text x="650" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">AVG(score)</text>
  <text x="650" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" fill="#dbe7ff">A → 4.5</text>
  <text x="650" y="185" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" fill="#dbe7ff">B → 4.0</text>
  <text x="650" y="225" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#fff">одна строка на группу</text>
</svg>
""",
)

w(
    "l03_06_dml_crud.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 280" role="img">
  <rect width="760" height="280" fill="#f4f8ff"/>
  <text x="380" y="36" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">CRUD ↔ SQL (DML / DQL)</text>
  <rect x="40" y="70" width="150" height="140" rx="12" fill="#1450d1"/>
  <text x="115" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="18" font-weight="700" fill="#fff">Create</text>
  <text x="115" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" fill="#dbe7ff">INSERT</text>
  <rect x="215" y="70" width="150" height="140" rx="12" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="290" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="18" font-weight="700" fill="#0e2a63">Read</text>
  <text x="290" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" fill="#4b5768">SELECT</text>
  <rect x="390" y="70" width="150" height="140" rx="12" fill="#0e2a63"/>
  <text x="465" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="18" font-weight="700" fill="#fff">Update</text>
  <text x="465" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" fill="#dbe7ff">UPDATE</text>
  <rect x="565" y="70" width="150" height="140" rx="12" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="640" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="18" font-weight="700" fill="#0e2a63">Delete</text>
  <text x="640" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" fill="#4b5768">DELETE</text>
  <text x="380" y="250" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Без WHERE у UPDATE/DELETE — риск изменить всю таблицу</text>
</svg>
""",
)
