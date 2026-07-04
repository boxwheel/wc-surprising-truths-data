# World Cup Surprising Truths: Data Dictionary Foundation

Layer 1 foundation repo for the Flywheel campaign `World Cup — Surprising Truths`.
It fetches and profiles World Cup Kaggle datasets, produces cleaned CSV/Parquet
tables, and publishes a data dictionary for downstream discovery and visualization
experiments.

## Included Datasets

- `mominullptr/fifa-world-cup-2026-dataset`: current 2026 relational tournament data
  with matches, events, lineups, team stats, squads, player stats and metadata.
- `abecklas/fifa-world-cup`: historical World Cup matches, player lineups/events and
  tournament summaries. The match table has trailing blank rows and duplicate
  `matchid` values after cleanup.
- `evangower/fifa-world-cup`: cleaner historical match and tournament summaries
  through the downloaded 2018 coverage.

## Reproduce

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
KAGGLE_API_TOKEN=... scripts/download_kaggle_data.sh
.venv/bin/python scripts/build_dictionary.py
```

Generated outputs:

- `outputs/data_dictionary.json`: hero data dictionary artifact.
- `outputs/data_dictionary.md`: human-readable version.
- `outputs/cleaned_world_cup_bundle.zip`: cleaned CSV/Parquet tables plus dictionary.
- `data/clean/`: normalized table copies with snake_case columns.

## Cleaning Contract

- Raw CSVs are preserved under `data/raw`; raw zip downloads are ignored by git.
- Cleaned outputs use snake_case columns, stripped strings, ISO date strings where
  parseable, and all-null row removal.
- Post-match tables are explicitly labeled. This campaign is discovery and
  visualization, so post-match/event data is allowed, but downstream nodes must state
  which Kaggle version/date they used.

