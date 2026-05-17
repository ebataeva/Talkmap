# Talkmap Command Aliases

## Установка

Алиасы автоматически добавлены в `~/.zshrc`. Чтобы активировать в текущей сессии:

```bash
source ~/.zshrc
```

## Доступные команды

### `tmsave` — Сохранить заметку
```bash
tmsave "Описание работы" tag1,tag2
```

**Примеры:**
```bash
tmsave "Исправил баг в авторизации" bug,auth
tmsave "Добавил новую фичу"
tmsave "Рефакторинг кода" refactor
```

### `tmview` — Посмотреть историю
```bash
# Последние 7 дней
tmview

# Последние 30 дней
tmview 30
```

### `tmsync` — Синхронизировать с Obsidian
```bash
# Последние 7 дней
tmsync

# Последние 30 дней
tmsync 30
```

### `tmcd` — Перейти в директорию проекта
```bash
tmcd
```

## Полные команды (если алиасы не работают)

```bash
cd ~/Brain/Projects/Talkmap
uv run python scripts/save_session.py "текст" tags
uv run python scripts/view_memory.py
uv run python scripts/sync_to_obsidian.py
```

---

**Совет:** После установки перезапусти терминал или выполни `source ~/.zshrc`
