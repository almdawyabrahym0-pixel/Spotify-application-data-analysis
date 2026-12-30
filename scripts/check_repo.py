#!/usr/bin/env python3
"""Repository checks: fail loudly when the data or the documentation drifts."""
import csv, hashlib, json, os, re, sys

FAILS = []
def check(name, condition, detail=""):
    if condition:
        print(f"ok   {name}")
    else:
        FAILS.append(f"{name}: {detail}")
        print(f"FAIL {name}: {detail}")

def rows(path):
    with open(path, newline="", encoding="utf-8", errors="replace") as f:
        return list(csv.DictReader(f))

def header(path):
    with open(path, newline="", encoding="utf-8", errors="replace") as f:
        return next(csv.reader(f))


ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def p(*a): return os.path.join(ROOT, *a)

alltime = rows(p("Data", "spotify_alltime_top100_songs.csv"))
wrapped = rows(p("Data", "spotify_wrapped_2025_top50_songs.csv"))
artists = rows(p("Data", "spotify_wrapped_2025_top50_artists.csv"))
check("100 all-time songs", len(alltime) == 100, str(len(alltime)))
check("50 wrapped songs", len(wrapped) == 50, str(len(wrapped)))
check("50 artists", len(artists) == 50, str(len(artists)))
check("no missing values", all(v != "" for r in alltime for v in r.values()))
total = round(sum(float(r["total_streams_billions"]) for r in alltime), 2)
check("streams total 252.46bn", total == 252.46, str(total))
usa = sum(1 for r in alltime if r["artist_country"] == "USA")
check("52 US artists", usa == 52, str(usa))
pop = sum(1 for r in alltime if r["primary_genre"] == "Pop")
check("17 Pop songs", pop == 17, str(pop))
for f in ("top100_clean.csv", "top50_artists_clean.csv", "top50_songs_clean.csv"):
    check(f"cleaned export {f}", os.path.exists(p("Data", f)))
for doc in ("docs/DATA_SOURCE.md", "docs/DATA_QUALITY_CHECKS.md", "docs/RUNBOOK.md", "docs/ARCHITECTURE.svg"):
    check(f"doc {doc}", os.path.exists(p(doc)))
sys.exit(1 if FAILS else 0)
