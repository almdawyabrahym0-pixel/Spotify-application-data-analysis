# Data quality checks

**Run of record:** a fresh run on 30 December 2026 against the six CSVs in `Data/`.

**Method:** pandas read of every file, then row counts, duplicate rows, missing cells and range checks.

| # | Check | What it tests | Result |
|---:|---|---|---|
| 1 | Row counts | rows in each file | 100 all-time songs, 50 Wrapped songs, 50 artists, and the same again in the cleaned exports |
| 2 | Duplicate rows | exact duplicate rows | 0 in all six files |
| 3 | Missing values | nulls anywhere | 0 cells |
| 4 | Streams total | sum of `total_streams_billions` on the all-time 100 | 252.46 bn, a sum of rounded per-song figures |
| 5 | Genre mix | `primary_genre` counts on the all-time 100 | Pop 17, Indie Pop 12, Alt Rock 7, Hip-Hop 7 |
| 6 | Geography | `artist_country` counts on the all-time 100 | USA 52, UK 18, Canada 8 |
| 7 | Tempo range | `bpm` on the all-time 100 | 62 to 191, median 107 |
| 8 | Explicit share | `explicit` on the all-time 100 | 13% |
| 9 | Release years | `release_year` range | 1985 to 2024 |

## What these checks mean

Nothing is imputed and nothing is averaged across the two lists: the file is clean, so the checks that matter are about what the numbers can support, which is comparison rather than totals.

## What is not checked

- No source, publisher or licence, so the data cannot be cited.
- No audio features beyond tempo, so no claim is made about sound.
- The all-time snapshot has no date, so it cannot be compared across time.
