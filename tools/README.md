# tools

Python-скрипты для сборки (Windows, пути рассчитаны на `%APPDATA%\.minecraft-darkrpg` и `%USERPROFILE%\.opencode\plan`; при переносе поправьте пути в начале файлов).

- `validate_pack.py` — проверка функций датапака, пресетов Easy NPC, торговли, рецептов, квестов, конфигов.
- `deep_check2.py` — углублённая проверка синтаксиса команд, селекторов (включая `y/dy`), NBT и т.д.
- `gen_books.py` — генератор книг (сейчас без разбиения страниц — см. ROADMAP).
- `gen_buyer.py` — генератор скупщика и таблицы цен.
- `make_backup.py` — сборка `DarkRPG_Backup_*.zip`.
- `gen_cities_v2.py`, `fix_audit.py`, `fix_bank_capitals.py`, `gen_hub_compact.py` — история генерации/правок столиц, хаба и аудита.
