# -*- coding: utf-8 -*-
"""Write M4 L04 Data Modeling SVG diagrams (clean UTF-8)."""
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
    "l04_01_levels.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 280" role="img">
  <rect width="760" height="280" fill="#f4f8ff"/>
  <text x="380" y="34" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Уровни моделирования данных</text>
  <rect x="40" y="60" width="200" height="150" rx="12" fill="#1450d1"/>
  <text x="140" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#fff">Концептуальный</text>
  <text x="140" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">сущности</text>
  <text x="140" y="165" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">смысл предметной</text>
  <text x="140" y="185" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">области</text>
  <path d="M250 135 H290" stroke="#2f6fed" stroke-width="3"/>
  <polygon points="290,128 308,135 290,142" fill="#2f6fed"/>
  <rect x="320" y="60" width="200" height="150" rx="12" fill="#0e2a63"/>
  <text x="420" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#fff">Логический</text>
  <text x="420" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">таблицы, ключи</text>
  <text x="420" y="165" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">нормализация</text>
  <text x="420" y="185" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">связи FK</text>
  <path d="M530 135 H570" stroke="#2f6fed" stroke-width="3"/>
  <polygon points="570,128 588,135 570,142" fill="#2f6fed"/>
  <rect x="600" y="60" width="120" height="150" rx="12" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="660" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#0e2a63">Физический</text>
  <text x="660" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">типы СУБД</text>
  <text x="660" y="165" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">индексы</text>
  <text x="660" y="185" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">партиции</text>
  <text x="380" y="250" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Сначала смысл → потом схема → потом оптимизация под конкретную СУБД</text>
</svg>
""",
)

w(
    "l04_02_er.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="32" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">ER: сущности и связи (фрагмент)</text>
  <rect x="40" y="70" width="160" height="140" rx="10" fill="#fff" stroke="#1450d1" stroke-width="2"/>
  <rect x="40" y="70" width="160" height="36" fill="#1450d1"/>
  <text x="120" y="94" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Student</text>
  <text x="60" y="130" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">student_id (PK)</text>
  <text x="60" y="155" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">name</text>
  <text x="60" y="180" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">email</text>
  <text x="230" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#1450d1">N</text>
  <line x1="210" y1="140" x2="310" y2="140" stroke="#0e2a63" stroke-width="2"/>
  <text x="260" y="125" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">учится в</text>
  <text x="300" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#1450d1">1</text>
  <rect x="320" y="70" width="160" height="140" rx="10" fill="#fff" stroke="#1450d1" stroke-width="2"/>
  <rect x="320" y="70" width="160" height="36" fill="#0e2a63"/>
  <text x="400" y="94" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Group</text>
  <text x="340" y="130" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">group_id (PK)</text>
  <text x="340" y="155" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">title</text>
  <text x="340" y="180" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">year</text>
  <text x="510" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#1450d1">M</text>
  <line x1="490" y1="140" x2="560" y2="140" stroke="#0e2a63" stroke-width="2"/>
  <text x="525" y="125" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">запись</text>
  <text x="555" y="165" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">N</text>
  <rect x="570" y="70" width="160" height="140" rx="10" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <rect x="570" y="70" width="160" height="36" fill="#2f6fed"/>
  <text x="650" y="94" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Course</text>
  <text x="590" y="130" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">course_id (PK)</text>
  <text x="590" y="155" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">title</text>
  <text x="590" y="180" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">credits</text>
  <text x="380" y="260" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Student–Group: 1:N · Student–Course: M:N (нужна таблица-связка)</text>
</svg>
""",
)

w(
    "l04_03_anomalies.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 320" role="img">
  <rect width="760" height="320" fill="#f4f8ff"/>
  <text x="380" y="32" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#0e2a63">Одна «широкая» таблица → аномалии</text>
  <rect x="40" y="50" width="680" height="40" fill="#1450d1"/>
  <text x="100" y="75" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">name</text>
  <text x="250" y="75" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">group</text>
  <text x="420" y="75" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">course</text>
  <text x="600" y="75" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">teacher_phone</text>
  <rect x="40" y="90" width="680" height="32" fill="#fff" stroke="#e2e7f0"/>
  <text x="100" y="111" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">Anna</text>
  <text x="250" y="111" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">Java-101</text>
  <text x="420" y="111" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">SQL</text>
  <text x="600" y="111" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">111-22</text>
  <rect x="40" y="122" width="680" height="32" fill="#e8f0fe" stroke="#e2e7f0"/>
  <text x="100" y="143" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">Anna</text>
  <text x="250" y="143" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">Java-101</text>
  <text x="420" y="143" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">OOP</text>
  <text x="600" y="143" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">111-22</text>
  <rect x="40" y="180" width="210" height="100" rx="10" fill="#fff" stroke="#c0392b" stroke-width="2"/>
  <text x="145" y="215" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#c0392b">Update</text>
  <text x="145" y="240" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">телефон в 2 местах</text>
  <text x="145" y="258" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">легко забыть одну</text>
  <rect x="275" y="180" width="210" height="100" rx="10" fill="#fff" stroke="#c0392b" stroke-width="2"/>
  <text x="380" y="215" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#c0392b">Insert</text>
  <text x="380" y="240" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">курс без студента?</text>
  <text x="380" y="258" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">некуда писать</text>
  <rect x="510" y="180" width="210" height="100" rx="10" fill="#fff" stroke="#c0392b" stroke-width="2"/>
  <text x="615" y="215" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#c0392b">Delete</text>
  <text x="615" y="240" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">удалили последнего</text>
  <text x="615" y="258" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">— потеряли курс</text>
</svg>
""",
)

w(
    "l04_04_normalization.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 320" role="img">
  <rect width="760" height="320" fill="#f4f8ff"/>
  <text x="380" y="32" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Нормализация: путь к «одной правде»</text>
  <rect x="40" y="55" width="200" height="200" rx="12" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="140" y="90" text-anchor="middle" font-family="Arial, sans-serif" font-size="18" font-weight="700" fill="#1450d1">1NF</text>
  <text x="140" y="125" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">атомарные</text>
  <text x="140" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">значения ячеек</text>
  <text x="140" y="175" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">нет списков</text>
  <text x="140" y="195" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">в одной ячейке</text>
  <path d="M250 155 H280" stroke="#1450d1" stroke-width="3"/>
  <polygon points="280,148 298,155 280,162" fill="#1450d1"/>
  <rect x="310" y="55" width="200" height="200" rx="12" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="410" y="90" text-anchor="middle" font-family="Arial, sans-serif" font-size="18" font-weight="700" fill="#1450d1">2NF</text>
  <text x="410" y="125" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">нет частичной</text>
  <text x="410" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">зависимости от</text>
  <text x="410" y="165" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">части составного</text>
  <text x="410" y="185" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">ключа</text>
  <path d="M520 155 H550" stroke="#1450d1" stroke-width="3"/>
  <polygon points="550,148 568,155 550,162" fill="#1450d1"/>
  <rect x="580" y="55" width="140" height="200" rx="12" fill="#0e2a63"/>
  <text x="650" y="90" text-anchor="middle" font-family="Arial, sans-serif" font-size="18" font-weight="700" fill="#fff">3NF</text>
  <text x="650" y="125" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">нет транзитивных</text>
  <text x="650" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">зависимостей</text>
  <text x="650" y="165" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">неключевых</text>
  <text x="650" y="185" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">атрибутов</text>
  <text x="380" y="290" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">На практике до 3NF — рабочий стандарт большинства OLTP-схем</text>
</svg>
""",
)

w(
    "l04_05_junction.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="32" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">M:N → таблица-связка (junction)</text>
  <rect x="40" y="80" width="180" height="120" rx="10" fill="#1450d1"/>
  <text x="130" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#fff">students</text>
  <text x="130" y="160" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">student_id PK</text>
  <path d="M230 140 H290" stroke="#0e2a63" stroke-width="2"/>
  <rect x="290" y="60" width="180" height="160" rx="10" fill="#fff" stroke="#1450d1" stroke-width="2"/>
  <rect x="290" y="60" width="180" height="36" fill="#0e2a63"/>
  <text x="380" y="84" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">enrollments</text>
  <text x="310" y="120" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">student_id FK</text>
  <text x="310" y="145" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">course_id FK</text>
  <text x="310" y="170" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">enrolled_at</text>
  <text x="310" y="195" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">PK(student, course)</text>
  <path d="M470 140 H530" stroke="#0e2a63" stroke-width="2"/>
  <rect x="540" y="80" width="180" height="120" rx="10" fill="#2f6fed"/>
  <text x="630" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#fff">courses</text>
  <text x="630" y="160" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">course_id PK</text>
  <text x="380" y="265" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Атрибуты связи (дата записи, оценка) живут в связке, не в students/courses</text>
</svg>
""",
)

w(
    "l04_06_process.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="32" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Процесс проектирования (практика)</text>
  <rect x="30" y="70" width="120" height="90" rx="10" fill="#1450d1"/>
  <text x="90" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">1. Требования</text>
  <text x="90" y="135" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">сценарии</text>
  <path d="M155 115 H185" stroke="#2f6fed" stroke-width="2"/>
  <rect x="190" y="70" width="120" height="90" rx="10" fill="#1450d1"/>
  <text x="250" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">2. Сущности</text>
  <text x="250" y="135" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">ER-черновик</text>
  <path d="M315 115 H345" stroke="#2f6fed" stroke-width="2"/>
  <rect x="350" y="70" width="120" height="90" rx="10" fill="#0e2a63"/>
  <text x="410" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">3. Ключи</text>
  <text x="410" y="135" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">PK / FK / 3NF</text>
  <path d="M475 115 H505" stroke="#2f6fed" stroke-width="2"/>
  <rect x="510" y="70" width="110" height="90" rx="10" fill="#0e2a63"/>
  <text x="565" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">4. DDL</text>
  <text x="565" y="135" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">миграции</text>
  <path d="M625 115 H655" stroke="#2f6fed" stroke-width="2"/>
  <rect x="660" y="70" width="70" height="90" rx="10" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="695" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#0e2a63">5.</text>
  <text x="695" y="135" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">проверка</text>
  <text x="380" y="210" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Проверка: типовые запросы приложения + правила целостности + эволюция схемы</text>
  <text x="380" y="250" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">Модель итеративна: новые use case часто требуют уточнения сущностей</text>
</svg>
""",
)
