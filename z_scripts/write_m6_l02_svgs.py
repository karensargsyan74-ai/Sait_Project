# -*- coding: utf-8 -*-
"""Write M6 L02 Creational Design Patterns SVG diagrams (clean UTF-8)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "lessons" / "006 Design Patterns" / "RU" / "images"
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
    "l02_01_why.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="28" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Зачем порождающие паттерны</text>
  <rect x="40" y="55" width="300" height="180" rx="12" fill="#fff" stroke="#c0392b" stroke-width="2"/>
  <text x="190" y="95" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#c0392b">new везде</text>
  <text x="70" y="135" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">жёсткая связь с классом</text>
  <text x="70" y="160" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">сложно подменить в тестах</text>
  <text x="70" y="185" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">дубли логики создания</text>
  <rect x="420" y="55" width="300" height="180" rx="12" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="570" y="95" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#1450d1">Контроль создания</text>
  <text x="450" y="135" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">зависимость от абстракции</text>
  <text x="450" y="160" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">единое место правил</text>
  <text x="450" y="185" font-family="Arial, sans-serif" font-size="12" fill="#0e2a63">гибкая конфигурация</text>
  <text x="380" y="270" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Creational: отделить «что нужно» от «как именно создаём»</text>
</svg>
""",
)

w(
    "l02_02_factory_method.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="28" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Factory Method</text>
  <rect x="60" y="60" width="200" height="100" rx="10" fill="#1450d1"/>
  <text x="160" y="105" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Creator</text>
  <text x="160" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">factoryMethod()</text>
  <path d="M270 110 H320" stroke="#0e2a63" stroke-width="2"/>
  <polygon points="320,104 335,110 320,116" fill="#0e2a63"/>
  <rect x="340" y="60" width="180" height="100" rx="10" fill="#0e2a63"/>
  <text x="430" y="115" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Product</text>
  <rect x="80" y="190" width="160" height="60" rx="8" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="160" y="225" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#0e2a63">ConcreteCreator</text>
  <rect x="360" y="190" width="140" height="60" rx="8" fill="#e8f0fe" stroke="#0e2a63" stroke-width="2"/>
  <text x="430" y="225" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#0e2a63">ConcreteProduct</text>
  <text x="600" y="150" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">подкласс</text>
  <text x="600" y="170" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">решает,</text>
  <text x="600" y="190" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">что создать</text>
</svg>
""",
)

w(
    "l02_03_abstract_factory.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="28" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Abstract Factory — семейства объектов</text>
  <rect x="50" y="55" width="200" height="80" rx="10" fill="#1450d1"/>
  <text x="150" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">AbstractFactory</text>
  <rect x="40" y="160" width="100" height="70" rx="8" fill="#0e2a63"/>
  <text x="90" y="200" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" font-weight="700" fill="#fff">WinFactory</text>
  <rect x="160" y="160" width="100" height="70" rx="8" fill="#2f6fed"/>
  <text x="210" y="200" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" font-weight="700" fill="#fff">MacFactory</text>
  <rect x="320" y="70" width="160" height="55" rx="8" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="400" y="102" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#0e2a63">Button</text>
  <rect x="500" y="70" width="160" height="55" rx="8" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="580" y="102" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#0e2a63">Checkbox</text>
  <rect x="320" y="160" width="160" height="55" rx="8" fill="#1450d1"/>
  <text x="400" y="192" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" font-weight="700" fill="#fff">WinButton</text>
  <rect x="500" y="160" width="160" height="55" rx="8" fill="#1450d1"/>
  <text x="580" y="192" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" font-weight="700" fill="#fff">WinCheckbox</text>
  <text x="380" y="260" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Одна фабрика выдаёт согласованный набор продуктов одной «темы»</text>
</svg>
""",
)

w(
    "l02_04_builder.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="28" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Builder — пошаговая сборка</text>
  <rect x="40" y="80" width="120" height="70" rx="10" fill="#e8f0fe" stroke="#1450d1" stroke-width="2"/>
  <text x="100" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#0e2a63">Director</text>
  <path d="M170 115 H210" stroke="#0e2a63" stroke-width="2"/>
  <rect x="220" y="70" width="200" height="90" rx="10" fill="#1450d1"/>
  <text x="320" y="105" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Builder</text>
  <text x="320" y="130" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">stepA / stepB / build</text>
  <path d="M430 115 H470" stroke="#0e2a63" stroke-width="2"/>
  <rect x="480" y="70" width="220" height="90" rx="10" fill="#0e2a63"/>
  <text x="590" y="115" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="700" fill="#fff">Product</text>
  <text x="380" y="210" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Много опциональных параметров → fluent API вместо телескопических конструкторов</text>
  <text x="380" y="245" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#4b5768">В Java часто: builder().x().y().build() (Lombok, records + ручной builder)</text>
</svg>
""",
)

w(
    "l02_05_singleton_proto.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 300" role="img">
  <rect width="760" height="300" fill="#f4f8ff"/>
  <text x="380" y="28" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Singleton и Prototype</text>
  <rect x="40" y="55" width="320" height="180" rx="12" fill="#1450d1"/>
  <text x="200" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Singleton</text>
  <text x="200" y="135" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">один экземпляр</text>
  <text x="200" y="160" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">глобальная точка доступа</text>
  <text x="200" y="190" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#fff">осторожно с тестами и DI</text>
  <rect x="400" y="55" width="320" height="180" rx="12" fill="#0e2a63"/>
  <text x="560" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="#fff">Prototype</text>
  <text x="560" y="135" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">копия готового объекта</text>
  <text x="560" y="160" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#dbe7ff">clone / copy</text>
  <text x="560" y="190" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#fff">дорогое создание → копируем</text>
  <text x="380" y="270" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Два разных ответа: «один навсегда» vs «много похожих из образца»</text>
</svg>
""",
)

w(
    "l02_06_choose.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 320" role="img">
  <rect width="760" height="320" fill="#f4f8ff"/>
  <text x="380" y="28" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#0e2a63">Как выбрать creational-паттерн</text>
  <rect x="30" y="50" width="130" height="200" rx="10" fill="#1450d1"/>
  <text x="95" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">Factory</text>
  <text x="95" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">Method</text>
  <text x="95" y="160" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">тип решает</text>
  <text x="95" y="180" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">подкласс</text>
  <rect x="175" y="50" width="130" height="200" rx="10" fill="#0e2a63"/>
  <text x="240" y="100" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">Abstract</text>
  <text x="240" y="120" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">Factory</text>
  <text x="240" y="160" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">семейства</text>
  <text x="240" y="180" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">продуктов</text>
  <rect x="320" y="50" width="130" height="200" rx="10" fill="#2f6fed"/>
  <text x="385" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">Builder</text>
  <text x="385" y="160" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">сложный</text>
  <text x="385" y="180" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">объект</text>
  <rect x="465" y="50" width="130" height="200" rx="10" fill="#1450d1"/>
  <text x="530" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#fff">Prototype</text>
  <text x="530" y="160" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">копия из</text>
  <text x="530" y="180" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#dbe7ff">образца</text>
  <rect x="610" y="50" width="120" height="200" rx="10" fill="#e8f0fe" stroke="#c0392b" stroke-width="2"/>
  <text x="670" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="#c0392b">Singleton</text>
  <text x="670" y="160" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">редко;</text>
  <text x="670" y="180" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#4b5768">часто DI</text>
  <text x="380" y="290" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#4b5768">Сначала потребность — потом имя паттерна</text>
</svg>
""",
)
