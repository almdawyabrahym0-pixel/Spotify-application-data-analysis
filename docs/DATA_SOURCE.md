# Data source

Everything the dashboard reports starts here. This page records where the data came from, what
period it covers, how much of it there is, and what the licence allows.

| | |
|---|---|
| Dataset | Spotify all-time top 100 songs, 2025 Wrapped top 50 songs and top 50 artists |
| Publisher | Not recorded in the repository |
| Link | None recorded |
| Licence | Not recorded |
| Period | All-time snapshot with no date; Wrapped covers 2025; artist monthly listeners are a March 2026 snapshot |
| Size | 100 songs, 50 Wrapped songs, 50 artists, 6 CSV files including the cleaned exports |
| Grain | One row per song in the song files, one row per artist in the artist file |
| Provenance status | Not recorded: no publisher, link or download date for the all-time snapshot |

**Files:** `spotify_alltime_top100_songs.csv` (100), `spotify_wrapped_2025_top50_songs.csv` (50), `spotify_wrapped_2025_top50_artists.csv` (50), plus the three cleaned exports the notebook writes.

## What is in this repository

All three raw files, the three cleaned exports, the notebook, the SQL views, the Excel dashboard and the static page.

## What is not in this repository

The origin of the three snapshots. The repository cannot say where they came from or when they were taken.

## Known limits of the source

- Streams are stored in billions rounded to two decimals, so any total is a sum of rounded figures.
- The all-time list counts career streams while Wrapped counts 2025 only; the page never adds them.
- Chart membership is not market share, and the artist monthly-listener figure is a single snapshot.
- Tempo is the only audio field in the data, so nothing here describes how a song sounds.

*Source page checked 30 December 2026. If a line above says the source is not recorded, that is the honest
state of the repository: it is not a gap to fill with a guess.*
