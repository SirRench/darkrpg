# tools

Python-скрипты для сборки (Windows; пути рассчитаны на `%APPDATA%\.minecraft-darkrpg` и `%USERPROFILE%\.opencode\plan`, при переносе поправьте пути в начале файлов).

## Актуальные (25.12.2026)
- `validate_pack.py` — статическая проверка датапака, JSON, функций, торговли, рецептов, квестов, конфигов (checkmark разрешён, Easy NPC не требуется).
- `gen_books.py` — генератор 23 книг (`books/give_all`, `books/spawn_library`, сундук и выдача в `camp/build`).
- `gen_quests.py` — генератор 8 глав FTB Quests (65 квестов): Обучение, Учебник авантюриста, Улучшение лагеря, Последняя гильдия, Три короны, Наследие ордена, Ice and Fire, Traveler's Backpack + порядок глав.
- `gen_mod_chapters.py` — генератор 12 модовых глав (56 квестов: 44 основных + 12 вводных «С чего начать»), сохраняет id глав/квестов.
- `gen_bountiful.py` — генератор 29 пулов Bountiful (12 профессий + общие).
- `gen_traders.py` — генератор 9 торговцев лагеря (`services/spawn_*`, `services/tick`) и обновление `load`/`systems/second`; Скупщик — `buyer/spawn_villager`.
- `gen_buyer.py` — генератор Скупщика и таблицы цен (`buyer/price_table`).
- `make_backup.py` — сборка `DarkRPG_Backup_*.zip`.
- `translate_rp.py` — помощник локализации ресурспака.

## Исторические / вспомогательные
- `deep_check2.py`, `deep_inventory.py` — углублённые проверки (частично про старые системы).
- `gen_cities_v2.py`, `fix_bank_capitals.py`, `gen_hub_compact.py`, `fix_audit.py` — история столиц/хаба/аудита; к текущей сборке не относятся.
