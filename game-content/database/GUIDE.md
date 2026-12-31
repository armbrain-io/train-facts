# Game database

```
python3 game-content/database/build_db.py             # writes game-content/database/train_facts.db
python3 game-content/database/build_db.py out/my.db   # or any other path
python3 game-content/database/test_db.py              # builds into a temp folder and tests it
```

Only Python's standard library is needed. The `.db` file is not committed: build it after pulling.

Missing, empty or broken files do not stop the build. Each problem is printed as `PROBLEM` and kept in the table `load_problems`.

`test_db.py` fails if the build is wrong, or if a card, article or storyline points at a news record that does not exist. Other faults in the data are printed as `DATA WARNING` and do not fail it.

## Tables

One table per kind of batch CSV, named `<folder>_<kind>`. The main `batch-NN.csv` is `events`. A new kind of batch file gets its table without any code change.

| Folder | Tables |
|---|---|
| railroad-news | `railroad_news_` + `events`, `facts`, `reports`, `pictures`, `writing_notes`, `check` |
| railroad-news lookups | `railroad_news_index_` + `classification`, `companies`, `people`, `places`, `problems`, `locations`; `railroad_news_pictures_found` |
| engines-and-cars | `engines_and_cars_` + `events` (the engines and cars), `facts`, `pictures`, `build_notes`, `check`, `index` |
| people-and-rivals | `people_and_rivals_` + `people`, `companies`, `deals`, `facts`, `pictures`, `character_notes` (no `events`) |
| railroad-towns | `railroad_towns_` + `events` (the stations), `facts`, `pictures`, `build_notes`, `routes` |
| railroad-towns/station-research | `railroad_towns_station_research_` + `events`, `facts`, `photos`, `build_notes`, `check` |
| money-and-cargo | `money_and_cargo_` + `accounts`, `costs`, `facts`, `fares`, `game_notes`, `rates`, `shipments`, `wages`, `check` (no `events`) |
| game-content | `cards`, `card_choices`, `articles`, `storylines`, `storyline_chapters`, `findings` |
| the build itself | `load_problems` |

View `playable`: one row for each news record, with its card and article (empty if not written yet). `card_stale` or `article_stale` is 1 if the record changed after the card or article was written.
`playable.latitude` and `playable.longitude` use the news record's own coordinates when it has them, and otherwise the coordinates from `railroad_news_index_locations`.
That lookup is built by `railroad-news/tools/place_stories.py` from the GeoNames cities list (https://www.geonames.org/), which is used under Creative Commons Attribution 4.0 (https://creativecommons.org/licenses/by/4.0/).

Not loaded: templates, plans, leads, progress files and decisions.

## Things to know

- Every row carries `source_file` and `source_status`. Status is `checked` only if that exact batch's progress file says done. Lookup rows take the status of the batch or record they name, otherwise `unchecked`. Cards, articles and storylines keep the status written in them.
- Rows from batch files also carry `batch`. **Join engine tables on `id` and `batch`**: `batch-01` and `batch-001` are different batches, and they use some of the same ids for different engines.
- Column names are lower case with `_` for spaces (`old value` becomes `old_value`). Empty cells are NULL.
- CSV values are text, as written (`killed` can be `at least 4`). Use `cast(killed as integer)` to compare numbers.
- `cards.event_date` is the card's `date`. `storyline_chapters.chapter_order` is the chapter's `order`. Lists such as `storylines.record_ids` are JSON text.

## Find rows by plain words

```
python3 game-content/database/search.py passenger fares
python3 game-content/database/search.py --checked --table money_and_cargo_fares 1861 local
```

It lists the rows that hold every word, in any order and any column except `source_file`. Only the database itself takes SQL: `sqlite3 train_facts.db "passenger fares"` gives a syntax error.

## Example queries

Run them with `sqlite3 game-content/database/train_facts.db "..."`, or with Python's `sqlite3` module.

```sql
-- 1. Records ready to play: card and article written, and both up to date
select event_date, place, card_title, headline from playable
where card_stale = 0 and article_stale = 0 and event_date is not null order by event_date;

-- 2. A storyline chapter by chapter
select s.title, h.chapter_order, e.event_date, h.beat
from storylines s join storyline_chapters h using (storyline_id)
join railroad_news_events e on e.id = h.record_id
order by s.storyline_id, h.chapter_order;

-- 3. Top speeds of checked engines, with the source
select e.name, e.first_built, f.value, f.unit, f.source_link
from engines_and_cars_events e join engines_and_cars_facts f on f.id = e.id and f.batch = e.batch
where e.source_status = 'checked' and f.field = 'top_speed';

-- 4. What is still to write, by country
select country, count(*) as records, count(card_id) as cards, count(article_id) as articles
from playable group by country order by records desc;
```

To add a new kind of content, add a loader in `build_db.py` and a test in `test_db.py`.
