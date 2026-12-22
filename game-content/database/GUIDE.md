# Game database

```
python3 game-content/database/build_db.py      # writes game-content/database/train_facts.db
python3 game-content/database/test_db.py       # builds into a temp file and tests it
```

Only Python's standard library is needed. The `.db` file is not committed: build it after pulling.

- One table per kind of CSV, named `<folder>_<kind>`, e.g. `railroad_news_events`, `railroad_news_facts`, `engines_and_cars_events`. Every row carries `source_file` and `source_status`.
- `cards`, `card_choices`, `articles`, `storylines`, `storyline_chapters`, `findings` from game-content.
- View `playable`: each news record with its card and article.

```
sqlite3 game-content/database/train_facts.db "select event_date, title from cards order by event_date limit 5"
```

To add a new kind of content, add a loader in `build_db.py` and a test in `test_db.py`.
