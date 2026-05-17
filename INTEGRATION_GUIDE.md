# Talkmap ↔ Obsidian Integration

## Что настроено

✅ **Автоматическая синхронизация** — каждое сохранение через `save_session.py` автоматически создаёт/обновляет markdown заметку в Obsidian
✅ **Daily notes** — записи группируются по датам в `~/Brain/Projects/Talkmap/daily/`
✅ **Теги и временные метки** — сохраняются в читаемом формате
✅ **Двойное хранение** — данные хранятся и в `.jsonl` (для обработки), и в `.md` (для чтения)

## Как использовать

### Сохранить заметку

```bash
cd ~/Brain/Projects/Talkmap
uv run python scripts/save_session.py "Что сделал" tag1,tag2
```

Автоматически:
1. Сохранит в `daily/2026-05-17.jsonl`
2. Синхронизирует в Obsidian `daily/2026-05-17.md`

### Ручная синхронизация

Если нужно пересинхронизировать старые записи:

```bash
# Последние 7 дней
uv run python scripts/sync_to_obsidian.py

# Последние 30 дней
uv run python scripts/sync_to_obsidian.py 30
```

## Структура в Obsidian

```
Brain/Projects/Talkmap/
├── README.md              # Главная страница проекта
├── SETUP_LOG.md          # Лог настройки
├── INTEGRATION_GUIDE.md  # Этот файл
└── daily/
    ├── 2026-05-17.md     # Заметки за день
    └── ...
```

## Формат заметок

```markdown
# Talkmap Daily — 2026-05-17

**Project:** Talkmap
**Date:** 2026-05-17

## Sessions

### 04:24:06 — manual_save

Описание работы

**Tags:** #setup #memory

---

[[Projects/Talkmap/README|← Back to Talkmap]]
```

## Следующие шаги

- [ ] Настроить автоматическую компиляцию в knowledge base (требует API ключ)
- [ ] Добавить извлечение концепций и связей
- [ ] Настроить хуки для автосохранения при завершении сессий Claude Code

---

**Статус:** ✅ Интеграция работает
**Дата:** 2026-05-17
