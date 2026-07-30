# -*- coding: utf-8 -*-
"""Write M4 L07 Views and Stored Procedures SVG diagrams (clean UTF-8)."""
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
    "l07_01_view_idea.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="32" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Представление (VIEW) = сохранённый SELECT</text>
  <rect x="40" y="70" width="200" height="140" rx="12" fill="#0e2a63"/>
  <text x="140" y="125" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Таблицы</text>
  <text x="140" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">students, groups…</text>
  <path d="M250 140 H310" stroke="#1450d1" stroke-width="3"/>
  <polygon points="310,133 328,140 310,147" fill="#1450d1"/>
  <rect x="340" y="70" width="200" height="140" rx="12" fill="#1450d1"/>
  <text x="440" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">VIEW</text>
  <text x="440" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">имя + запрос</text>
  <text x="440" y="175" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">(обычно без копии</text>
  <text x="440" y="195" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">данных)</text>
  <path d="M550 140 H610" stroke="#1450d1" stroke-width="3"/>
  <polygon points="610,133 628,140 610,147" fill="#1450d1"/>
  <rect x="640" y="95" width="90" height="90" rx="12" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="685" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#0e2a63">SELECT</text>
  <text x="380" y="260" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Клиент читает VIEW как таблицу; СУБД подставляет определение запроса</text>
</svg>
""",
)

w(
    "l07_02_view_uses.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 280" role="img">
  <rect width="760" height="280" fill="#f4f8ff"/>
  <text x="380" y="34" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Зачем нужны представления</text>
  <rect x="30" y="60" width="160" height="150" rx="12" fill="#1450d1"/>
  <text x="110" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Упростить</text>
  <text x="110" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">сложные JOIN</text>
  <rect x="210" y="60" width="160" height="150" rx="12" fill="#0e2a63"/>
  <text x="290" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Безопасность</text>
  <text x="290" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">скрыть столбцы</text>
  <rect x="390" y="60" width="160" height="150" rx="12" fill="#2f6fed"/>
  <text x="470" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Стабильный</text>
  <text x="470" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">API</text>
  <text x="470" y="175" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">для отчётов</text>
  <rect x="570" y="60" width="160" height="150" rx="12" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="650" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#0e2a63">Совместимость</text>
  <text x="650" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">старый клиент</text>
  <text x="380" y="250" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">VIEW — именованный контракт чтения над реальной схемой</text>
</svg>
""",
)

w(
    "l07_03_materialized.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 280" role="img">
  <rect width="760" height="280" fill="#f4f8ff"/>
  <text x="380" y="32" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Обычный VIEW vs MATERIALIZED VIEW</text>
  <rect x="50" y="60" width="300" height="160" rx="12" fill="#fff" stroke="#1450d1" stroke-width="2"/>
  <text x="200" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#1450d1">VIEW</text>
  <text x="200" y="135" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">данные не хранит</text>
  <text x="200" y="160" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">каждый раз — запрос</text>
  <text x="200" y="185" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">всегда «свежий»</text>
  <rect x="410" y="60" width="300" height="160" rx="12" fill="#0e2a63"/>
  <text x="560" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">MATERIALIZED</text>
  <text x="560" y="135" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">снимок на диске</text>
  <text x="560" y="160" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">быстрое чтение</text>
  <text x="560" y="185" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">нужен REFRESH</text>
  <text x="380" y="255" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Материализация — компромисс свежести и скорости (отчёты, витрины)</text>
</svg>
""",
)

w(
    "l07_04_procedure.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="32" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Хранимая процедура: логика рядом с данными</text>
  <rect x="60" y="70" width="180" height="160" rx="12" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="150" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#0e2a63">Приложение</text>
  <text x="150" y="160" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">CALL transfer(…)</text>
  <path d="M250 150 H320" stroke="#0e2a63" stroke-width="2"/>
  <polygon points="320,143 338,150 320,157" fill="#0e2a63"/>
  <rect x="350" y="55" width="350" height="190" rx="14" fill="#1450d1"/>
  <text x="525" y="95" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">СУБД</text>
  <text x="525" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#dbe7ff">проверка баланса</text>
  <text x="525" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#dbe7ff">UPDATE A / UPDATE B</text>
  <text x="525" y="180" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#dbe7ff">логирование</text>
  <text x="525" y="210" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#fff">одна процедура — много шагов</text>
  <text x="380" y="275" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Меньше round-trip по сети, зато логика привязана к диалекту СУБД</text>
</svg>
""",
)

w(
    "l07_05_proc_vs_func.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 280" role="img">
  <rect width="760" height="280" fill="#f4f8ff"/>
  <text x="380" y="32" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Процедура и функция (типичное различие)</text>
  <rect x="50" y="60" width="300" height="160" rx="12" fill="#1450d1"/>
  <text x="200" y="105" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#fff">PROCEDURE</text>
  <text x="200" y="140" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">действие / сценарий</text>
  <text x="200" y="165" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">CALL / EXECUTE</text>
  <text x="200" y="190" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">часто меняет данные</text>
  <rect x="410" y="60" width="300" height="160" rx="12" fill="#0e2a63"/>
  <text x="560" y="105" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#fff">FUNCTION</text>
  <text x="560" y="140" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">вычисление значения</text>
  <text x="560" y="165" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">в SELECT / выражениях</text>
  <text x="560" y="190" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">часто «чистая»</text>
  <text x="380" y="255" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">Границы размыты по диалектам — смотрите документацию вашей СУБД</text>
</svg>
""",
)

w(
    "l07_06_where_logic.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="32" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Где держать бизнес-логику</text>
  <rect x="40" y="60" width="320" height="190" rx="12" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="200" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#1450d1">В приложении (Java)</text>
  <text x="70" y="140" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">+ тесты, CI, рефакторинг</text>
  <text x="70" y="165" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">+ переносимость между СУБД</text>
  <text x="70" y="190" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">− больше round-trip</text>
  <rect x="400" y="60" width="320" height="190" rx="12" fill="#0e2a63"/>
  <text x="560" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">В СУБД (proc/view)</text>
  <text x="430" y="140" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">+ близко к данным</text>
  <text x="430" y="165" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">+ единые правила для клиентов</text>
  <text x="430" y="190" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">− диалект, сложный деплой</text>
  <text x="380" y="280" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Частый баланс: VIEW/ограничения в БД, оркестрация сценариев — в сервисе</text>
</svg>
""",
)
