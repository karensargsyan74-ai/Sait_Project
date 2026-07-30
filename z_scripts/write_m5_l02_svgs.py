# -*- coding: utf-8 -*-
"""Write M5 L02 Processes and Threads SVG diagrams (clean UTF-8)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "lessons" / "005 Operating Systems Multithreading" / "RU" / "images"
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
    "l02_01_process.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="32" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Процесс — контейнер выполнения</text>
  <rect x="80" y="55" width="600" height="200" rx="14" fill="#fff" stroke="#1450d1" stroke-width="2"/>
  <text x="380" y="90" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#1450d1">Process (например PID 4281)</text>
  <rect x="120" y="115" width="150" height="100" rx="10" fill="#1450d1"/>
  <text x="195" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Адресное</text>
  <text x="195" y="180" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">пространство</text>
  <rect x="295" y="115" width="150" height="100" rx="10" fill="#0e2a63"/>
  <text x="370" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Ресурсы ОС</text>
  <text x="370" y="180" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">файлы, сокеты</text>
  <rect x="470" y="115" width="170" height="100" rx="10" fill="#2f6fed"/>
  <text x="555" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">≥ 1 поток</text>
  <text x="555" y="180" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">кто бежит на CPU</text>
  <text x="380" y="280" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Процесс изолирован от других: чужую память «просто так» не читает</text>
</svg>
""",
)

w(
    "l02_02_vs.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="30" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Процесс vs поток</text>
  <rect x="40" y="55" width="320" height="200" rx="12" fill="#1450d1"/>
  <text x="200" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#fff">Process</text>
  <text x="70" y="140" font-family="Arial, sans-serif" font-size="13" fill="#dbe7ff">• своя память</text>
  <text x="70" y="165" font-family="Arial, sans-serif" font-size="13" fill="#dbe7ff">• тяжелее создать</text>
  <text x="70" y="190" font-family="Arial, sans-serif" font-size="13" fill="#dbe7ff">• сильнее изоляция</text>
  <text x="70" y="215" font-family="Arial, sans-serif" font-size="13" fill="#dbe7ff">• IPC сложнее</text>
  <rect x="400" y="55" width="320" height="200" rx="12" fill="#0e2a63"/>
  <text x="560" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#fff">Thread</text>
  <text x="430" y="140" font-family="Arial, sans-serif" font-size="13" fill="#dbe7ff">• общая память процесса</text>
  <text x="430" y="165" font-family="Arial, sans-serif" font-size="13" fill="#dbe7ff">• легче создать</text>
  <text x="430" y="190" font-family="Arial, sans-serif" font-size="13" fill="#dbe7ff">• быстрый обмен данными</text>
  <text x="430" y="215" font-family="Arial, sans-serif" font-size="13" fill="#dbe7ff">• нужна синхронизация</text>
</svg>
""",
)

w(
    "l02_03_threads_share.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 320" role="img">
  <rect width="760" height="320" fill="#f4f8ff"/>
  <text x="380" y="30" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Несколько потоков в одном процессе</text>
  <rect x="80" y="50" width="600" height="230" rx="14" fill="#fff" stroke="#1450d1" stroke-width="2"/>
  <text x="380" y="85" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#0e2a63">Общая куча / данные процесса</text>
  <rect x="120" y="105" width="520" height="50" rx="8" fill="#e8f0fe" stroke="#2f6fed"/>
  <text x="380" y="135" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">shared objects, static fields, heap…</text>
  <rect x="120" y="175" width="140" height="70" rx="10" fill="#1450d1"/>
  <text x="190" y="205" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Thread A</text>
  <text x="190" y="228" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">свой стек</text>
  <rect x="310" y="175" width="140" height="70" rx="10" fill="#0e2a63"/>
  <text x="380" y="205" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Thread B</text>
  <text x="380" y="228" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">свой стек</text>
  <rect x="500" y="175" width="140" height="70" rx="10" fill="#2f6fed"/>
  <text x="570" y="205" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Thread C</text>
  <text x="570" y="228" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">свой стек</text>
  <text x="380" y="305" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Стек у каждого свой; куча общая — отсюда гонки данных без синхронизации</text>
</svg>
""",
)

w(
    "l02_04_context_switch.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 280" role="img">
  <rect width="760" height="280" fill="#f4f8ff"/>
  <text x="380" y="30" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Переключение контекста на CPU</text>
  <rect x="40" y="60" width="160" height="120" rx="10" fill="#1450d1"/>
  <text x="120" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Thread A</text>
  <text x="120" y="140" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">бежит</text>
  <path d="M215 120 H275" stroke="#0e2a63" stroke-width="2"/>
  <rect x="280" y="70" width="200" height="100" rx="10" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="380" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#0e2a63">сохранить A</text>
  <text x="380" y="135" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#0e2a63">загрузить B</text>
  <path d="M495 120 H555" stroke="#0e2a63" stroke-width="2"/>
  <rect x="560" y="60" width="160" height="120" rx="10" fill="#0e2a63"/>
  <text x="640" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Thread B</text>
  <text x="640" y="140" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">бежит</text>
  <text x="380" y="230" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Полезно для отзывчивости; слишком частое переключение — накладные расходы</text>
  <text x="380" y="255" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">На одном ядре в каждый момент реально исполняется один поток</text>
</svg>
""",
)

w(
    "l02_05_states.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="30" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Типичные состояния потока/процесса</text>
  <rect x="40" y="100" width="120" height="70" rx="10" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="100" y="140" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#0e2a63">Ready</text>
  <path d="M165 135 H215" stroke="#0e2a63" stroke-width="2"/>
  <rect x="220" y="100" width="120" height="70" rx="10" fill="#1450d1"/>
  <text x="280" y="140" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Running</text>
  <path d="M345 135 H395" stroke="#0e2a63" stroke-width="2"/>
  <rect x="400" y="100" width="140" height="70" rx="10" fill="#0e2a63"/>
  <text x="470" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Blocked</text>
  <text x="470" y="152" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">ждёт I/O / lock</text>
  <path d="M470 175 V210 H100 V170" stroke="#2f6fed" stroke-width="2" fill="none"/>
  <text x="280" y="230" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">событие наступило → снова Ready</text>
  <rect x="580" y="100" width="140" height="70" rx="10" fill="#fff" stroke="#c0392b" stroke-width="2"/>
  <text x="650" y="140" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#c0392b">Terminated</text>
  <text x="380" y="275" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Имена состояний в ОС/Java чуть отличаются — смысл один</text>
</svg>
""",
)

w(
    "l02_06_java_jvm.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="30" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Java: один процесс JVM — много потоков</text>
  <rect x="70" y="50" width="620" height="210" rx="14" fill="#0e2a63"/>
  <text x="380" y="85" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">JVM process</text>
  <rect x="100" y="110" width="130" height="110" rx="10" fill="#1450d1"/>
  <text x="165" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">main</text>
  <text x="165" y="180" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">ваш код</text>
  <rect x="250" y="110" width="130" height="110" rx="10" fill="#1450d1"/>
  <text x="315" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">worker</text>
  <text x="315" y="180" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">пул / HTTP</text>
  <rect x="400" y="110" width="130" height="110" rx="10" fill="#2f6fed"/>
  <text x="465" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">GC</text>
  <text x="465" y="180" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">служебный</text>
  <rect x="550" y="110" width="110" height="110" rx="10" fill="#2f6fed"/>
  <text x="605" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">JIT…</text>
  <text x="605" y="180" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">служебный</text>
  <text x="380" y="285" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">java.lang.Thread ≈ поток ОС (в типичной HotSpot JVM)</text>
</svg>
""",
)
