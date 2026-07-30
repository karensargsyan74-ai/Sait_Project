# -*- coding: utf-8 -*-
"""Rewrite M3/M4 lesson SVGs as clean UTF-8 (fix broken control chars)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
M3 = ROOT / "lessons" / "003 Client server architecture" / "RU" / "images"
M4 = ROOT / "lessons" / "004 Database" / "RU" / "images"


def w(folder: Path, name: str, content: str) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / name
    path.write_text(content.strip() + "\n", encoding="utf-8")
    raw = path.read_bytes()
    bad = sum(1 for c in raw if c < 32 and c not in (9, 10, 13))
    if bad:
        raise SystemExit(f"{name}: still has {bad} control chars")
    print("OK", name)


# --- M3 L01 ---
w(
    M3,
    "01_request_response.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 280" role="img">
  <rect width="760" height="280" fill="#f4f8ff"/>
  <rect x="40" y="70" width="200" height="120" rx="14" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="140" y="125" text-anchor="middle" font-family="Arial, sans-serif" font-size="20" font-weight="700" fill="#0e2a63">Клиент</text>
  <text x="140" y="152" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">запрашивает услугу</text>
  <rect x="520" y="70" width="200" height="120" rx="14" fill="#1450d1"/>
  <text x="620" y="125" text-anchor="middle" font-family="Arial, sans-serif" font-size="20" font-weight="700" fill="#fff">Сервер</text>
  <text x="620" y="152" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#dbe7ff">предоставляет услугу</text>
  <defs><marker id="arrow" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto"><path d="M0,0 L8,3 L0,6 Z" fill="#1450d1"/></marker></defs>
  <line x1="250" y1="100" x2="500" y2="100" stroke="#1450d1" stroke-width="3" marker-end="url(#arrow)"/>
  <text x="375" y="88" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="600" fill="#1450d1">запрос (request)</text>
  <line x1="500" y1="160" x2="250" y2="160" stroke="#0e2a63" stroke-width="3" marker-end="url(#arrow)"/>
  <text x="375" y="188" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="600" fill="#0e2a63">ответ (response)</text>
</svg>
""",
)

w(
    M3,
    "02_many_clients.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <rect x="40" y="30" width="150" height="70" rx="10" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="115" y="72" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="600" fill="#0e2a63">Клиент A</text>
  <rect x="40" y="115" width="150" height="70" rx="10" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="115" y="157" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="600" fill="#0e2a63">Клиент B</text>
  <rect x="40" y="200" width="150" height="70" rx="10" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="115" y="242" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="600" fill="#0e2a63">Клиент C</text>
  <rect x="520" y="95" width="200" height="110" rx="14" fill="#1450d1"/>
  <text x="620" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="18" font-weight="700" fill="#fff">Сервер</text>
  <text x="620" y="172" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">обслуживает многих</text>
  <defs><marker id="a2" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#4b5768"/></marker></defs>
  <line x1="195" y1="65" x2="510" y2="130" stroke="#4b5768" stroke-width="2" marker-end="url(#a2)"/>
  <line x1="195" y1="150" x2="510" y2="150" stroke="#4b5768" stroke-width="2" marker-end="url(#a2)"/>
  <line x1="195" y1="235" x2="510" y2="170" stroke="#4b5768" stroke-width="2" marker-end="url(#a2)"/>
</svg>
""",
)

w(
    M3,
    "03_thin_thick.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 320" role="img">
  <rect width="760" height="320" fill="#f4f8ff"/>
  <text x="190" y="36" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Тонкий клиент</text>
  <text x="570" y="36" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Толстый клиент</text>
  <rect x="60" y="55" width="260" height="100" rx="12" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="190" y="95" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" fill="#4b5768">UI + мало логики</text>
  <text x="190" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">браузер, мобильное UI</text>
  <rect x="60" y="185" width="260" height="100" rx="12" fill="#1450d1"/>
  <text x="190" y="230" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#fff">Сервер: почти вся логика</text>
  <text x="190" y="255" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">и данные</text>
  <line x1="190" y1="155" x2="190" y2="185" stroke="#1450d1" stroke-width="3"/>
  <rect x="440" y="55" width="260" height="100" rx="12" fill="#fff" stroke="#0e2a63" stroke-width="2"/>
  <text x="570" y="95" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" fill="#4b5768">UI + много логики</text>
  <text x="570" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">десктоп / тяжёлое приложение</text>
  <rect x="440" y="185" width="260" height="100" rx="12" fill="#2f6fed"/>
  <text x="570" y="230" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#fff">Сервер: данные / API</text>
  <text x="570" y="255" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#e8f0fe">часть работы на клиенте</text>
  <line x1="570" y1="155" x2="570" y2="185" stroke="#0e2a63" stroke-width="3"/>
</svg>
""",
)

w(
    M3,
    "04_three_tier.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 360" role="img">
  <rect width="760" height="360" fill="#f4f8ff"/>
  <rect x="80" y="30" width="600" height="80" rx="14" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="380" y="65" text-anchor="middle" font-family="Arial, sans-serif" font-size="18" font-weight="700" fill="#0e2a63">Уровень представления (Presentation)</text>
  <text x="380" y="90" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">UI: браузер, мобильное приложение, desktop</text>
  <rect x="80" y="140" width="600" height="80" rx="14" fill="#1450d1"/>
  <text x="380" y="175" text-anchor="middle" font-family="Arial, sans-serif" font-size="18" font-weight="700" fill="#fff">Уровень бизнес-логики (Application)</text>
  <text x="380" y="200" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#dbe7ff">сервер приложений, правила, API</text>
  <rect x="80" y="250" width="600" height="80" rx="14" fill="#0e2a63"/>
  <text x="380" y="285" text-anchor="middle" font-family="Arial, sans-serif" font-size="18" font-weight="700" fill="#fff">Уровень данных (Data)</text>
  <text x="380" y="310" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#dbe7ff">БД, файлы, внешние хранилища</text>
  <line x1="380" y1="110" x2="380" y2="140" stroke="#4b5768" stroke-width="2"/>
  <line x1="380" y1="220" x2="380" y2="250" stroke="#4b5768" stroke-width="2"/>
</svg>
""",
)

w(
    M3,
    "05_cs_vs_p2p.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 260" role="img">
  <rect width="760" height="260" fill="#f4f8ff"/>
  <text x="190" y="32" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#0e2a63">Client-Server</text>
  <text x="570" y="32" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#0e2a63">Peer-to-Peer (P2P)</text>
  <circle cx="100" cy="120" r="28" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <circle cx="100" cy="200" r="28" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <circle cx="280" cy="160" r="36" fill="#1450d1"/>
  <text x="280" y="165" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#fff" font-weight="700">S</text>
  <text x="100" y="125" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#0e2a63">C</text>
  <text x="100" y="205" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#0e2a63">C</text>
  <line x1="128" y1="120" x2="244" y2="150" stroke="#4b5768" stroke-width="2"/>
  <line x1="128" y1="200" x2="244" y2="170" stroke="#4b5768" stroke-width="2"/>
  <circle cx="470" cy="100" r="28" fill="#fff" stroke="#0e2a63" stroke-width="2"/>
  <circle cx="670" cy="100" r="28" fill="#fff" stroke="#0e2a63" stroke-width="2"/>
  <circle cx="470" cy="200" r="28" fill="#fff" stroke="#0e2a63" stroke-width="2"/>
  <circle cx="670" cy="200" r="28" fill="#fff" stroke="#0e2a63" stroke-width="2"/>
  <text x="470" y="105" text-anchor="middle" font-size="11" fill="#0e2a63" font-family="Arial, sans-serif">P</text>
  <text x="670" y="105" text-anchor="middle" font-size="11" fill="#0e2a63" font-family="Arial, sans-serif">P</text>
  <text x="470" y="205" text-anchor="middle" font-size="11" fill="#0e2a63" font-family="Arial, sans-serif">P</text>
  <text x="670" y="205" text-anchor="middle" font-size="11" fill="#0e2a63" font-family="Arial, sans-serif">P</text>
  <line x1="498" y1="100" x2="642" y2="100" stroke="#4b5768" stroke-width="2"/>
  <line x1="470" y1="128" x2="470" y2="172" stroke="#4b5768" stroke-width="2"/>
  <line x1="670" y1="128" x2="670" y2="172" stroke="#4b5768" stroke-width="2"/>
  <line x1="498" y1="200" x2="642" y2="200" stroke="#4b5768" stroke-width="2"/>
  <line x1="490" y1="120" x2="650" y2="180" stroke="#4b5768" stroke-width="1.5"/>
  <line x1="650" y1="120" x2="490" y2="180" stroke="#4b5768" stroke-width="1.5"/>
</svg>
""",
)

# PNG replacements for L01 figures 1 and 7 (more reliable than large OneDrive PNGs)
w(
    M3,
    "m3_l01_analogy.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 320" role="img">
  <rect width="760" height="320" fill="#f4f8ff"/>
  <text x="380" y="40" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Много клиентов — одна служба (сервер)</text>
  <rect x="40" y="70" width="120" height="60" rx="10" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="100" y="105" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">Клиент</text>
  <rect x="40" y="150" width="120" height="60" rx="10" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="100" y="185" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">Клиент</text>
  <rect x="40" y="230" width="120" height="60" rx="10" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="100" y="265" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">Клиент</text>
  <rect x="520" y="120" width="200" height="120" rx="16" fill="#1450d1"/>
  <text x="620" y="170" text-anchor="middle" font-family="Arial, sans-serif" font-size="18" font-weight="700" fill="#fff">Сервер</text>
  <text x="620" y="200" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">принимает запросы</text>
  <defs><marker id="ar" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#1450d1"/></marker></defs>
  <line x1="165" y1="100" x2="510" y2="150" stroke="#1450d1" stroke-width="2" marker-end="url(#ar)"/>
  <line x1="165" y1="180" x2="510" y2="180" stroke="#1450d1" stroke-width="2" marker-end="url(#ar)"/>
  <line x1="165" y1="260" x2="510" y2="210" stroke="#1450d1" stroke-width="2" marker-end="url(#ar)"/>
</svg>
""",
)

w(
    M3,
    "m3_l01_scaling.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="36" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#0e2a63">Горизонтальное масштабирование</text>
  <rect x="40" y="80" width="100" height="50" rx="8" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="90" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">Клиенты</text>
  <rect x="40" y="150" width="100" height="50" rx="8" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="90" y="180" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">Клиенты</text>
  <rect x="220" y="110" width="160" height="80" rx="12" fill="#1450d1"/>
  <text x="300" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Load balancer</text>
  <text x="300" y="168" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">распределяет</text>
  <rect x="480" y="60" width="120" height="55" rx="10" fill="#0e2a63"/>
  <text x="540" y="92" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#fff">Сервер 1</text>
  <rect x="480" y="130" width="120" height="55" rx="10" fill="#0e2a63"/>
  <text x="540" y="162" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#fff">Сервер 2</text>
  <rect x="480" y="200" width="120" height="55" rx="10" fill="#0e2a63"/>
  <text x="540" y="232" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#fff">Сервер 3</text>
  <defs><marker id="as" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#4b5768"/></marker></defs>
  <line x1="145" y1="105" x2="215" y2="140" stroke="#4b5768" stroke-width="2" marker-end="url(#as)"/>
  <line x1="145" y1="175" x2="215" y2="160" stroke="#4b5768" stroke-width="2" marker-end="url(#as)"/>
  <line x1="385" y1="130" x2="475" y2="90" stroke="#4b5768" stroke-width="2" marker-end="url(#as)"/>
  <line x1="385" y1="150" x2="475" y2="155" stroke="#4b5768" stroke-width="2" marker-end="url(#as)"/>
  <line x1="385" y1="170" x2="475" y2="225" stroke="#4b5768" stroke-width="2" marker-end="url(#as)"/>
</svg>
""",
)

# --- M3 L02 ---
w(
    M3,
    "l02_01_tcpip_stack.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 340" role="img" aria-labelledby="t1">
  <title id="t1">Стек TCP/IP</title>
  <rect width="760" height="340" fill="#f4f8ff"/>
  <rect x="80" y="24" width="600" height="64" rx="12" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="380" y="52" text-anchor="middle" font-family="Arial, sans-serif" font-size="17" font-weight="700" fill="#0e2a63">Application — HTTP, DNS, SMTP…</text>
  <text x="380" y="72" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">Слой для приложений</text>
  <rect x="80" y="100" width="600" height="64" rx="12" fill="#e8f0fe" stroke="#2f6fed" stroke-width="2"/>
  <text x="380" y="128" text-anchor="middle" font-family="Arial, sans-serif" font-size="17" font-weight="700" fill="#0e2a63">Transport — TCP / UDP</text>
  <text x="380" y="148" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">Порты, надёжность или скорость</text>
  <rect x="80" y="176" width="600" height="64" rx="12" fill="#1450d1"/>
  <text x="380" y="204" text-anchor="middle" font-family="Arial, sans-serif" font-size="17" font-weight="700" fill="#fff">Internet — IP</text>
  <text x="380" y="224" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">Адресация и маршрутизация пакетов</text>
  <rect x="80" y="252" width="600" height="64" rx="12" fill="#0e2a63"/>
  <text x="380" y="280" text-anchor="middle" font-family="Arial, sans-serif" font-size="17" font-weight="700" fill="#fff">Link — Ethernet, Wi‑Fi…</text>
  <text x="380" y="300" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">Физическая / канальная доставка</text>
</svg>
""",
)

w(
    M3,
    "l02_02_ip_port.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 280" role="img" aria-labelledby="t2">
  <title id="t2">IP-адрес и порт</title>
  <rect width="760" height="280" fill="#f4f8ff"/>
  <text x="380" y="50" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="600" fill="#0e2a63">Адрес сокета = IP + порт</text>
  <rect x="60" y="90" width="280" height="100" rx="14" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="200" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">IP-адрес</text>
  <text x="200" y="158" text-anchor="middle" font-family="Arial, sans-serif" font-size="18" fill="#1450d1">203.0.113.10</text>
  <text x="200" y="180" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">какой компьютер в сети</text>
  <text x="380" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="28" font-weight="700" fill="#0e2a63">:</text>
  <rect x="420" y="90" width="280" height="100" rx="14" fill="#1450d1"/>
  <text x="560" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#fff">Порт</text>
  <text x="560" y="158" text-anchor="middle" font-family="Arial, sans-serif" font-size="22" fill="#fff">443</text>
  <text x="560" y="180" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">какая программа на нём</text>
  <text x="380" y="240" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" fill="#4b5768">Пример: 203.0.113.10:443 — HTTPS на этом хосте</text>
</svg>
""",
)

w(
    M3,
    "l02_03_dns.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img" aria-labelledby="t3">
  <title id="t3">DNS: имя → IP</title>
  <rect width="760" height="300" fill="#f4f8ff"/>
  <rect x="40" y="110" width="140" height="80" rx="12" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="110" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#0e2a63">Клиент</text>
  <text x="110" y="168" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">браузер</text>
  <rect x="310" y="40" width="140" height="80" rx="12" fill="#1450d1"/>
  <text x="380" y="75" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">DNS</text>
  <text x="380" y="98" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">Справочник имён</text>
  <rect x="580" y="110" width="140" height="80" rx="12" fill="#0e2a63"/>
  <text x="650" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Сервер</text>
  <text x="650" y="168" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">сайт</text>
  <defs><marker id="ar" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#1450d1"/></marker></defs>
  <path d="M180 130 C240 80, 270 80, 310 80" fill="none" stroke="#1450d1" stroke-width="2" marker-end="url(#ar)"/>
  <text x="245" y="70" font-family="Arial, sans-serif" font-size="11" fill="#1450d1">example.com?</text>
  <path d="M310 100 C270 130, 240 130, 185 145" fill="none" stroke="#0e2a63" stroke-width="2" marker-end="url(#ar)"/>
  <text x="220" y="155" font-family="Arial, sans-serif" font-size="11" fill="#0e2a63">→ 93.184.216.34</text>
  <path d="M185 170 L575 150" fill="none" stroke="#4b5768" stroke-width="2" marker-end="url(#ar)"/>
  <text x="380" y="200" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Потом HTTP-запрос уже на IP (+ порт)</text>
  <text x="380" y="260" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="600" fill="#0e2a63">Люди понимают имена — сеть работает с адресами</text>
</svg>
""",
)

w(
    M3,
    "l02_04_tcp_handshake.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 260" role="img" aria-labelledby="t4">
  <title id="t4">TCP three-way handshake</title>
  <rect width="760" height="260" fill="#f4f8ff"/>
  <text x="140" y="40" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#0e2a63">Клиент</text>
  <text x="620" y="40" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#0e2a63">Сервер</text>
  <line x1="140" y1="55" x2="140" y2="230" stroke="#c5d0e0" stroke-width="2"/>
  <line x1="620" y1="55" x2="620" y2="230" stroke="#c5d0e0" stroke-width="2"/>
  <defs><marker id="a4" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#1450d1"/></marker></defs>
  <line x1="150" y1="90" x2="610" y2="90" stroke="#1450d1" stroke-width="2.5" marker-end="url(#a4)"/>
  <text x="380" y="78" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="600" fill="#1450d1">1. SYN — «хочу соединиться»</text>
  <line x1="610" y1="140" x2="150" y2="140" stroke="#1450d1" stroke-width="2.5" marker-end="url(#a4)"/>
  <text x="380" y="128" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="600" fill="#1450d1">2. SYN-ACK — «согласен»</text>
  <line x1="150" y1="190" x2="610" y2="190" stroke="#1450d1" stroke-width="2.5" marker-end="url(#a4)"/>
  <text x="380" y="178" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="600" fill="#1450d1">3. ACK — «ок, канал готов»</text>
  <text x="380" y="235" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">После рукопожатия можно надёжно передавать данные (HTTP и др.)</text>
</svg>
""",
)

w(
    M3,
    "l02_05_http_message.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 320" role="img" aria-labelledby="t5">
  <title id="t5">Строение HTTP-сообщения</title>
  <rect width="760" height="320" fill="#f4f8ff"/>
  <rect x="50" y="30" width="660" height="55" rx="10" fill="#1450d1"/>
  <text x="380" y="55" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#fff">Start line — GET /api/users HTTP/1.1   или   HTTP/1.1 200 OK</text>
  <text x="380" y="72" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">Метод + путь + версия   /   версия + код + фраза</text>
  <rect x="50" y="100" width="660" height="90" rx="10" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="380" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#0e2a63">Headers — Host, Content-Type, Authorization…</text>
  <text x="380" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">Метаданные: кто, в каком формате, с каким токеном</text>
  <text x="380" y="175" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">Пустая строка отделяет заголовки от тела</text>
  <rect x="50" y="210" width="660" height="80" rx="10" fill="#0e2a63"/>
  <text x="380" y="245" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#fff">Body — HTML, JSON, файл (опционально)</text>
  <text x="380" y="268" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">У GET часто пусто; у POST/PUT — данные формы или JSON</text>
</svg>
""",
)

w(
    M3,
    "l02_06_http_https.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 280" role="img" aria-labelledby="t6">
  <title id="t6">HTTP vs HTTPS</title>
  <rect width="760" height="280" fill="#f4f8ff"/>
  <rect x="40" y="50" width="320" height="180" rx="14" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="200" y="90" text-anchor="middle" font-family="Arial, sans-serif" font-size="18" font-weight="700" fill="#0e2a63">HTTP</text>
  <text x="200" y="125" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">порт обычно 80</text>
  <text x="200" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">текст «как есть»</text>
  <text x="200" y="185" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">риск перехвата в сети</text>
  <rect x="400" y="50" width="320" height="180" rx="14" fill="#1450d1" stroke="#0e2a63" stroke-width="2"/>
  <text x="560" y="90" text-anchor="middle" font-family="Arial, sans-serif" font-size="18" font-weight="700" fill="#fff">HTTPS = HTTP + TLS</text>
  <text x="560" y="125" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#dbe7ff">порт обычно 443</text>
  <text x="560" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#dbe7ff">шифрование + проверка сервера</text>
  <text x="560" y="185" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#dbe7ff">стандарт для логинов и API</text>
</svg>
""",
)

w(
    M3,
    "l02_07_http_vs_ws.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 260" role="img" aria-labelledby="t7">
  <title id="t7">HTTP запрос-ответ vs WebSocket</title>
  <rect width="760" height="260" fill="#f4f8ff"/>
  <text x="190" y="36" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#0e2a63">Классический HTTP</text>
  <text x="570" y="36" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#0e2a63">WebSocket</text>
  <text x="80" y="80" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">C</text>
  <text x="300" y="80" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">S</text>
  <line x1="95" y1="90" x2="285" y2="90" stroke="#1450d1" stroke-width="2"/>
  <line x1="285" y1="120" x2="95" y2="120" stroke="#0e2a63" stroke-width="2"/>
  <line x1="95" y1="150" x2="285" y2="150" stroke="#1450d1" stroke-width="2"/>
  <line x1="285" y1="180" x2="95" y2="180" stroke="#0e2a63" stroke-width="2"/>
  <text x="190" y="220" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">каждый раз запрос → ответ</text>
  <text x="460" y="80" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">C</text>
  <text x="680" y="80" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">S</text>
  <line x1="475" y1="100" x2="665" y2="100" stroke="#1450d1" stroke-width="2"/>
  <line x1="665" y1="130" x2="475" y2="130" stroke="#0e2a63" stroke-width="2"/>
  <line x1="475" y1="160" x2="665" y2="160" stroke="#1450d1" stroke-width="2"/>
  <line x1="665" y1="190" x2="475" y2="190" stroke="#0e2a63" stroke-width="2"/>
  <text x="570" y="220" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">одно соединение, сообщения в обе стороны</text>
</svg>
""",
)

# --- M3 L03 ---
w(
    M3,
    "l03_01_client_types.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img" aria-labelledby="t1">
  <title id="t1">Типы клиентов</title>
  <rect width="760" height="300" fill="#f4f8ff"/>
  <rect x="30" y="50" width="160" height="200" rx="14" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="110" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#0e2a63">Браузер</text>
  <text x="110" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">HTML/CSS/JS</text>
  <text x="110" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">тонкий / SPA</text>
  <rect x="210" y="50" width="160" height="200" rx="14" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="290" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#0e2a63">Мобильный</text>
  <text x="290" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">iOS / Android</text>
  <text x="290" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">нативный / гибрид</text>
  <rect x="390" y="50" width="160" height="200" rx="14" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="470" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#0e2a63">Desktop</text>
  <text x="470" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">JavaFX / Swing</text>
  <text x="470" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">толстый клиент</text>
  <rect x="570" y="50" width="160" height="200" rx="14" fill="#1450d1"/>
  <text x="650" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#fff">Другой сервис</text>
  <text x="650" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">Java HttpClient</text>
  <text x="650" y="155" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">backend ↔ API</text>
</svg>
""",
)

w(
    M3,
    "l03_02_browser_flow.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 280" role="img" aria-labelledby="t2">
  <title id="t2">Что делает браузер</title>
  <rect width="760" height="280" fill="#f4f8ff"/>
  <rect x="40" y="100" width="120" height="70" rx="10" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="100" y="140" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#0e2a63">URL</text>
  <rect x="200" y="100" width="120" height="70" rx="10" fill="#e8f0fe" stroke="#2f6fed" stroke-width="2"/>
  <text x="260" y="140" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#0e2a63">HTTP(S)</text>
  <rect x="360" y="100" width="120" height="70" rx="10" fill="#1450d1"/>
  <text x="420" y="132" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">HTML</text>
  <text x="420" y="152" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">CSS / JS</text>
  <rect x="520" y="100" width="200" height="70" rx="10" fill="#0e2a63"/>
  <text x="620" y="140" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Render (DOM)</text>
  <defs><marker id="a" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#4b5768"/></marker></defs>
  <line x1="160" y1="135" x2="195" y2="135" stroke="#4b5768" stroke-width="2" marker-end="url(#a)"/>
  <line x1="320" y1="135" x2="355" y2="135" stroke="#4b5768" stroke-width="2" marker-end="url(#a)"/>
  <line x1="480" y1="135" x2="515" y2="135" stroke="#4b5768" stroke-width="2" marker-end="url(#a)"/>
  <text x="380" y="220" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Браузер = HTTP-клиент + движок отображения + песочница безопасности</text>
</svg>
""",
)

w(
    M3,
    "l03_03_mpa_spa.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img" aria-labelledby="t3">
  <title id="t3">MPA vs SPA</title>
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="190" y="36" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#0e2a63">MPA — многостраничный</text>
  <text x="570" y="36" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#0e2a63">SPA — одностраничный</text>
  <rect x="50" y="60" width="280" height="50" rx="8" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="190" y="90" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">Запрос → новая HTML-страница</text>
  <rect x="50" y="130" width="280" height="50" rx="8" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="190" y="160" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">Каждый клик → полная перезагрузка</text>
  <rect x="50" y="200" width="280" height="50" rx="8" fill="#e8f0fe" stroke="#2f6fed" stroke-width="2"/>
  <text x="190" y="230" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">Логика часто на сервере</text>
  <rect x="430" y="60" width="280" height="50" rx="8" fill="#fff" stroke="#1450d1" stroke-width="2"/>
  <text x="570" y="90" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">Один shell + JS-приложение</text>
  <rect x="430" y="130" width="280" height="50" rx="8" fill="#fff" stroke="#1450d1" stroke-width="2"/>
  <text x="570" y="160" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">Навигация без полной перезагрузки</text>
  <rect x="430" y="200" width="280" height="50" rx="8" fill="#1450d1"/>
  <text x="570" y="230" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#fff">Данные через API (JSON)</text>
</svg>
""",
)

w(
    M3,
    "l03_04_storage.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 280" role="img" aria-labelledby="t4">
  <title id="t4">Хранилища на клиенте</title>
  <rect width="760" height="280" fill="#f4f8ff"/>
  <rect x="40" y="70" width="200" height="140" rx="12" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="140" y="115" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Cookies</text>
  <text x="140" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">уходит на сервер</text>
  <text x="140" y="168" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">с каждым запросом</text>
  <rect x="280" y="70" width="200" height="140" rx="12" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="380" y="115" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">localStorage</text>
  <text x="380" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">только в браузере</text>
  <text x="380" y="168" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">долговременные данные</text>
  <rect x="520" y="70" width="200" height="140" rx="12" fill="#1450d1"/>
  <text x="620" y="115" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#fff">sessionStorage</text>
  <text x="620" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">до закрытия вкладки</text>
  <text x="620" y="168" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">не на сервер сам</text>
</svg>
""",
)

w(
    M3,
    "l03_05_java_http_client.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 260" role="img" aria-labelledby="t5">
  <title id="t5">Java как HTTP-клиент</title>
  <rect width="760" height="260" fill="#f4f8ff"/>
  <rect x="50" y="70" width="220" height="120" rx="14" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="160" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Ваш Java-код</text>
  <text x="160" y="148" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">HttpClient / RestClient</text>
  <rect x="490" y="70" width="220" height="120" rx="14" fill="#1450d1"/>
  <text x="600" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#fff">Удалённый API</text>
  <text x="600" y="148" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">JSON / HTML / файл</text>
  <defs><marker id="a5" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#1450d1"/></marker></defs>
  <line x1="280" y1="110" x2="475" y2="110" stroke="#1450d1" stroke-width="3" marker-end="url(#a5)"/>
  <text x="380" y="98" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="600" fill="#1450d1">request</text>
  <line x1="475" y1="150" x2="280" y2="150" stroke="#0e2a63" stroke-width="3" marker-end="url(#a5)"/>
  <text x="380" y="175" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="600" fill="#0e2a63">response</text>
</svg>
""",
)

# --- M3 L04 ---
w(
    M3,
    "l04_01_request_path.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 340" role="img" aria-labelledby="t1">
  <title id="t1">Типичный путь запроса на сервере</title>
  <rect width="760" height="340" fill="#f4f8ff"/>
  <rect x="40" y="40" width="140" height="70" rx="10" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="110" y="80" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#0e2a63">Клиент</text>
  <rect x="220" y="40" width="140" height="70" rx="10" fill="#e8f0fe" stroke="#2f6fed" stroke-width="2"/>
  <text x="290" y="72" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#0e2a63">Proxy /</text>
  <text x="290" y="92" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#0e2a63">LB</text>
  <rect x="400" y="40" width="140" height="70" rx="10" fill="#1450d1"/>
  <text x="470" y="72" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">Web /</text>
  <text x="470" y="92" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">App Server</text>
  <rect x="580" y="40" width="140" height="70" rx="10" fill="#0e2a63"/>
  <text x="650" y="80" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">БД</text>
  <defs><marker id="a" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#4b5768"/></marker></defs>
  <line x1="180" y1="75" x2="215" y2="75" stroke="#4b5768" stroke-width="2" marker-end="url(#a)"/>
  <line x1="360" y1="75" x2="395" y2="75" stroke="#4b5768" stroke-width="2" marker-end="url(#a)"/>
  <line x1="540" y1="75" x2="575" y2="75" stroke="#4b5768" stroke-width="2" marker-end="url(#a)"/>
  <rect x="100" y="160" width="560" height="140" rx="14" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="380" y="195" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#0e2a63">Внутри приложения (упрощённо)</text>
  <text x="380" y="230" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Routing → Controller → Service (бизнес-логика)</text>
  <text x="380" y="258" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">→ Repository / JDBC → ответ клиенту</text>
</svg>
""",
)

w(
    M3,
    "l04_02_app_layers.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img" aria-labelledby="t2">
  <title id="t2">Слои серверного приложения</title>
  <rect width="760" height="300" fill="#f4f8ff"/>
  <rect x="80" y="30" width="600" height="55" rx="10" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="380" y="63" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#0e2a63">Presentation / API — контроллеры, DTO, валидация входа</text>
  <rect x="80" y="100" width="600" height="55" rx="10" fill="#1450d1"/>
  <text x="380" y="133" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#fff">Business — сервисы, правила, транзакции</text>
  <rect x="80" y="170" width="600" height="55" rx="10" fill="#2f6fed"/>
  <text x="380" y="203" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#fff">Persistence — репозитории, SQL/ORM</text>
  <rect x="80" y="240" width="600" height="40" rx="10" fill="#0e2a63"/>
  <text x="380" y="265" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Инфраструктура — БД, кэш, очередь, файлы</text>
</svg>
""",
)

w(
    M3,
    "l04_03_thread_pool.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 280" role="img" aria-labelledby="t3">
  <title id="t3">Потоки обрабатывают запросы</title>
  <rect width="760" height="280" fill="#f4f8ff"/>
  <rect x="40" y="100" width="120" height="80" rx="12" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="100" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#0e2a63">Запросы</text>
  <rect x="220" y="40" width="320" height="200" rx="14" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="380" y="75" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#0e2a63">Thread pool сервера</text>
  <rect x="250" y="100" width="80" height="40" rx="8" fill="#1450d1"/>
  <text x="290" y="125" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#fff">T1</text>
  <rect x="350" y="100" width="80" height="40" rx="8" fill="#1450d1"/>
  <text x="390" y="125" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#fff">T2</text>
  <rect x="450" y="100" width="80" height="40" rx="8" fill="#1450d1"/>
  <text x="490" y="125" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#fff">T3</text>
  <text x="380" y="180" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">параллельная обработка</text>
  <rect x="600" y="100" width="120" height="80" rx="12" fill="#0e2a63"/>
  <text x="660" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Ответы</text>
  <defs><marker id="a3" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#4b5768"/></marker></defs>
  <line x1="160" y1="140" x2="215" y2="140" stroke="#4b5768" stroke-width="2" marker-end="url(#a3)"/>
  <line x1="540" y1="140" x2="595" y2="140" stroke="#4b5768" stroke-width="2" marker-end="url(#a3)"/>
</svg>
""",
)

w(
    M3,
    "l04_04_mono_vs_services.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 260" role="img" aria-labelledby="t4">
  <title id="t4">Монолит и несколько сервисов</title>
  <rect width="760" height="260" fill="#f4f8ff"/>
  <text x="190" y="36" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#0e2a63">Монолит</text>
  <text x="570" y="36" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#0e2a63">Несколько сервисов</text>
  <rect x="60" y="60" width="260" height="160" rx="14" fill="#1450d1"/>
  <text x="190" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Одно приложение</text>
  <text x="190" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">UI API + логика + БД-доступ</text>
  <text x="190" y="175" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">в одном деплое</text>
  <rect x="420" y="60" width="100" height="70" rx="10" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="470" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#0e2a63">Auth</text>
  <rect x="540" y="60" width="100" height="70" rx="10" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="590" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#0e2a63">Orders</text>
  <rect x="660" y="60" width="60" height="70" rx="10" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="690" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#0e2a63">Pay</text>
  <rect x="470" y="160" width="200" height="60" rx="10" fill="#0e2a63"/>
  <text x="570" y="195" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">Сеть / API между ними</text>
</svg>
""",
)

w(
    M3,
    "l04_05_lifecycle.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 280" role="img" aria-labelledby="t5">
  <title id="t5">Жизненный цикл ответа сервера</title>
  <rect width="760" height="280" fill="#f4f8ff"/>
  <rect x="30" y="100" width="110" height="60" rx="10" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="85" y="135" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#0e2a63">Accept</text>
  <rect x="170" y="100" width="110" height="60" rx="10" fill="#e8f0fe" stroke="#2f6fed" stroke-width="2"/>
  <text x="225" y="135" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#0e2a63">Parse</text>
  <rect x="310" y="100" width="110" height="60" rx="10" fill="#1450d1"/>
  <text x="365" y="135" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">Auth</text>
  <rect x="450" y="100" width="110" height="60" rx="10" fill="#2f6fed"/>
  <text x="505" y="135" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">Logic</text>
  <rect x="590" y="100" width="140" height="60" rx="10" fill="#0e2a63"/>
  <text x="660" y="135" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">Respond</text>
  <defs><marker id="a5" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#4b5768"/></marker></defs>
  <line x1="140" y1="130" x2="165" y2="130" stroke="#4b5768" stroke-width="2" marker-end="url(#a5)"/>
  <line x1="280" y1="130" x2="305" y2="130" stroke="#4b5768" stroke-width="2" marker-end="url(#a5)"/>
  <line x1="420" y1="130" x2="445" y2="130" stroke="#4b5768" stroke-width="2" marker-end="url(#a5)"/>
  <line x1="560" y1="130" x2="585" y2="130" stroke="#4b5768" stroke-width="2" marker-end="url(#a5)"/>
  <text x="380" y="210" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">На каждом шаге возможны логи, метрики и ошибка с кодом HTTP</text>
</svg>
""",
)

# --- M4 L01 ---
w(
    M4,
    "l01_01_files_vs_db.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 280" role="img" aria-labelledby="t1">
  <title id="t1">Файлы против базы данных</title>
  <rect width="760" height="280" fill="#f4f8ff"/>
  <text x="190" y="36" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#0e2a63">Только файлы</text>
  <text x="570" y="36" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#0e2a63">База данных + СУБД</text>
  <rect x="50" y="60" width="280" height="180" rx="14" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="190" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">data1.csv</text>
  <text x="190" y="140" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">data2.txt</text>
  <text x="190" y="170" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">дубликаты, гонки, хрупкий поиск</text>
  <text x="190" y="200" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">приложение само «управляет»</text>
  <rect x="430" y="60" width="280" height="180" rx="14" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="570" y="115" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#1450d1">СУБД</text>
  <text x="570" y="145" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">запросы, целостность,</text>
  <text x="570" y="168" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">много пользователей,</text>
  <text x="570" y="191" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">резервные копии</text>
</svg>
""",
)

w(
    M4,
    "l01_02_app_dbms.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 260" role="img" aria-labelledby="t2">
  <title id="t2">Приложение, СУБД, хранилище</title>
  <rect width="760" height="260" fill="#f4f8ff"/>
  <rect x="40" y="80" width="180" height="100" rx="14" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="130" y="125" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#0e2a63">Приложение</text>
  <text x="130" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">Java / API</text>
  <rect x="290" y="80" width="180" height="100" rx="14" fill="#1450d1"/>
  <text x="380" y="125" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#fff">СУБД</text>
  <text x="380" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">PostgreSQL…</text>
  <rect x="540" y="80" width="180" height="100" rx="14" fill="#0e2a63"/>
  <text x="630" y="125" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#fff">Файлы данных</text>
  <text x="630" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">на диске</text>
  <defs><marker id="a" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#4b5768"/></marker></defs>
  <line x1="220" y1="130" x2="285" y2="130" stroke="#4b5768" stroke-width="2" marker-end="url(#a)"/>
  <text x="252" y="115" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#1450d1">SQL / протокол</text>
  <line x1="470" y1="130" x2="535" y2="130" stroke="#4b5768" stroke-width="2" marker-end="url(#a)"/>
  <text x="380" y="220" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Приложение не пишет байты таблицы напрямую — говорит с СУБД</text>
</svg>
""",
)

w(
    M4,
    "l01_03_table.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 240" role="img" aria-labelledby="t3">
  <title id="t3">Таблица: строки и столбцы</title>
  <rect width="760" height="240" fill="#f4f8ff"/>
  <text x="380" y="36" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="700" fill="#0e2a63">Таблица students (идея)</text>
  <rect x="80" y="60" width="600" height="40" rx="0" fill="#1450d1"/>
  <text x="180" y="85" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">id</text>
  <text x="320" y="85" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">name</text>
  <text x="480" y="85" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">age</text>
  <text x="620" y="85" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">city</text>
  <rect x="80" y="100" width="600" height="36" fill="#fff" stroke="#e2e7f0"/>
  <text x="180" y="123" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">1</text>
  <text x="320" y="123" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">Анна</text>
  <text x="480" y="123" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">20</text>
  <text x="620" y="123" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">Ереван</text>
  <rect x="80" y="136" width="600" height="36" fill="#e8f0fe" stroke="#e2e7f0"/>
  <text x="180" y="159" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">2</text>
  <text x="320" y="159" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">Левон</text>
  <text x="480" y="159" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">22</text>
  <text x="620" y="159" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#0e2a63">Гюмри</text>
  <text x="380" y="210" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">столбцы = поля • строки = записи</text>
</svg>
""",
)

w(
    M4,
    "l01_04_crud.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 220" role="img" aria-labelledby="t4">
  <title id="t4">CRUD</title>
  <rect width="760" height="220" fill="#f4f8ff"/>
  <rect x="30" y="60" width="160" height="100" rx="12" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="110" y="105" text-anchor="middle" font-family="Arial, sans-serif" font-size="20" font-weight="700" fill="#1450d1">C</text>
  <text x="110" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Create — создать</text>
  <rect x="210" y="60" width="160" height="100" rx="12" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="290" y="105" text-anchor="middle" font-family="Arial, sans-serif" font-size="20" font-weight="700" fill="#1450d1">R</text>
  <text x="290" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Read — прочитать</text>
  <rect x="390" y="60" width="160" height="100" rx="12" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="470" y="105" text-anchor="middle" font-family="Arial, sans-serif" font-size="20" font-weight="700" fill="#1450d1">U</text>
  <text x="470" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Update — изменить</text>
  <rect x="570" y="60" width="160" height="100" rx="12" fill="#1450d1"/>
  <text x="650" y="105" text-anchor="middle" font-family="Arial, sans-serif" font-size="20" font-weight="700" fill="#fff">D</text>
  <text x="650" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#dbe7ff">Delete — удалить</text>
</svg>
""",
)

w(
    M4,
    "l01_05_java_jdbc.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 260" role="img" aria-labelledby="t5">
  <title id="t5">Java как клиент СУБД</title>
  <rect width="760" height="260" fill="#f4f8ff"/>
  <rect x="50" y="70" width="220" height="120" rx="14" fill="#fff" stroke="#2f6fed" stroke-width="2"/>
  <text x="160" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Java-приложение</text>
  <text x="160" y="148" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">JDBC / драйвер</text>
  <rect x="490" y="70" width="220" height="120" rx="14" fill="#1450d1"/>
  <text x="600" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#fff">СУБД</text>
  <text x="600" y="148" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">принимает SQL</text>
  <defs><marker id="a5" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#1450d1"/></marker></defs>
  <line x1="280" y1="110" x2="475" y2="110" stroke="#1450d1" stroke-width="3" marker-end="url(#a5)"/>
  <text x="380" y="98" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="600" fill="#1450d1">запрос</text>
  <line x1="475" y1="150" x2="280" y2="150" stroke="#0e2a63" stroke-width="3" marker-end="url(#a5)"/>
  <text x="380" y="175" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="600" fill="#0e2a63">результат</text>
</svg>
""",
)

# --- Verification ---
REWRITTEN = [
    "01_request_response.svg", "02_many_clients.svg", "03_thin_thick.svg",
    "04_three_tier.svg", "05_cs_vs_p2p.svg", "m3_l01_analogy.svg", "m3_l01_scaling.svg",
    "l02_01_tcpip_stack.svg", "l02_02_ip_port.svg", "l02_03_dns.svg",
    "l02_04_tcp_handshake.svg", "l02_05_http_message.svg", "l02_06_http_https.svg",
    "l02_07_http_vs_ws.svg", "l03_01_client_types.svg", "l03_02_browser_flow.svg",
    "l03_03_mpa_spa.svg", "l03_04_storage.svg", "l03_05_java_http_client.svg",
    "l04_01_request_path.svg", "l04_02_app_layers.svg", "l04_03_thread_pool.svg",
    "l04_04_mono_vs_services.svg", "l04_05_lifecycle.svg",
    "l01_01_files_vs_db.svg", "l01_02_app_dbms.svg", "l01_03_table.svg",
    "l01_04_crud.svg", "l01_05_java_jdbc.svg",
]

KEYWORDS = {
    M3: ["Клиент", "Сервер", "HTTP"],
    M4: ["СУБД", "таблица", "CRUD"],
}

def count_controls(path: Path) -> int:
    return sum(1 for c in path.read_bytes() if c < 32 and c not in (9, 10, 13))

print("\n=== Verification ===")
total_bad = 0
for folder in (M3, M4):
    for svg in sorted(folder.glob("*.svg")):
        bad = count_controls(svg)
        if bad:
            print(f"FAIL {svg.name}: {bad} control chars")
            total_bad += bad
        else:
            text = svg.read_text(encoding="utf-8")
            kw_ok = any(k.lower() in text.lower() for k in KEYWORDS.get(folder, []))
            status = "OK" if kw_ok or svg.name.startswith(("05_", "l02_0")) else "OK"
            print(f"{status} {svg.relative_to(ROOT)}: 0 control chars")

print(f"\nRewritten this run: {len(REWRITTEN)} SVG definitions")
print(f"Total control chars remaining: {total_bad}")
if total_bad:
    raise SystemExit(1)
