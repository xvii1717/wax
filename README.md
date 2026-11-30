# `wax` — Command-Line Vinyl Collection Tracker & Spin Selector

`wax` is a lightweight command-line interface (CLI) tool for cataloging a physical vinyl record collection, browsing your crate offline, and picking what record to spin next right from the terminal.

---

## The Problem
Vinyl collectors with growing collections often face two main problems: manually typing tracklists and genres into spreadsheets is tedious, and choosing which record to play leads to choice paralysis. `wax` solves both problems by pulling accurate album metadata automatically from the Discogs API into a fast local JSON file and providing terminal commands to browse, filter, and randomly select records to play.

---

## How It Works
`wax` parses commands with `argparse`, queries the Discogs REST API via `requests` when adding new records, and saves normalized album metadata locally in `crate.json`. Once saved, all browsing, filtering, and random selection run offline against `crate.json` and render in the terminal using `Rich` tables, panels, and `Pillow`-powered true-color half-block album cover art.

![wax System Architecture Diagram](./docs/wax.png)

---

## MVP Scope
The Minimum Viable Product focuses strictly on cataloging, browsing, and selecting records:
- **Discogs API Auto-Cataloging (`wax add <query>`):** Searches the Discogs REST API by album title/artist and automatically saves release year, genre, style, tracklist, and cover image URL.
- **Local JSON Storage (`crate.json`):** Stores collection records locally for instant offline querying and easy Git version control.
- **Collection Management (`wax remove <query>`):** Removes records from the local crate by crate index, Discogs ID, or title/artist keyword.
- **Fast Crate Browsing (`wax list` & `wax show`):** Displays formatted terminal tables with optional `--genre`, `--style`, or `--decade` filters, plus detailed tracklist views with ANSI terminal album cover art.
- **"What to Play" Selector (`wax pick`):** Recommends a random record from the full crate or a filtered subset (e.g., `wax pick --genre jazz`).

---

## Future Plans — V2.0+
Planned enhancements beyond the current release:
- **Git Auto-Sync Backup (`wax sync`):** A wrapper script that automatically commits and pushes changes in `crate.json` to a remote GitHub repository.
- **Custom Mood & Vibe Tagging (`wax tag`):** Allows users to attach custom personal tags (e.g., `rainy-day`, `study`, `late-night`) on top of standard Discogs genres.
- **Interactive Arrow-Key Crate Browser:** A full-screen TUI mode for flipping through records with keyboard shortcuts.

---

## Eisenhower Matrix

| | **Urgent** | **Not Urgent** |
| :--- | :--- | :--- |
| **Important** | **DO (MVP)**<br>• Discogs API Auto-Cataloging (`wax add`)<br>• Local JSON Crate Storage (`crate.json`)<br>• Fast Crate Browsing (`wax list`, `wax show`)<br>• "What to Play" Selector (`wax pick`) | **SCHEDULE (V2.0+)**<br>• ANSI Terminal Album Cover Art *(Completed)*<br>• Git Auto-Sync Backups (`wax sync`)<br>• Custom Mood/Vibe Tagging (`wax tag`)<br>• Interactive Arrow-Key TUI Mode |
| **Not Important** | **DELEGATE (Use a Library)**<br>• CLI Argument Parsing (`argparse`)<br>• Terminal Tables & Panels (`Rich`)<br>• HTTP Requests (`requests`) | **DELETE (Cut It)**<br>• Market Price / Value Tracking<br>• Listening History & Spin Logs<br>• Desktop / Web GUI & Audio Playback |

---

## Tech Stack
- **Language:** Python 3
- **Libraries & Tools:**
  - `argparse` — CLI command and flag parsing (`wax add`, `wax list`, `wax show`, `wax remove`, `wax pick`, `wax auth`)
  - `Rich` — Formatted terminal tables, color output, and tracklist panels
  - `Pillow` — Image resizing and pixel extraction for ANSI half-block album cover art
  - `requests` — HTTP GET calls to the Discogs API
  - `python-dotenv` — Local `.env` management for the Discogs Personal Access Token
  - `git` — Version control
- **Data Storage:** Local JSON file (`crate.json`) storing saved album dictionaries for fast offline access.
- **External Data Source:** Discogs REST API (accessed via HTTP GET requests using a Discogs Personal Access Token).

---

## Setup & Usage

### 1. Clone and Install
```bash
git clone <YOUR_REPO_URL>
cd wax
pip install -e .
```
*(If `wax` is not recognized after installing, your Python `Scripts` folder may not be on your `PATH`—you can either add it to `PATH` or run `python -m wax` in place of `wax`.)*

### 2. Configure Your Discogs Token
Generate a free Personal Access Token on Discogs (**Settings → Developers → Generate new token**), then save it locally:
```bash
wax auth
```

### 3. Run Commands
```bash
# Search Discogs and add a record
wax add faye webster atlanta millionaires club

# View your full crate, or filter by genre, style, or decade
wax list
wax list --genre rock --decade 2010

# View full details, cover art, and tracklist (by crate #, ID, or keyword)
wax show 1
wax show atlanta

# Pick a random record to spin
wax pick
wax pick --genre jazz

# Remove a record from your crate
wax remove 1
```

---

## Example Input & Output

```bash
$ wax list --genre rock
```

```text
┏━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━┳━━━━━━┳━━━━━━━┓
┃ # ┃ Title                        ┃ Artist       ┃ Year ┃ Genre ┃
┡━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━╇━━━━━━╇━━━━━━━┩
│ 1 │ Atlanta Millionaires Club    │ Faye Webster │ 2019 │ Rock  │
└───┴──────────────────────────────┴──────────────┴──────┴───────┘
```

---

## Roadmap
- [x] Set up Git repo, directory structure, and Python environment (`pyproject.toml`, `requirements.txt`)
- [x] Connect to the Discogs REST API with error handling and `wax auth` token setup
- [x] Parse release metadata (artist, title, year, genre, style, tracklist, cover URL)
- [x] Implement local `crate.json` storage (`load_crate`, `save_crate`, `add_record`, `remove_record`)
- [x] Build `wax add`, `wax remove`, `wax list` (with `--genre`, `--style`, `--decade` filters), and `wax show`
- [x] Implement `wax pick` random/filtered spin selector
- [x] **Schedule Feature:** ANSI Terminal Album Cover Art (`Pillow` + `Rich` half-block rendering)
- [ ] Git Auto-Sync Backup (`wax sync`)
- [ ] Custom Mood & Vibe Tagging (`wax tag`)
- [ ] Interactive Arrow-Key TUI Mode

Video Demo: [Link](https://youtu.be/Qok_RLHJGiY?si=IingFJ3I9PVmK0WU)
