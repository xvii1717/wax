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
