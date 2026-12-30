<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=24&duration=2600&pause=900&color=E11D48&center=true&vCenter=true&width=760&height=44&lines=Spotify+Listening+Analysis" alt="Spotify Listening Analysis" />
</p>

<p align="center">
  The all-time top 100 most-streamed songs set against the 2025 Wrapped top 50, compared on genre, geography, streams and explicit share.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-121828?style=for-the-badge&logo=python&logoColor=e11d48" alt="Python" />
  <img src="https://img.shields.io/badge/SQL_Server-121828?style=for-the-badge&logo=microsoftsqlserver&logoColor=e11d48" alt="SQL Server" />
  <img src="https://img.shields.io/badge/Excel-121828?style=for-the-badge&logo=microsoftexcel&logoColor=e11d48" alt="Excel" />
  <a href="https://almdawyabrahym0-pixel.github.io/Spotify-application-data-analysis/"><img src="https://img.shields.io/badge/Live_dashboard-e11d48?style=for-the-badge&logo=githubpages&logoColor=white" alt="Live dashboard" /></a>
</p>

## The business problem

The web version opens on **All-time top 100**. The tabs switch the whole page between **All-time top 100**, **Wrapped 2025** and **Both**; every figure below is for the all-time top 100 unless the line says otherwise.

- **Which genres hold the chart.** Pop takes 17 of the all-time top 100, Indie Pop 12, and Alt Rock and Hip-Hop 7 each.
- **Where the artists come from.** US artists hold 52 of the 100 tracks, the UK 18 and Canada 8, and the 2025 Wrapped top 50 skews the same way, with 36 of 50 from the US.
- **Who carries the volume.** Ed Sheeran's five top-100 tracks total 15.62 billion streams, and The Weeknd leads the 2025 artist list with 110.4 million monthly listeners.
- **What a hit sounds like.** Tempo is the only audio field in the data: the all-time 100 run 62-191 BPM, median 107, with little tie to rank or year.

## Data source, date and licence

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

The full record, including what is and is not in the repository, is in [`docs/DATA_SOURCE.md`](docs/DATA_SOURCE.md).

## Structure and how to run

<p align="center">
  <img src="docs/ARCHITECTURE.svg" alt="Spotify analysis architecture: three raw CSVs, pandas cleaning notebook, three cleaned CSVs, SQL Server views, Excel dashboard and static page" width="100%" />
</p>

The three snapshots are small and clean, so the work is in the comparisons: genre, geography, streams and explicit share, all-time against 2025 Wrapped. The two lists measure different things and are shown side by side, never added together.
`Scripts/spotify.ipynb` cleans the three raw files in `Data/` in pandas and exports `top100_clean.csv`, `top50_artists_clean.csv` and `top50_songs_clean.csv`; `Scripts/Spotify_Query.sql` builds the three SQL Server views with the engineered KPIs (`years_since_release`, `streams_per_year_index`, `loyalty_ratio`, `chart_performance_level`); `Dashboard/Spotify_dashboard.xlsx` is the Excel dashboard with slicers for region, genre and release timeline; `index.html` renders the web version, with tabs for the all-time top 100, the 2025 Wrapped top 50 and a combined view.

```bash
pip install pandas jupyter
jupyter notebook Scripts/spotify.ipynb
```

The full walkthrough, including the data step and any SQL load, is in [`docs/RUNBOOK.md`](docs/RUNBOOK.md).

## Data quality tests

Run of record: a fresh run on 30 December 2026 against the six CSVs in `Data/`.

- **Row counts** - rows in each file: 100 all-time songs, 50 Wrapped songs, 50 artists, and the same again in the cleaned exports
- **Duplicate rows** - exact duplicate rows: 0 in all six files
- **Missing values** - nulls anywhere: 0 cells
- **Streams total** - sum of `total_streams_billions` on the all-time 100: 252.46 bn, a sum of rounded per-song figures
- **Genre mix** - `primary_genre` counts on the all-time 100: Pop 17, Indie Pop 12, Alt Rock 7, Hip-Hop 7
- **Geography** - `artist_country` counts on the all-time 100: USA 52, UK 18, Canada 8
- **Tempo range** - `bpm` on the all-time 100: 62 to 191, median 107
- **Explicit share** - `explicit` on the all-time 100: 13%
- **Release years** - `release_year` range: 1985 to 2024

Every check, with the method and what it does not cover, is in [`docs/DATA_QUALITY_CHECKS.md`](docs/DATA_QUALITY_CHECKS.md).

## Results and limits

The repository does not record where the three files in `Data/` came from: there is no publisher, no link and no date for the all-time snapshot. The files themselves are small and complete, 100 all-time songs, the 2025 Wrapped top 50 songs and the top 50 artists, with no missing values. Streams are stored in billions rounded to two decimals per song, so any total, including the 252.46 billion across the all-time 100, is a sum of rounded figures. The derived measures (`years_since_release`, `streams_per_year_index`, `loyalty_ratio`, `chart_performance_level`) are calculated in SQL rather than supplied with the data, and the artist monthly-listener figure is a March 2026 snapshot. The all-time list counts career streams while Wrapped counts 2025 only, so the two are compared side by side and never added, and chart membership is not a measure of market share.



## Dashboard

<p align="center">
  <a href="https://almdawyabrahym0-pixel.github.io/Spotify-application-data-analysis/"><img src="Dashboard/Screens/web_overview.png" alt="Spotify dashboard, live page: songs by genre family and how streams are spread" width="100%" /></a>
</p>
<p align="center">
  <img src="Dashboard/Screens/web_detail.png" alt="Spotify dashboard, live page: top artists by streams and explicit share by genre" width="100%" />
</p>
<p align="center"><sub>Screenshots captured from the live page on 30 December 2026, 2400 px wide.</sub></p>

## Reproducing the results

```bash
pip install pandas jupyter
jupyter notebook Scripts/spotify.ipynb
```

The full walkthrough, including the data step and the SQL Server load, is in
[`docs/RUNBOOK.md`](docs/RUNBOOK.md).

## Documentation

- [`docs/DATA_SOURCE.md`](docs/DATA_SOURCE.md) - where the data comes from, its period, size and licence.
- [`docs/DATA_QUALITY_CHECKS.md`](docs/DATA_QUALITY_CHECKS.md) - every check run against the files, with its result.
- [`docs/RUNBOOK.md`](docs/RUNBOOK.md) - setup, data, pipeline, SQL load and dashboard rebuild.

<p align="center">
  <a href="https://almdawyabrahym0-pixel.github.io/Spotify-application-data-analysis/"><img src="Dashboard/Screens/Dashboard_overview.png" alt="Spotify listening dashboard: songs by genre family and stream distribution" width="100%" /></a>
</p>

- [`docs/DATA_SOURCE.md`](docs/DATA_SOURCE.md) - where the data comes from, its period, size and licence.
- [`docs/DATA_QUALITY_CHECKS.md`](docs/DATA_QUALITY_CHECKS.md) - every check run against the files, with its result.
- [`docs/RUNBOOK.md`](docs/RUNBOOK.md) - setup, data, pipeline, SQL load and dashboard rebuild.
- [`docs/ARCHITECTURE.svg`](docs/ARCHITECTURE.svg) - the pipeline diagram used above.

Run `python scripts/check_repo.py` to re-check the data and the documentation contract; the same script is
ready as a GitHub Actions job in `scripts/ci/checks.yml`.

<p align="center">
  <a href="https://github.com/almdawyabrahym0-pixel/Spotify-application-data-analysis"><img src="https://img.shields.io/badge/Repository-121828?style=for-the-badge&logo=github&logoColor=white" alt="Repository" /></a>
  <a href="https://almdawyabrahym0-pixel.github.io/Spotify-application-data-analysis/"><img src="https://img.shields.io/badge/Live_dashboard-e11d48?style=for-the-badge&logo=githubpages&logoColor=white" alt="Live dashboard" /></a>
  <a href="https://almdawyabrahym0-pixel.github.io/Portfolio/"><img src="https://img.shields.io/badge/Portfolio-0a0d14?style=for-the-badge&logo=googlechrome&logoColor=e11d48" alt="Portfolio" /></a>
</p>
