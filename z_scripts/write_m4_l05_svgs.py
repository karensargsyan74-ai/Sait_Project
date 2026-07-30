# -*- coding: utf-8 -*-
"""Write M4 L05 Transactions SVG diagrams (clean UTF-8)."""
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
    "l05_01_unit_of_work.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="34" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Транзакция = одна логическая единица работы</text>
  <rect x="80" y="60" width="600" height="180" rx="14" fill="#fff" stroke="#1450d1" stroke-width="2" stroke-dasharray="6 4"/>
  <text x="380" y="90" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#1450d1">перевод 100: A → B</text>
  <rect x="120" y="115" width="200" height="70" rx="10" fill="#1450d1"/>
  <text x="220" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">1. Списать у A</text>
  <text x="220" y="168" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">UPDATE … −100</text>
  <path d="M340 150 H400" stroke="#0e2a63" stroke-width="2"/>
  <polygon points="400,143 418,150 400,157" fill="#0e2a63"/>
  <rect x="430" y="115" width="200" height="70" rx="10" fill="#0e2a63"/>
  <text x="530" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">2. Зачислить B</text>
  <text x="530" y="168" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">UPDATE … +100</text>
  <text x="380" y="270" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Либо оба шага успешны, либо ни одного — иначе деньги «исчезают»</text>
</svg>
""",
)

w(
    "l05_02_acid.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="34" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">ACID</text>
  <rect x="30" y="60" width="160" height="170" rx="12" fill="#1450d1"/>
  <text x="110" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="22" font-weight="700" fill="#fff">A</text>
  <text x="110" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Atomicity</text>
  <text x="110" y="175" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">всё или ничего</text>
  <rect x="210" y="60" width="160" height="170" rx="12" fill="#0e2a63"/>
  <text x="290" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="22" font-weight="700" fill="#fff">C</text>
  <text x="290" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Consistency</text>
  <text x="290" y="175" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">правила БД</text>
  <text x="290" y="195" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">соблюдены</text>
  <rect x="390" y="60" width="160" height="170" rx="12" fill="#2f6fed"/>
  <text x="470" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="22" font-weight="700" fill="#fff">I</text>
  <text x="470" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Isolation</text>
  <text x="470" y="175" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">параллельные</text>
  <text x="470" y="195" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">не мешают</text>
  <rect x="570" y="60" width="160" height="170" rx="12" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="650" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="22" font-weight="700" fill="#0e2a63">D</text>
  <text x="650" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#0e2a63">Durability</text>
  <text x="650" y="175" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">после COMMIT</text>
  <text x="650" y="195" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">не теряется</text>
  <text x="380" y="270" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Четыре свойства надёжной транзакции в классических СУБД</text>
</svg>
""",
)

w(
    "l05_03_commit_rollback.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="32" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">COMMIT и ROLLBACK</text>
  <rect x="40" y="55" width="320" height="200" rx="12" fill="#fff" stroke="#1450d1" stroke-width="2"/>
  <text x="200" y="90" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#1450d1">Успех</text>
  <text x="80" y="130" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">BEGIN</text>
  <text x="80" y="155" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">UPDATE A −100</text>
  <text x="80" y="180" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">UPDATE B +100</text>
  <text x="80" y="215" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#1450d1">COMMIT → видно всем</text>
  <rect x="400" y="55" width="320" height="200" rx="12" fill="#fff" stroke="#c0392b" stroke-width="2"/>
  <text x="560" y="90" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#c0392b">Ошибка / отмена</text>
  <text x="440" y="130" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">BEGIN</text>
  <text x="440" y="155" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">UPDATE A −100</text>
  <text x="440" y="180" font-family="Arial, sans-serif" font-size="13" fill="#c0392b">сбой на шаге 2</text>
  <text x="440" y="215" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#c0392b">ROLLBACK → как было</text>
  <text x="380" y="285" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">До COMMIT изменения «черновик» внутри транзакции (с оговорками изоляции)</text>
</svg>
""",
)

w(
    "l05_04_anomalies.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 320" role="img">
  <rect width="760" height="320" fill="#f4f8ff"/>
  <text x="380" y="32" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Аномалии при параллельных транзакциях</text>
  <rect x="30" y="55" width="220" height="200" rx="12" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="140" y="90" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#0e2a63">Dirty read</text>
  <text x="140" y="125" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">прочитали</text>
  <text x="140" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">чужой ещё</text>
  <text x="140" y="165" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">незакоммиченный</text>
  <text x="140" y="185" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">результат</text>
  <rect x="270" y="55" width="220" height="200" rx="12" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="380" y="90" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#0e2a63">Non-repeatable</text>
  <text x="380" y="125" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">два SELECT</text>
  <text x="380" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">одной строки —</text>
  <text x="380" y="165" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">разные значения</text>
  <text x="380" y="185" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">(кто-то успел UPDATE)</text>
  <rect x="510" y="55" width="220" height="200" rx="12" fill="#0e2a63"/>
  <text x="620" y="90" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Phantom</text>
  <text x="620" y="125" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">повторный SELECT</text>
  <text x="620" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">по условию —</text>
  <text x="620" y="165" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">появились новые</text>
  <text x="620" y="185" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">строки (INSERT)</text>
  <text x="380" y="290" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Уровни изоляции ограничивают, какие из этих эффектов допустимы</text>
</svg>
""",
)

w(
    "l05_05_isolation.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 320" role="img">
  <rect width="760" height="320" fill="#f4f8ff"/>
  <text x="380" y="32" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Уровни изоляции (от слабого к строгому)</text>
  <rect x="80" y="55" width="600" height="44" rx="8" fill="#e8f0fe" stroke="#2f6fed"/>
  <text x="100" y="82" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#0e2a63">READ UNCOMMITTED</text>
  <text x="520" y="82" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">грязные чтения возможны</text>
  <rect x="80" y="110" width="600" height="44" rx="8" fill="#dbe7ff" stroke="#1450d1"/>
  <text x="100" y="137" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#0e2a63">READ COMMITTED</text>
  <text x="480" y="137" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">часто default (PG, Oracle…)</text>
  <rect x="80" y="165" width="600" height="44" rx="8" fill="#2f6fed"/>
  <text x="100" y="192" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">REPEATABLE READ</text>
  <text x="500" y="192" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">снимок / повтор строк</text>
  <rect x="80" y="220" width="600" height="44" rx="8" fill="#0e2a63"/>
  <text x="100" y="247" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">SERIALIZABLE</text>
  <text x="480" y="247" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">как по очереди</text>
  <text x="380" y="295" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">Строже = безопаснее семантика, но больше блокировок / отказов / цена</text>
</svg>
""",
)

w(
    "l05_06_java_tx.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="32" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Транзакция в приложении (JDBC)</text>
  <rect x="50" y="60" width="140" height="70" rx="10" fill="#1450d1"/>
  <text x="120" y="90" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">setAutoCommit</text>
  <text x="120" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">(false)</text>
  <path d="M200 95 H240" stroke="#0e2a63" stroke-width="2"/>
  <rect x="245" y="60" width="140" height="70" rx="10" fill="#0e2a63"/>
  <text x="315" y="90" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">SQL…</text>
  <text x="315" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">несколько</text>
  <path d="M395 95 H435" stroke="#0e2a63" stroke-width="2"/>
  <rect x="440" y="50" width="130" height="90" rx="10" fill="#fff" stroke="#1450d1" stroke-width="2"/>
  <text x="505" y="85" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#1450d1">commit()</text>
  <text x="505" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">успех</text>
  <path d="M380 145 V175" stroke="#c0392b" stroke-width="2"/>
  <rect x="310" y="180" width="140" height="60" rx="10" fill="#fff" stroke="#c0392b" stroke-width="2"/>
  <text x="380" y="215" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#c0392b">rollback()</text>
  <rect x="600" y="60" width="120" height="70" rx="10" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="660" y="90" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#0e2a63">@Transactional</text>
  <text x="660" y="112" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">Spring</text>
  <text x="380" y="275" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Одна бизнес-операция → одна транзакция на соединении (или через фреймворк)</text>
</svg>
""",
)
