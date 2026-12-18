# Ukrainian 5- and 6-letter words (word lists for Wordle-style games)

Українські слова з 5 і 6 літер — готові списки для словесних ігор, кросвордів і генераторів.

| file | words | what |
|------|------:|------|
| `words-5.txt` / `words-5.json` | 25 993 | all valid 5-letter word forms (lowercase, Cyrillic only) |
| `words-6.txt` / `words-6.json` | 65 154 | all valid 6-letter word forms |
| `krokodyl-words.txt` / `.json` | 484 | curated nouns for charades / «Крокодил» (`easy` for kids, `hard` for adults); hand-picked, **CC0** |

- Source: Hunspell dictionary **uk_UA** (LibreOffice dictionaries / spell-uk project), expanded with its suffix rules.
- Only lowercase words (no proper names, no abbreviations), letters `а–я, є, і, ї, ґ`, no apostrophe and no hyphen.
- One word per line, UTF-8, sorted. JSON is a plain array.
- `build_words.py` regenerates the lists: `python3 build_words.py uk_UA.dic uk_UA.aff 5`.

## Quick use (JavaScript)

```js
const words = await (await fetch(
  "https://raw.githubusercontent.com/kraiwen23/ukrainian-word-lists/main/words-5.json"
)).json();
const valid = new Set(words);
valid.has("книга"); // true
```

## Українською

Повний перелік словоформ із 5 та 6 літер з орфографічного словника uk_UA (Hunspell).
Підходить для перевірки введених слів у грі «вгадай слово», для помічника за маскою,
для кросвордів. Списки для відповідей (частотні іменники) варто відібрати окремо — тут усі форми.

## Live examples

- **«Крокодил» українською** — генератор слів для гри наживо (легкі для дітей, складніші й смішні фрази для дорослих): https://bukvytsia.pages.dev/krokodyl/ ;
  гра в Telegram-чаті: напишіть `@bukvytsia_game_bot крокодил` у будь-якому чаті або `/krokodyl` у групі з ботом.

- **Буквиця** — щоденна гра «вгадай слово» українською, побудована на цих списках: https://bukvytsia.pages.dev
  (також у Telegram: https://t.me/bukvytsia_game_bot)
- Помічник «слова з 5 літер» за маскою: https://bukvytsia.pages.dev/slova/
- Need the whole game, not just the list? A ready daily word game template (web + Telegram Mini App + Stars,
  Cloudflare, no build step): https://bukvytsia.pages.dev/kit/

## License

`krokodyl-words.*` is our own hand-picked list — public domain (CC0). Other lists: see below.


The word lists are derived from the uk_UA Hunspell dictionary, which is distributed under
GPL 2.0+ / LGPL 2.1+ / MPL 1.1. This repository uses the **MPL 1.1** option — see `LICENSE`.
Original dictionary: LibreOffice dictionaries, `uk_UA` (spell-uk / dict_uk contributors).
