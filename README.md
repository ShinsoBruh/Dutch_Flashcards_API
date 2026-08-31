# Dutch Flashcard App

A desktop app for learning Dutch vocabulary, built in Python. Study Dutch words and their articles, type the English translation, and get instant feedback — with a scoring system that rewards answers you get without peeking at a hint. Translations are pulled live from an open-source API and cached locally so the app stays fast and works offline.

Built as a personal project to support my own Dutch learning.

## Features

- **Interactive flashcards** — see a Dutch word with its article (*de*/*het*), type the English translation, and get instant feedback
- **Live translation** — fetches translations and example sentences from LibreTranslate, automatically failing over across multiple public servers if one is slow or down
- **Local caching** — generated word data is saved to JSON, so the app loads instantly after the first run and works offline
- **Offline fallback** — ships with a built-in word set, so the app always runs even if every translation server is unreachable
- **Smart scoring** — separates correct-first-try, correct-after-a-hint, and wrong/skipped, with running percentages
- **Article logic** — assigns *de*/*het* using a curated word list plus Dutch neuter-suffix rules
- **Light & dark themes** and full keyboard shortcuts

## Built with

- **Python 3**
- **Tkinter** + **ttkbootstrap** — GUI and theming
- **LibreTranslate** — open-source translation API (no key required)
- **Requests**, **Pillow**

## Getting started

Requires Python 3 with Tkinter (bundled on Windows and macOS; on Debian/Ubuntu install it with `sudo apt install python3-tk`).

```bash
pip install -r requirements.txt
python app.py
```

On first launch the app builds its word database from the translation API and caches it to `data/dutch_words_cache.json`. Delete that file to regenerate from the API.

## How it works

The app keeps a curated list of common Dutch words. On first run it queries LibreTranslate for each word's translation and an example sentence, applies de/het article logic, and caches the result locally. If the API is unreachable, it falls back to a built-in offline word set. The flashcard loop then shuffles the deck and tracks your performance card by card.

## Keyboard shortcuts

- **Enter** — check your answer
- **Space** — flip for a hint
- **→** — next card

## Roadmap

- [ ] Spaced-repetition scheduling for review order
- [ ] Audio pronunciation of Dutch words
- [ ] User-editable custom decks

---

*A personal project built while learning Dutch.*
