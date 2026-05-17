# Talkmap Memory System

**Создано:** 2026-05-17

## Структура

```
Talkmap/
├── daily/                  # Файлы памяти (.jsonl)
├── knowledge/              # База знаний (для будущего)
│   ├── concepts/           # Концепции
│   └── connections/        # Связи
├── scripts/                # Скрипты
│   ├── config.py           # Конфигурация
│   ├── save_session.py     # Ручное сохранение + авто-синк
│   ├── view_memory.py      # Просмотр памяти
│   ├── sync_to_obsidian.py # Синхронизация с Obsidian
│   └── auto_sync.py        # Хук авто-синхронизации
└── README.md
```

## Интеграция с Obsidian

Система автоматически синхронизирует записи в Obsidian vault:
- **Локация:** `~/Brain/Projects/Talkmap/daily/`
- **Формат:** Markdown заметки с тегами и временными метками
- **Авто-синк:** При каждом сохранении через `save_session.py`

### Ручная синхронизация

```bash
# Синхронизировать последние 7 дней
uv run python scripts/sync_to_obsidian.py

# Синхронизировать последние 30 дней
uv run python scripts/sync_to_obsidian.py 30
```

## Использование

### Сохранить заметку

```bash
cd ~/Brain/Projects/Talkmap
uv run python scripts/save_session.py "Описание того, что сделал" tag1,tag2
```

**Примеры:**

```bash
# Простая заметка
uv run python scripts/save_session.py "Настроил систему памяти для Talkmap"

# С тегами
uv run python scripts/save_session.py "Исправил баг в аутентификации" bug,auth

# Многострочная заметка
uv run python scripts/save_session.py "Добавил новую функцию:
- Поддержка markdown
- Экспорт в PDF
- Темная тема" feature,ui
```

### Посмотреть сохраненные заметки

```bash
# Последние 7 дней (по умолчанию)
uv run python scripts/view_memory.py

# Последние 30 дней
uv run python scripts/view_memory.py 30
```

### Посмотреть сырые данные

```bash
# Сегодняшний файл
cat ~/Brain/Projects/Talkmap/daily/$(date +%Y-%m-%d).jsonl

# Все файлы
ls -lh ~/Brain/Projects/Talkmap/daily/
```

## Установка зависимостей

```bash
cd ~/Brain/Projects/Talkmap
uv sync
```

## Формат данных

Каждая запись в `.jsonl` файле:

```json
{
  "timestamp": "2026-05-17T02:23:00.000000",
  "type": "manual_save",
  "content": "Описание работы",
  "tags": ["tag1", "tag2"],
  "project": "Talkmap"
}
```

## Будущие возможности

Когда будет настроен API ключ Anthropic:
- Автоматическая компиляция в knowledge base
- Извлечение концепций и связей
- Автоматическое сохранение при завершении сессий

---

**Режим:** Ручное сохранение (без API ключа)
