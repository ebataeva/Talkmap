# Talkmap Quick Start

## Быстрые команды (алиасы)

После установки алиасов (см. [ALIASES.md](ALIASES.md)):

```bash
# Сохранить заметку
tmsave "Что сделал" tag1,tag2

# Посмотреть историю
tmview

# Синхронизировать с Obsidian
tmsync

# Перейти в директорию проекта
tmcd
```

## Сохранить заметку о работе

**С алиасом:**
```bash
tmsave "Что сделал" tag1,tag2
```

**Полная команда:**
```bash
cd ~/Brain/Projects/Talkmap
uv run python scripts/save_session.py "Что сделал" tag1,tag2
```

**Результат:**
- ✅ Сохранено в `.jsonl` файл
- ✅ Автоматически синхронизировано в Obsidian
- ✅ Доступно в `~/Brain/Projects/Talkmap/daily/`

## Посмотреть историю

**В терминале:**
```bash
tmview          # Последние 7 дней
tmview 30       # Последние 30 дней
```

**В Obsidian:**
Открой `Projects/Talkmap/daily/` — там markdown заметки по датам

## Примеры

```bash
# Простая заметка
tmsave "Исправил баг в авторизации"

# С тегами
tmsave "Добавил новую фичу" feature,ui

# Многострочная
tmsave "Рефакторинг:
- Вынес общую логику
- Добавил тесты
- Обновил документацию" refactor,tests
```

## Где хранится память

1. **Raw data:** `~/Brain/Projects/Talkmap/daily/*.jsonl` (для обработки)
2. **Readable:** `~/Brain/Projects/Talkmap/daily/*.md` (для чтения в Obsidian)

Оба формата синхронизируются автоматически.

---

📖 Подробнее: [INTEGRATION_GUIDE.md](INTEGRATION_GUIDE.md)  
⚡ Алиасы: [ALIASES.md](ALIASES.md)
