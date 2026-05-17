# Talkmap — Навигация по документации

## 🚀 Начало работы

1. **[QUICK_START.md](QUICK_START.md)** — Быстрый старт с примерами
2. **[ALIASES.md](ALIASES.md)** — Алиасы команд для терминала
3. **[FINAL_STATUS.md](FINAL_STATUS.md)** — Текущий статус системы

## 📚 Подробная документация

- **[INTEGRATION_GUIDE.md](INTEGRATION_GUIDE.md)** — Полное описание интеграции с Obsidian
- **[INTEGRATION_SUMMARY.md](INTEGRATION_SUMMARY.md)** — Что было сделано
- **[README.md](README.md)** — Общее описание проекта
- **[SETUP_LOG.md](SETUP_LOG.md)** — Лог первоначальной настройки

## ⚡ Быстрые команды

```bash
tmsave "текст" tags    # Сохранить заметку
tmview                 # Посмотреть историю
tmsync                 # Синхронизировать с Obsidian
tmcd                   # Перейти в проект
```

## 📁 Структура проекта

```
Talkmap/
├── daily/                      # Данные памяти
│   ├── *.jsonl                 # Raw data
│   └── *.md                    # Obsidian заметки
├── scripts/                    # Скрипты
│   ├── config.py               # Конфигурация
│   ├── save_session.py         # Сохранение + автосинк
│   ├── view_memory.py          # Просмотр
│   ├── sync_to_obsidian.py     # Синхронизация
│   └── auto_sync.py            # Хук
├── knowledge/                  # База знаний (будущее)
│   ├── concepts/
│   └── connections/
└── .claude/commands/           # Команды Claude Code
```

## 🎯 Основные возможности

✅ Автоматическая синхронизация с Obsidian  
✅ Теги и временные метки  
✅ Удобные алиасы команд  
✅ Двойное хранение (jsonl + markdown)  
✅ Просмотр истории за N дней  

## 📖 Где читать дальше

- Новичок? → [QUICK_START.md](QUICK_START.md)
- Нужны детали? → [INTEGRATION_GUIDE.md](INTEGRATION_GUIDE.md)
- Хочешь алиасы? → [ALIASES.md](ALIASES.md)
- Проверить статус? → [FINAL_STATUS.md](FINAL_STATUS.md)

---

**Последнее обновление:** 2026-05-17
