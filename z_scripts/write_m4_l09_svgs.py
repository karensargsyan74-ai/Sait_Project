# -*- coding: utf-8 -*-
"""Write M4 L09 DBMS SVG diagrams (clean UTF-8)."""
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
    "l09_01_dbms_layers.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 320" role="img">
  <rect width="760" height="320" fill="#f4f8ff"/>
  <text x="380" y="30" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">СУБД: слои (упрощённо)</text>
  <rect x="100" y="50" width="560" height="45" rx="8" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="380" y="78" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#0e2a63">Клиенты: JDBC, psql, приложения</text>
  <rect x="100" y="110" width="560" height="45" rx="8" fill="#1450d1"/>
  <text x="380" y="138" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Обработка запросов: parse → plan → execute</text>
  <rect x="100" y="170" width="560" height="45" rx="8" fill="#0e2a63"/>
  <text x="380" y="198" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Буферный пул / кэш страниц в памяти</text>
  <rect x="100" y="230" width="560" height="45" rx="8" fill="#2f6fed"/>
  <text x="380" y="258" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Хранилище: файлы данных + WAL/журнал</text>
  <text x="380" y="300" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">Плюс каталог метаданных, безопасность, фоновые процессы</text>
</svg>
""",
)

w(
    "l09_02_query_path.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 280" role="img">
  <rect width="760" height="280" fill="#f4f8ff"/>
  <text x="380" y="32" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Путь SQL-запроса внутри СУБД</text>
  <rect x="30" y="80" width="110" height="70" rx="10" fill="#1450d1"/>
  <text x="85" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">SQL</text>
  <path d="M145 115 H175" stroke="#0e2a63" stroke-width="2"/>
  <rect x="180" y="80" width="110" height="70" rx="10" fill="#1450d1"/>
  <text x="235" y="112" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">Parser</text>
  <text x="235" y="132" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">AST</text>
  <path d="M295 115 H325" stroke="#0e2a63" stroke-width="2"/>
  <rect x="330" y="80" width="120" height="70" rx="10" fill="#0e2a63"/>
  <text x="390" y="112" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">Optimizer</text>
  <text x="390" y="132" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">план</text>
  <path d="M455 115 H485" stroke="#0e2a63" stroke-width="2"/>
  <rect x="490" y="80" width="110" height="70" rx="10" fill="#2f6fed"/>
  <text x="545" y="112" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">Executor</text>
  <text x="545" y="132" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">операторы</text>
  <path d="M605 115 H635" stroke="#0e2a63" stroke-width="2"/>
  <rect x="640" y="80" width="90" height="70" rx="10" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="685" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#0e2a63">Disk</text>
  <text x="380" y="210" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">EXPLAIN показывает план оптимизатора — мост между SQL и железом</text>
  <text x="380" y="240" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">Статистика таблиц влияет на выбор Index Scan vs Seq Scan</text>
</svg>
""",
)

w(
    "l09_03_wal.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="32" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Журнал опережающей записи (WAL / redo)</text>
  <rect x="60" y="70" width="200" height="160" rx="12" fill="#1450d1"/>
  <text x="160" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">1. Запись</text>
  <text x="160" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">в журнал</text>
  <text x="160" y="190" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">быстро, подряд</text>
  <path d="M275 150 H325" stroke="#0e2a63" stroke-width="3"/>
  <polygon points="325,143 343,150 325,157" fill="#0e2a63"/>
  <rect x="350" y="70" width="160" height="160" rx="12" fill="#0e2a63"/>
  <text x="430" y="140" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">2. COMMIT</text>
  <text x="430" y="170" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">журнал сброшен</text>
  <path d="M525 150 H575" stroke="#0e2a63" stroke-width="3"/>
  <polygon points="575,143 593,150 575,157" fill="#0e2a63"/>
  <rect x="590" y="70" width="130" height="160" rx="12" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="655" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#0e2a63">3. Потом</text>
  <text x="655" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#0e2a63">страницы</text>
  <text x="655" y="180" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#0e2a63">данных</text>
  <text x="380" y="270" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Durability: после сбоя можно «доиграть» журнал и восстановить COMMIT</text>
</svg>
""",
)

w(
    "l09_04_landscape.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="30" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Популярные СУБД (карта ориентиров)</text>
  <rect x="30" y="55" width="220" height="100" rx="10" fill="#1450d1"/>
  <text x="140" y="95" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">PostgreSQL</text>
  <text x="140" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">открытая, SQL+</text>
  <rect x="270" y="55" width="220" height="100" rx="10" fill="#0e2a63"/>
  <text x="380" y="95" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">MySQL / MariaDB</text>
  <text x="380" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">веб, InnoDB</text>
  <rect x="510" y="55" width="220" height="100" rx="10" fill="#2f6fed"/>
  <text x="620" y="95" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">SQL Server</text>
  <text x="620" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">экосистема MS</text>
  <rect x="30" y="175" width="220" height="80" rx="10" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="140" y="210" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#0e2a63">Oracle</text>
  <text x="140" y="235" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">enterprise</text>
  <rect x="270" y="175" width="220" height="80" rx="10" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="380" y="210" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#0e2a63">SQLite</text>
  <text x="380" y="235" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">встроенная</text>
  <rect x="510" y="175" width="220" height="80" rx="10" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="620" y="210" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#0e2a63">Managed cloud</text>
  <text x="620" y="235" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">RDS, Cloud SQL…</text>
</svg>
""",
)

w(
    "l09_05_backup_ha.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="30" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Надёжность: бэкап и высокая доступность</text>
  <rect x="40" y="60" width="300" height="180" rx="12" fill="#1450d1"/>
  <text x="190" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#fff">Backup / Restore</text>
  <text x="190" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">полный / инкремент</text>
  <text x="190" y="170" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">PITR по WAL</text>
  <text x="190" y="195" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">проверка восстановления!</text>
  <rect x="420" y="60" width="300" height="180" rx="12" fill="#0e2a63"/>
  <text x="570" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#fff">HA / реплики</text>
  <text x="570" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">primary + standby</text>
  <text x="570" y="170" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">failover</text>
  <text x="570" y="195" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">чтение с реплик</text>
  <text x="380" y="275" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Бэкап без проверки restore — ложное чувство безопасности</text>
</svg>
""",
)

w(
    "l09_06_choose.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="30" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Как выбирать СУБД: чеклист</text>
  <rect x="60" y="55" width="640" height="200" rx="12" fill="#fff" stroke="#1450d1" stroke-width="2"/>
  <text x="100" y="95" font-family="Arial, sans-serif" font-size="14" fill="#0e2a63">1. Модель данных и транзакции (SQL/ACID vs спецхранилище)</text>
  <text x="100" y="125" font-family="Arial, sans-serif" font-size="14" fill="#0e2a63">2. Нагрузка: OLTP / аналитика / смешанная</text>
  <text x="100" y="155" font-family="Arial, sans-serif" font-size="14" fill="#0e2a63">3. Операционка: команда, облако, лицензии, мониторинг</text>
  <text x="100" y="185" font-family="Arial, sans-serif" font-size="14" fill="#0e2a63">4. Экосистема: драйверы Java, миграции, ORM, найм</text>
  <text x="100" y="215" font-family="Arial, sans-serif" font-size="14" fill="#0e2a63">5. Ограничения: compliance, vendor lock-in, TCO</text>
  <text x="380" y="280" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">Для большинства Java-сервисов старт: PostgreSQL или зрелый managed SQL</text>
</svg>
""",
)
