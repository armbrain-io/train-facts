# Pictures for the railroad news stories

- `pictures-found.csv`: one row per picture, keyed to a story by `id` (from `../batch-NN.csv`).
- `searched.csv`: every story looked up, with what came of it.
- `download_ok_pictures.py`: saves the usable pictures into `files/`.

`use_status`: **OK** (public domain, CC0, CC BY), **OK, SHARE-ALIKE** (CC BY-SA), **DO NOT USE** (anything else or unclear; links only, never download).

`match`: `event` (shows the event itself), `place`, `train` (the engine, cars or line), `people`.

Licenses are as worded on the picture's page on the date in `checked_on`. CC BY and CC BY-SA pictures need the `credit_line` shown with them.

`CREDITS.md` lists each usable picture with its license, rights holder, credit line and page.

Image files are not in this folder yet. To fetch them (usable ones only):

    python3 railroad-news/pictures/download_ok_pictures.py
