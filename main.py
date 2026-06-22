#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Скрипт создаёт структуру папок и шаблонные файлы для all-dpi-bypass-travel
"""

from pathlib import Path
import sys

# Список стран
COUNTRIES = [
    # Балканы
    "serbia", "montenegro", "bosnia", "north-macedonia", "albania",
    "bulgaria", "romania", "croatia", "slovenia",
    # Кавказ и СНГ
    "georgia", "armenia", "kazakhstan", "uzbekistan", "kyrgyzstan", "moldova",
    # Турция и Ближний Восток
    "turkey", "uae", "cyprus", "israel", "jordan", "lebanon",
    # Азия
    "thailand", "vietnam", "indonesia", "malaysia", "philippines",
    "sri-lanka", "cambodia", "china", "japan", "south-korea", "singapore",
    # Европа
    "portugal", "spain", "italy", "greece", "malta", "czechia", "poland",
    "hungary", "germany", "netherlands", "belgium", "france", "uk",
    "ireland", "norway", "sweden", "denmark", "finland",
    # Латинская Америка
    "argentina", "brazil", "uruguay", "paraguay", "chile", "colombia", "peru", "mexico",
    # Африка
    "egypt", "morocco", "tunisia", "south-africa", "mauritius",
    # Океания
    "australia", "new-zealand"
]

# Шаблоны файлов
TEMPLATES = {
    "README.md": "Общая информация",
    "visas.md": "Визы и ВНЖ",
    "housing.md": "Жильё и аренда",
    "work.md": "Работа и рынок труда",
    "medicine.md": "Медицина и страховка",
    "language.md": "Язык и интеграция",
    "cost-of-living.md": "Стоимость жизни",
    "community.md": "Сообщество релокантов",
    "banking.md": "Банки и финансы",
    "internet.md": "Интернет и мобильная связь",
    "pros-cons.md": "Плюсы и минусы"
}

# Дополнительные папки
ADDITIONAL_FOLDERS = ["resources", "tools", "checklists", "stories"]


def generate_template_content(filename: str, title: str, country: str) -> str:
    """Генерирует содержимое шаблонного файла"""
    return f"""# {title} — {country}

> TODO: Заполнить на основе личного опыта или проверенных источников.

---

## Обзор

- **Страна:** {country}
- **Файл:** {filename}
- **Актуальность:** YYYY-MM

---

## Основная информация

...

---

## Полезные ссылки

- ...
"""


def create_structure():
    """Создаёт структуру папок и файлов"""
    base_path = Path("./countries")
    
    print("=" * 50)
    print("  Создание структуры all-dpi-bypass-travel")
    print("=" * 50)
    print()
    
    created_dirs = 0
    created_files = 0
    
    # Создаём папки стран
    for country in COUNTRIES:
        country_path = base_path / country
        
        if not country_path.exists():
            country_path.mkdir(parents=True, exist_ok=True)
            created_dirs += 1
            print(f"[DIR]  {country}")
        else:
            print(f"[DIR]  {country} (уже есть)")
        
        # Создаём шаблонные файлы
        for filename, title in TEMPLATES.items():
            file_path = country_path / filename
            
            if not file_path.exists():
                content = generate_template_content(filename, title, country)
                file_path.write_text(content, encoding="utf-8")
                created_files += 1
    
    # Создаём дополнительные папки
    for folder in ADDITIONAL_FOLDERS:
        folder_path = Path(folder)
        
        if not folder_path.exists():
            folder_path.mkdir(parents=True, exist_ok=True)
            created_dirs += 1
            print(f"[DIR]  {folder}")
            
            # Создаём .gitkeep
            gitkeep = folder_path / ".gitkeep"
            if not gitkeep.exists():
                gitkeep.write_text("", encoding="utf-8")
                created_files += 1
    
    print()
    print("=" * 50)
    print("  Готово!")
    print(f"  Папок создано: {created_dirs}")
    print(f"  Файлов создано: {created_files}")
    print("=" * 50)
    print()
    print("Следующие шаги:")
    print("  1. git add .")
    print("  2. git commit -m 'add country structure'")
    print("  3. git push")


if __name__ == "__main__":
    try:
        create_structure()
    except Exception as e:
        print(f"Ошибка: {e}", file=sys.stderr)
        sys.exit(1)