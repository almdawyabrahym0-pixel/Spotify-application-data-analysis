<div align="center">
  <img src="assets/hero.svg" alt="Spotify Listening Analysis: the all-time top 100 songs, 252.5 billion streams, 80 artists, 13 percent explicit, compared with the 2025 Wrapped top 50" width="100%" />
</div>

<div align="center">

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-2.0%2B-150458?style=for-the-badge&logo=pandas&logoColor=white)
![SQL Server](https://img.shields.io/badge/SQL_Server-T--SQL-CC2927?style=for-the-badge&logo=microsoftsqlserver&logoColor=white)
![Excel](https://img.shields.io/badge/Excel-dashboard-217346?style=for-the-badge&logo=microsoftexcel&logoColor=white)

![Songs](https://img.shields.io/badge/all--time_songs-100-1db954?style=for-the-badge)
![Streams](https://img.shields.io/badge/streams-252.5_bn-1db954?style=for-the-badge)
![Artists](https://img.shields.io/badge/artists-80-1db954?style=for-the-badge)
![Explicit](https://img.shields.io/badge/explicit-13%25-1db954?style=for-the-badge)

</div>

<p align="center">
  The all-time top 100 most-streamed songs set against the 2025 Wrapped top 50, compared on genre, geography,
  streams, tempo and audio feel. 100 songs, 252.46 billion streams, 80 artists on one side; 50 songs and 50 artists
  on the other. Every number below is computed from the six CSVs in <code>Data/</code>.
</p>

<p align="center">
  <a href="https://almdawyabrahym0-pixel.github.io/Spotify-application-data-analysis/"><b>Live dashboard</b></a>
  &nbsp;·&nbsp;
  <a href="docs/DATA_SOURCE.md">Data source</a>
  &nbsp;·&nbsp;
  <a href="docs/DATA_QUALITY_CHECKS.md">Data quality checks</a>
  &nbsp;·&nbsp;
  <a href="docs/RUNBOOK.md">Runbook</a>
  &nbsp;·&nbsp;
  <a href="docs/ARCHITECTURE.svg">Architecture</a>
</p>

## Contents

| | |
|---|---|
| [The numbers at a glance](#the-numbers-at-a-glance) | Both lists in one table |
| [What the data says](#what-the-data-says) | Eight findings, each with a chart |
| [The dashboard](#the-dashboard) | The live page with its three tabs |
| [How it works](#how-it-works) | Pipeline, files, quickstart |
| [Data quality](#data-quality) | What the checks found |
| [What this does not claim](#what-this-does-not-claim) | Provenance and the limits of the numbers |

## The numbers at a glance

| Metric | All-time top 100 | Wrapped 2025 top 50 |
|---|---|---|
| Songs | **100** | 50 |
| Streams | **252.46 bn** (career, a sum of rounded per-song figures) | 46.47 bn (2025 only) |
| Distinct artists | 80 | 35 |
| Top song | Blinding Lights, The Weeknd, 5.26 bn | Die With A Smile, Lady Gaga & Bruno Mars, 1.70 bn |
| Genres as recorded | 39 raw labels | 23 raw labels |
| Explicit | 13% | 14% |
| Release years | 1985 to 2024 | 1985 to 2024 |
| Median tempo | 107 BPM (range 62 to 191) | not recorded in the file |
| Mean duration | not recorded in the file | 205 s (3:25) |
| Artists file | — | 50 artists, 160 Grammy wins between them, a March 2026 listener snapshot |

## What the data says

### 1. Pop is the chart, and it is almost the whole chart

<img src="assets/genre-families.png" alt="Genre families: pop takes 45 of the all-time 100 against 23 of the Wrapped 50" width="100%" />

The data records 39 different genre strings, which is too many to read, so they are grouped into nine families. Pop takes 45 of the all-time 100 and 23 of the Wrapped 50. Rock is the second family on the all-time list with 18 songs and drops to 3 in 2025, while country goes the other way: 2 songs all-time, 5 in the Wrapped 50. The gap between the two lists is mostly the gap between a career chart and a year.

### 2. Half the all-time chart is American, and Wrapped is more so

<img src="assets/countries.png" alt="Artist country of origin: 52 of the all-time 100 are US, 36 of the Wrapped 50" width="100%" />

52 of the 100 songs come from artists listed as US only, 18 from the UK and 8 from Canada; two more entries name the US alongside another country. In the Wrapped 50 the US share rises to 72%, and the rest spreads wider: South Korea 2, Colombia 2, South Africa 2, and single entries from Ireland, Chile, the Netherlands and Puerto Rico. Australia has 5 songs all-time and none in 2025.

### 3. One artist carries the most streams, and it is not the one with the most songs

<img src="assets/artist-streams.png" alt="Top ten artists by streams across the all-time top 100, Ed Sheeran first at 15.62 billion" width="100%" />

Ed Sheeran's entries total 15.62 bn, ahead of Harry Styles at 13.15 bn and The Weeknd at 11.00 bn. It is a sum across each artist's songs in the 100, not a career total: 80 artists share the list, so the tail is long and the top is a handful of names. The Weeknd also holds the single biggest song, Blinding Lights at 5.26 bn.

### 4. The chart belongs to the 2010s

<img src="assets/decades.png" alt="Streams and song count by release decade: the 2010s hold 54 songs and 152.4 billion streams" width="100%" />

54 of the 100 songs were released between 2010 and 2019 and they carry 152.44 bn of the 252.46 bn total. The 2020s already hold 37 songs and 83.59 bn despite the decade being half over. Before 2010 the chart is thin: 4 songs from the 1990s, 4 from the 2000s and 1 from the 1980s, which is what a streaming-era chart should look like.

### 5. A hit can be any tempo

<img src="assets/tempo.png" alt="Tempo distribution across the all-time top 100, median 107 BPM" width="100%" />

Tempo runs from 62 to 191 BPM with a median of 107 and a mean of 115.8. The distribution has a clear lump around 90 to 120 BPM and a second, thinner one near 170, but neither carries the streams: the correlation between BPM and streams is -0.02, which is nothing. Release year is barely better at 0.15.

### 6. Explicit lyrics are a hip-hop story

<img src="assets/explicit.png" alt="Explicit share by genre family: hip-hop 55 percent, dance 17, pop 13, rock and R&B zero" width="100%" />

13% of the all-time 100 is marked explicit, and it is not spread evenly. 55% of the hip-hop and rap songs are explicit, against 17% of dance and EDM and 13% of pop. Rock (18 songs) and R&B (7 songs) have none. The overall figure is a blend of very different genres, which is why the average on its own says little.

### 7. The 2025 songs are brighter, not louder

<img src="assets/audio-profile.png" alt="Average audio features: Wrapped 2025 songs score higher on danceability and valence, equal on acousticness" width="100%" />

Averaged on a 0 to 100 scale, the Wrapped 50 are more danceable (68 against 61) and more positive (valence 67 against 55), while energy is nearly identical (65 against 64) and acousticness is the same at 15. The difference between a career hit and a year's hit is mood, not loudness.

### 8. The 2025 list is a chart of number ones

<img src="assets/wrapped-listeners.png" alt="Top ten Wrapped 2025 artists by monthly listeners, The Weeknd at 110.4 million" width="100%" />

36 of the Wrapped 50 songs reached number one on the global chart, and 49 of the 50 reached the top five. The artist file behind the list puts The Weeknd first on monthly listeners at 110.4 m, Taylor Swift second at 107.5 m, and the 50 artists together hold 160 Grammy wins. Those listener figures are a March 2026 snapshot, not a 2025 average.

### Also worth knowing

- **The two lists measure different things.** The all-time 100 counts career streams; Wrapped counts 2025 only. They are compared side by side and never added: 252.46 bn and 46.47 bn are two different clocks.
- **Streams are rounded per song.** Each figure is stored to two decimals of a billion, so every total here is a sum of rounded numbers and is accurate to about the last decimal, not the last stream.
- **The genre strings are inconsistent.** 39 labels for 100 songs, including compounds like `Hip-Hop/Pop` and `Pop/Funk`. The families in the first chart are a grouping I made, and a different grouping would move a few songs between bars.
- **Gender in the artist file** is recorded as Male 24, Female 22, Group 4. It is the file's own field, not something derived.

## The dashboard

The static page at **[almdawyabrahym0-pixel.github.io/Spotify-application-data-analysis](https://almdawyabrahym0-pixel.github.io/Spotify-application-data-analysis/)** switches the whole view between the all-time top 100, the 2025 Wrapped top 50 and both together.

<p align="center">
  <img src="Dashboard/Screens/web_overview.png" alt="Spotify dashboard, live page: songs by genre family and how streams are spread" width="49%" />
  <img src="Dashboard/Screens/web_detail.png" alt="Spotify dashboard, live page: top artists by streams and explicit share by genre" width="49%" />
</p>

The Excel workbook in `Dashboard/` carries the same views with slicers for region, genre and release timeline.

## How it works

<img src="docs/ARCHITECTURE.svg" alt="Spotify analysis architecture: three raw CSVs, pandas cleaning notebook, three cleaned CSVs, SQL Server views, Excel dashboard and static page" width="100%" />

The three snapshots are small and clean, so the work is in the comparisons rather than in the cleaning. `Scripts/spotify.ipynb` reads the three raw files in `Data/` and writes the three cleaned exports; `Scripts/Spotify_Query.sql` builds the SQL Server views with the engineered measures (`years_since_release`, `streams_per_year_index`, `loyalty_ratio`, `chart_performance_level`); `Dashboard/Spotify_dashboard.xlsx` is the Excel dashboard; `index.html` is the web version.

```
.
├── Data/                              Three raw CSVs and the three cleaned exports
├── Scripts/spotify.ipynb              Cleaning and the comparisons
├── Scripts/Spotify_Query.sql          SQL Server views and engineered KPIs
├── Dashboard/Spotify_dashboard.xlsx   Excel dashboard with slicers
├── Dashboard/Screens/                 Screenshots of the live page
├── index.html                         Static page for GitHub Pages
├── docs/                              Source, quality checks, runbook, architecture
├── assets/                            The eight charts in this README
└── scripts/check_repo.py              Re-checks the data and the documentation contract
```

### Quickstart

```bash
git clone https://github.com/almdawyabrahym0-pixel/Spotify-application-data-analysis.git
cd Spotify-application-data-analysis

pip install pandas jupyter
jupyter notebook Scripts/spotify.ipynb     # cleans Data/ and writes the three *_clean.csv exports
```

Then open `index.html` in a browser, or run `python scripts/check_repo.py` to re-check the row counts, the nulls and the documentation contract in one command. The SQL Server load and the Excel rebuild are in [`docs/RUNBOOK.md`](docs/RUNBOOK.md).

### Stack

| Piece | Role |
|---|---|
| Python 3.11 + pandas | Cleaning, exports, the comparisons |
| Jupyter | The notebook that does it |
| SQL Server (T-SQL) | Three views with the engineered measures |
| Excel | Dashboard with slicers |
| Plotly (in `index.html`) | The static page on GitHub Pages |
| matplotlib | The charts in this README |

## Data quality

Run of record: a fresh run on 30 December 2026 against the six CSVs in `Data/`.

- **Row counts**: 100 all-time songs, 50 Wrapped songs, 50 artists, and the same again in the cleaned exports.
- **Duplicate rows**: 0 in all six files.
- **Missing values**: 0 cells.
- **Streams total**: 252.46 bn across the all-time 100, a sum of rounded per-song figures.
- **Genre and geography**: 39 genre labels and 17 country labels on the all-time 100; no unmatched values after grouping.
- **Tempo and years**: BPM 62 to 191, release years 1985 to 2024.

Every check, with its method and what it does not cover, is in [`docs/DATA_QUALITY_CHECKS.md`](docs/DATA_QUALITY_CHECKS.md).

## What this does not claim

- **The provenance of the data is not recorded.** The repository does not name a publisher, a link or a download date for the all-time snapshot. The files are complete and internally consistent, but where they came from is a gap, and it is recorded as one in [`docs/DATA_SOURCE.md`](docs/DATA_SOURCE.md).
- **Streams are not market share.** Chart membership is not revenue, not listeners and not a share of the market.
- **The artist listener figures are a snapshot**, taken in March 2026, not an average over 2025.
- **The genre families are my grouping.** The raw data has 39 labels; the nine families in the first chart are a reading aid, and a different grouping would move songs between bars.
- **The audio features are the dataset's own numbers** (danceability, energy, valence, acousticness), not measurements I made.
- **No claim about why a song is a hit.** Tempo and year are tested against streams and neither explains anything; the correlations are reported as the nulls they are.

## Documentation

| File | What it holds |
|---|---|
| [`docs/DATA_SOURCE.md`](docs/DATA_SOURCE.md) | The six files, their grain, and what is not recorded |
| [`docs/DATA_QUALITY_CHECKS.md`](docs/DATA_QUALITY_CHECKS.md) | Every check and its result |
| [`docs/RUNBOOK.md`](docs/RUNBOOK.md) | Setup, data, pipeline, SQL load and dashboard rebuild |
| [`docs/ARCHITECTURE.svg`](docs/ARCHITECTURE.svg) | The pipeline, end to end |

## Credits

Built by **Ibrahim Al-Maadawi** (D.A. HEMA). Data: the three snapshots in `Data/`, provenance unrecorded. No licence file is included in this repository.
