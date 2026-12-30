# Runbook: from nothing to the dashboard

Every command below is written to run from a fresh clone on Windows, macOS or Linux. Where a step
needs the full dataset, it says so.

## 1. Prerequisites

- Python 3.10 or newer with pandas and jupyter.
- Microsoft SQL Server only for the views.

## 2. Get the code

```bash
git clone https://github.com/almdawyabrahym0-pixel/Spotify-application-data-analysis.git
cd Spotify-application-data-analysis
```

## 3. Python environment

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate
```

## 4. Install dependencies

```bash
pip install pandas jupyter
```

## 5. Get the data

Nothing to download: the three snapshots ship in `Data/`.

## 6. Run the pipeline

```bash
jupyter notebook Scripts/spotify.ipynb     # cleans the three files and rewrites the cleaned exports
# the dashboard page reads pre-aggregated values in index.html
```

## 7. Load the model (SQL Server, optional)

Import the cleaned CSVs into SQL Server, then run `Scripts/Spotify_Query.sql` to create the three views with the engineered KPIs (`years_since_release`, `streams_per_year_index`, `loyalty_ratio`, `chart_performance_level`).

## 8. Rebuild the dashboard page

```bash
No build step: `index.html` is a static page with its aggregates embedded.
```

## 9. Open it

- Static page: open `index.html`, or the [published version](https://almdawyabrahym0-pixel.github.io/Spotify-application-data-analysis/).
- Excel: open `Dashboard/Spotify_dashboard.xlsx` for the slicers.

## Troubleshooting

- **Totals differ by a rounding step.** Streams are rounded per song to two decimals before summing.
- **Wrapped and all-time numbers do not add up.** They are different measures and are never summed.
