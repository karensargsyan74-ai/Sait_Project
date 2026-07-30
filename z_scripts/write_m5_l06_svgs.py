# -*- coding: utf-8 -*-
"""Write M5 L06 Parallel Programming SVG diagrams (clean UTF-8)."""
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
    "l06_01_seq_vs_par.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="30" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Последовательно vs параллельно</text>
  <text x="190" y="60" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#0e2a63">1 поток</text>
  <rect x="40" y="75" width="100" height="40" rx="6" fill="#1450d1"/>
  <text x="90" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#fff">A</text>
  <rect x="150" y="75" width="100" height="40" rx="6" fill="#1450d1"/>
  <text x="200" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#fff">B</text>
  <rect x="260" y="75" width="100" height="40" rx="6" fill="#1450d1"/>
  <text x="310" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#fff">C</text>
  <text x="190" y="140" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">время = A+B+C</text>
  <text x="570" y="60" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#0e2a63">3 ядра</text>
  <rect x="420" y="75" width="100" height="40" rx="6" fill="#0e2a63"/>
  <text x="470" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#fff">A</text>
  <rect x="540" y="75" width="100" height="40" rx="6" fill="#2f6fed"/>
  <text x="590" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#fff">B</text>
  <rect x="660" y="75" width="80" height="40" rx="6" fill="#1450d1"/>
  <text x="700" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#fff">C</text>
  <text x="570" y="140" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">время ≈ max(A,B,C)</text>
  <text x="380" y="200" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Параллелизм работает, когда задачи независимы и есть свободные ядра</text>
  <text x="380" y="240" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">Иначе накладные расходы на разбиение/сбор могут съесть выигрыш</text>
</svg>
""",
)

w(
    "l06_02_amdahl.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="30" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Закон Амдала: предел ускорения</text>
  <rect x="80" y="70" width="200" height="140" rx="10" fill="#c0392b"/>
  <text x="180" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">последовательно</text>
  <text x="180" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#dbe7ff">20%</text>
  <rect x="280" y="70" width="400" height="140" rx="10" fill="#1450d1"/>
  <text x="480" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">можно параллелить</text>
  <text x="480" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#dbe7ff">80%</text>
  <text x="380" y="250" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Даже при бесконечном числе ядер ускорение ≤ 1 / 0.2 = 5×</text>
  <text x="380" y="275" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">Сначала уменьшайте последовательную часть, потом добавляйте ядра</text>
</svg>
""",
)

w(
    "l06_03_forkjoin.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 320" role="img">
  <rect width="760" height="320" fill="#f4f8ff"/>
  <text x="380" y="28" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Fork/Join: разбей → посчитай → собери</text>
  <rect x="300" y="50" width="160" height="40" rx="8" fill="#1450d1"/>
  <text x="380" y="75" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">задача [0..N)</text>
  <path d="M340 90 L200 120" stroke="#0e2a63" stroke-width="2"/>
  <path d="M420 90 L560 120" stroke="#0e2a63" stroke-width="2"/>
  <rect x="120" y="125" width="160" height="40" rx="8" fill="#0e2a63"/>
  <text x="200" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">[0..N/2)</text>
  <rect x="480" y="125" width="160" height="40" rx="8" fill="#0e2a63"/>
  <text x="560" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">[N/2..N)</text>
  <path d="M160 165 L100 195" stroke="#2f6fed" stroke-width="2"/>
  <path d="M240 165 L280 195" stroke="#2f6fed" stroke-width="2"/>
  <path d="M520 165 L480 195" stroke="#2f6fed" stroke-width="2"/>
  <path d="M600 165 L640 195" stroke="#2f6fed" stroke-width="2"/>
  <rect x="40" y="200" width="100" height="36" rx="6" fill="#e8f0fe" stroke="#1450d1"/>
  <text x="90" y="223" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#0e2a63">leaf</text>
  <rect x="230" y="200" width="100" height="36" rx="6" fill="#e8f0fe" stroke="#1450d1"/>
  <text x="280" y="223" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#0e2a63">leaf</text>
  <rect x="430" y="200" width="100" height="36" rx="6" fill="#e8f0fe" stroke="#1450d1"/>
  <text x="480" y="223" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#0e2a63">leaf</text>
  <rect x="610" y="200" width="100" height="36" rx="6" fill="#e8f0fe" stroke="#1450d1"/>
  <text x="660" y="223" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#0e2a63">leaf</text>
  <text x="380" y="275" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">RecursiveAction / RecursiveTask + work-stealing пул</text>
  <text x="380" y="300" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">Порог (threshold): слишком мелкие куски → overhead</text>
</svg>
""",
)

w(
    "l06_04_parallel_stream.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="30" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">parallelStream: map → reduce</text>
  <rect x="40" y="70" width="120" height="100" rx="10" fill="#1450d1"/>
  <text x="100" y="115" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">данные</text>
  <text x="100" y="140" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">list/array</text>
  <path d="M170 120 H210" stroke="#0e2a63" stroke-width="2"/>
  <rect x="215" y="55" width="100" height="50" rx="8" fill="#0e2a63"/>
  <text x="265" y="85" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">chunk1</text>
  <rect x="215" y="115" width="100" height="50" rx="8" fill="#0e2a63"/>
  <text x="265" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">chunk2</text>
  <rect x="215" y="175" width="100" height="50" rx="8" fill="#0e2a63"/>
  <text x="265" y="205" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">chunk3</text>
  <path d="M320 80 H380" stroke="#2f6fed" stroke-width="2"/>
  <path d="M320 140 H380" stroke="#2f6fed" stroke-width="2"/>
  <path d="M320 200 H380" stroke="#2f6fed" stroke-width="2"/>
  <rect x="385" y="100" width="140" height="80" rx="10" fill="#2f6fed"/>
  <text x="455" y="135" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">map / filter</text>
  <text x="455" y="160" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">на потоках F/J</text>
  <path d="M535 140 H590" stroke="#0e2a63" stroke-width="2"/>
  <rect x="595" y="100" width="120" height="80" rx="10" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="655" y="135" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#0e2a63">reduce</text>
  <text x="655" y="160" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">итог</text>
  <text x="380" y="270" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Удобно для data-parallel; side effects и порядок — осторожно</text>
</svg>
""",
)

w(
    "l06_05_data_vs_task.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 280" role="img">
  <rect width="760" height="280" fill="#f4f8ff"/>
  <text x="380" y="30" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Data-parallel vs Task-parallel</text>
  <rect x="40" y="60" width="320" height="160" rx="12" fill="#1450d1"/>
  <text x="200" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#fff">Data-parallel</text>
  <text x="200" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">одна операция</text>
  <text x="200" y="165" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">на кусках массива</text>
  <text x="200" y="190" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#fff">stream / fork-join</text>
  <rect x="400" y="60" width="320" height="160" rx="12" fill="#0e2a63"/>
  <text x="560" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#fff">Task-parallel</text>
  <text x="560" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">разные задачи</text>
  <text x="560" y="165" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">одновременно</text>
  <text x="560" y="190" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#fff">CompletableFuture</text>
  <text x="380" y="255" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Выбор модели зависит от того, что можно независимо разделить</text>
</svg>
""",
)

w(
    "l06_06_overhead.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="30" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Когда параллелизм не ускоряет</text>
  <rect x="50" y="60" width="200" height="160" rx="12" fill="#fff" stroke="#c0392b" stroke-width="2"/>
  <text x="150" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#c0392b">Мелкие задачи</text>
  <text x="150" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">overhead &gt; работа</text>
  <rect x="280" y="60" width="200" height="160" rx="12" fill="#fff" stroke="#c0392b" stroke-width="2"/>
  <text x="380" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#c0392b">Общий замок</text>
  <text x="380" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">все стоят в очереди</text>
  <rect x="510" y="60" width="200" height="160" rx="12" fill="#fff" stroke="#c0392b" stroke-width="2"/>
  <text x="610" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#c0392b">Мало ядер /</text>
  <text x="610" y="135" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#c0392b">уже заняты</text>
  <text x="610" y="165" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">контейнер limit</text>
  <text x="380" y="260" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Параллелизм — после измерения и при независимости данных</text>
</svg>
""",
)
