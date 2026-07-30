# -*- coding: utf-8 -*-
"""Write M5 L01 Introduction to Operating Systems SVG diagrams (clean UTF-8)."""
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
    "l01_01_without_os.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="32" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Без ОС и с ОС</text>
  <rect x="40" y="55" width="300" height="200" rx="12" fill="#fff" stroke="#c0392b" stroke-width="2"/>
  <text x="190" y="95" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#c0392b">Без ОС</text>
  <text x="70" y="135" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">каждая программа</text>
  <text x="70" y="160" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">сама знает железо</text>
  <text x="70" y="185" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">конфликты за CPU,</text>
  <text x="70" y="210" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">память, диск…</text>
  <rect x="420" y="55" width="300" height="200" rx="12" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="570" y="95" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#1450d1">С ОС</text>
  <text x="450" y="135" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">общий «дирижёр»</text>
  <text x="450" y="160" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">делит ресурсы</text>
  <text x="450" y="185" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">даёт единый API</text>
  <text x="450" y="210" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">защищает программы</text>
</svg>
""",
)

w(
    "l01_02_layers.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 340" role="img">
  <rect width="760" height="340" fill="#f4f8ff"/>
  <text x="380" y="30" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Слои компьютера</text>
  <rect x="100" y="50" width="560" height="48" rx="8" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="380" y="80" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#0e2a63">Приложения (браузер, IDE, ваш Java-сервис)</text>
  <rect x="100" y="110" width="560" height="48" rx="8" fill="#1450d1"/>
  <text x="380" y="140" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Системные библиотеки / runtime (JVM, libc…)</text>
  <rect x="100" y="170" width="560" height="48" rx="8" fill="#0e2a63"/>
  <text x="380" y="200" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Операционная система (ядро + службы)</text>
  <rect x="100" y="230" width="560" height="48" rx="8" fill="#2f6fed"/>
  <text x="380" y="260" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Драйверы устройств</text>
  <rect x="100" y="290" width="560" height="36" rx="8" fill="#182233"/>
  <text x="380" y="313" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#dbe7ff">Железо: CPU, RAM, диск, сеть, GPU…</text>
</svg>
""",
)

w(
    "l01_03_kernel_user.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="32" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">User space и Kernel space</text>
  <rect x="60" y="55" width="640" height="100" rx="12" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="380" y="95" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#1450d1">User space</text>
  <text x="380" y="125" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">ваши процессы: ограниченные права, «песочница»</text>
  <path d="M380 160 V185" stroke="#0e2a63" stroke-width="2"/>
  <text x="460" y="180" font-family="Arial, sans-serif" font-size="12" fill="#1450d1" font-weight="700">system call</text>
  <rect x="60" y="190" width="640" height="80" rx="12" fill="#0e2a63"/>
  <text x="380" y="225" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#fff">Kernel space</text>
  <text x="380" y="250" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#dbe7ff">ядро: полный доступ к железу и политике ОС</text>
</svg>
""",
)

w(
    "l01_04_os_jobs.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="30" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Главные задачи ОС</text>
  <rect x="25" y="55" width="135" height="180" rx="10" fill="#1450d1"/>
  <text x="92" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Процессы</text>
  <text x="92" y="140" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">и потоки</text>
  <text x="92" y="175" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">кто когда</text>
  <text x="92" y="195" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">на CPU</text>
  <rect x="175" y="55" width="135" height="180" rx="10" fill="#0e2a63"/>
  <text x="242" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Память</text>
  <text x="242" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">виртуальная</text>
  <text x="242" y="175" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">RAM / swap</text>
  <rect x="325" y="55" width="135" height="180" rx="10" fill="#2f6fed"/>
  <text x="392" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Файлы</text>
  <text x="392" y="140" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">и I/O</text>
  <text x="392" y="175" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">диск, сеть,</text>
  <text x="392" y="195" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">устройства</text>
  <rect x="475" y="55" width="125" height="180" rx="10" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="537" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#0e2a63">Безопа-</text>
  <text x="537" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#0e2a63">сность</text>
  <text x="537" y="180" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">права,</text>
  <text x="537" y="200" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">изоляция</text>
  <rect x="615" y="55" width="120" height="180" rx="10" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="675" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#0e2a63">Сервисы</text>
  <text x="675" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">время,</text>
  <text x="675" y="175" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">сеть ОС,</text>
  <text x="675" y="195" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">логи</text>
  <text x="380" y="275" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Всё остальное в модуле — углубление этих ролей (особенно процессы и потоки)</text>
</svg>
""",
)

w(
    "l01_05_syscall.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="32" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Системный вызов: мост к ядру</text>
  <rect x="50" y="70" width="180" height="140" rx="12" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="140" y="125" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#0e2a63">Java-код</text>
  <text x="140" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">Files.read…</text>
  <path d="M240 140 H290" stroke="#0e2a63" stroke-width="2"/>
  <rect x="295" y="70" width="170" height="140" rx="12" fill="#1450d1"/>
  <text x="380" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">JVM / libc</text>
  <text x="380" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">обёртка</text>
  <path d="M475 140 H525" stroke="#0e2a63" stroke-width="2"/>
  <rect x="530" y="70" width="180" height="140" rx="12" fill="#0e2a63"/>
  <text x="620" y="115" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">read / open</text>
  <text x="620" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">write / socket</text>
  <text x="620" y="175" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">syscall → ядро</text>
  <text x="380" y="260" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Даже «высокоуровневый» Java в итоге просит ОС открыть файл или сокет</text>
</svg>
""",
)

w(
    "l01_06_os_types.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="30" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Виды ОС (по назначению)</text>
  <rect x="30" y="55" width="130" height="170" rx="10" fill="#1450d1"/>
  <text x="95" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Desktop</text>
  <text x="95" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">Windows,</text>
  <text x="95" y="170" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">macOS,</text>
  <text x="95" y="190" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">Linux UI</text>
  <rect x="175" y="55" width="130" height="170" rx="10" fill="#0e2a63"/>
  <text x="240" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Server</text>
  <text x="240" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">Linux,</text>
  <text x="240" y="175" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">Windows</text>
  <text x="240" y="195" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">Server</text>
  <rect x="320" y="55" width="130" height="170" rx="10" fill="#2f6fed"/>
  <text x="385" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Mobile</text>
  <text x="385" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">Android,</text>
  <text x="385" y="175" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">iOS</text>
  <rect x="465" y="55" width="130" height="170" rx="10" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="530" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#0e2a63">Embedded</text>
  <text x="530" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">роутеры,</text>
  <text x="530" y="175" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">IoT</text>
  <rect x="610" y="55" width="120" height="170" rx="10" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="670" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#0e2a63">RTOS</text>
  <text x="670" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">жёсткие</text>
  <text x="670" y="175" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">сроки</text>
  <text x="380" y="265" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Для бэкенда на Java чаще всего — серверный Linux (и контейнеры поверх него)</text>
</svg>
""",
)
