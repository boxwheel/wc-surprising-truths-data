#!/usr/bin/env python3
import json
import re
import shutil
import zipfile
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
CLEAN = ROOT / "data" / "clean"
OUT = ROOT / "outputs"
META = ROOT / "metadata"


DATASETS = {
    "mominullptr/fifa-world-cup-2026-dataset": {
        "local_dir": "mominullptr_fifa-world-cup-2026-dataset",
        "scope": "2026 tournament, relational, updated during the tournament",
        "primary_use": "Current-tournament match, event, lineup, squad, player-stat, venue and referee discovery.",
        "license": "CC0: Public Domain",
        "url": "https://www.kaggle.com/datasets/mominullptr/fifa-world-cup-2026-dataset",
    },
    "abecklas/fifa-world-cup": {
        "local_dir": "abecklas_fifa-world-cup",
        "scope": "Historical World Cups, 1930-2014 in source files",
        "primary_use": "Legacy player lineup/event annotations and tournament summaries; needs blank-row cleanup.",
        "license": "CC0: Public Domain",
        "url": "https://www.kaggle.com/datasets/abecklas/fifa-world-cup",
    },
    "evangower/fifa-world-cup": {
        "local_dir": "evangower_fifa-world-cup",
        "scope": "Historical World Cup matches and tournaments, 1930-2018 in downloaded files",
        "primary_use": "Clean match-level historical results with dates, stage, outcome and winner/loser fields.",
        "license": "CC0: Public Domain",
        "url": "https://www.kaggle.com/datasets/evangower/fifa-world-cup",
    },
}


TABLE_NOTES = {
    "mominullptr/fifa-world-cup-2026-dataset/matches.csv": {
        "grain": "One row per scheduled or completed 2026 World Cup match.",
        "class": "post-match facts plus schedule metadata",
        "keys": ["match_id"],
        "recommended_role": "Canonical 2026 match fact table; join by *_team_id, venue_id, stage_id, referee_id.",
    },
    "mominullptr/fifa-world-cup-2026-dataset/matches_detailed.csv": {
        "grain": "One denormalized row per 2026 World Cup match.",
        "class": "post-match denormalized convenience table",
        "keys": ["match_id"],
        "recommended_role": "Human-readable convenience table; prefer normalized tables for joins.",
    },
    "mominullptr/fifa-world-cup-2026-dataset/match_events.csv": {
        "grain": "One recorded event per match minute/player/team in completed 2026 matches.",
        "class": "post-match event data",
        "keys": ["event_id"],
        "recommended_role": "Goal, assist, card and VAR event mining; join match_id/team_id/player_id.",
    },
    "mominullptr/fifa-world-cup-2026-dataset/match_lineups.csv": {
        "grain": "One player appearance slot per match/team/player in completed 2026 matches.",
        "class": "post-match lineup data",
        "keys": ["lineup_id"],
        "recommended_role": "Starting XI, minutes, tactical-position and squad-usage analysis.",
    },
    "mominullptr/fifa-world-cup-2026-dataset/match_team_stats.csv": {
        "grain": "One team per match in completed 2026 matches.",
        "class": "post-match team statistics",
        "keys": ["match_id", "team_id"],
        "recommended_role": "Possession, shots, corners, fouls, offsides, saves and xG-adjacent analysis.",
    },
    "mominullptr/fifa-world-cup-2026-dataset/player_stats.csv": {
        "grain": "One player tournament-stat row for the 2026 World Cup.",
        "class": "post-match accumulated player statistics",
        "keys": ["player_id"],
        "recommended_role": "Tournament player production and goalkeeper/discipline summaries.",
    },
    "mominullptr/fifa-world-cup-2026-dataset/squads_and_players.csv": {
        "grain": "One rostered player for a 2026 team.",
        "class": "roster metadata with pre/during-tournament attributes",
        "keys": ["player_id"],
        "recommended_role": "Roster age, height, caps, club, market value and national-team goal context.",
    },
    "mominullptr/fifa-world-cup-2026-dataset/teams.csv": {
        "grain": "One national team in the 2026 tournament.",
        "class": "team metadata",
        "keys": ["team_id"],
        "recommended_role": "Team names, FIFA codes, groups, confederations, ranking and Elo.",
    },
    "mominullptr/fifa-world-cup-2026-dataset/tournament_stages.csv": {
        "grain": "One 2026 tournament stage.",
        "class": "stage metadata",
        "keys": ["stage_id"],
        "recommended_role": "Stage labels and knockout/group-stage partitioning.",
    },
    "mominullptr/fifa-world-cup-2026-dataset/venues.csv": {
        "grain": "One 2026 host venue.",
        "class": "venue metadata",
        "keys": ["venue_id"],
        "recommended_role": "Venue, host-country, capacity, coordinate and altitude analysis.",
    },
    "mominullptr/fifa-world-cup-2026-dataset/referees.csv": {
        "grain": "One referee assigned in the 2026 dataset.",
        "class": "referee metadata",
        "keys": ["referee_id"],
        "recommended_role": "Referee country and average-card context.",
    },
    "abecklas/fifa-world-cup/WorldCupMatches.csv": {
        "grain": "One historical match row before cleanup; source contains trailing blank rows.",
        "class": "post-match historical match data",
        "keys": ["MatchID"],
        "recommended_role": "Historical match facts through 2014 where legacy columns are needed; clean blank rows first.",
    },
    "abecklas/fifa-world-cup/WorldCupPlayers.csv": {
        "grain": "One historical player lineup row per match/team/player.",
        "class": "post-match historical lineup/event annotations",
        "keys": ["RoundID", "MatchID", "Team Initials", "Player Name"],
        "recommended_role": "Historical starters/substitutes/positions and terse event-code analysis.",
    },
    "abecklas/fifa-world-cup/WorldCups.csv": {
        "grain": "One World Cup tournament summary.",
        "class": "historical tournament summary",
        "keys": ["Year"],
        "recommended_role": "Tournament-level winners, placements, goals, teams, matches and attendance through 2014.",
    },
    "evangower/fifa-world-cup/wcmatches.csv": {
        "grain": "One historical World Cup match.",
        "class": "post-match historical match data",
        "keys": ["year", "home_team", "away_team", "date", "stage"],
        "recommended_role": "Preferred clean historical match-level table for 1930-2018 result/outcome analyses.",
    },
    "evangower/fifa-world-cup/worldcups.csv": {
        "grain": "One World Cup tournament summary.",
        "class": "historical tournament summary",
        "keys": ["year"],
        "recommended_role": "Preferred clean tournament-level summary through 2018 in downloaded files.",
    },
}


RELATIONSHIPS = [
    {"from_table": "2026.matches", "from_columns": ["home_team_id", "away_team_id"], "to_table": "2026.teams", "to_columns": ["team_id"], "status": "verified"},
    {"from_table": "2026.matches", "from_columns": ["stage_id"], "to_table": "2026.tournament_stages", "to_columns": ["stage_id"], "status": "verified"},
    {"from_table": "2026.matches", "from_columns": ["venue_id"], "to_table": "2026.venues", "to_columns": ["venue_id"], "status": "verified"},
    {"from_table": "2026.matches", "from_columns": ["referee_id"], "to_table": "2026.referees", "to_columns": ["referee_id"], "status": "verified"},
    {"from_table": "2026.matches", "from_columns": ["player_of_the_match_id"], "to_table": "2026.squads_and_players", "to_columns": ["player_id"], "status": "nullable, verified for non-null values"},
    {"from_table": "2026.match_events", "from_columns": ["match_id"], "to_table": "2026.matches", "to_columns": ["match_id"], "status": "verified"},
    {"from_table": "2026.match_events", "from_columns": ["team_id"], "to_table": "2026.teams", "to_columns": ["team_id"], "status": "verified"},
    {"from_table": "2026.match_events", "from_columns": ["player_id"], "to_table": "2026.squads_and_players", "to_columns": ["player_id"], "status": "verified"},
    {"from_table": "2026.match_lineups", "from_columns": ["match_id"], "to_table": "2026.matches", "to_columns": ["match_id"], "status": "verified"},
    {"from_table": "2026.match_lineups", "from_columns": ["team_id"], "to_table": "2026.teams", "to_columns": ["team_id"], "status": "verified"},
    {"from_table": "2026.match_lineups", "from_columns": ["player_id"], "to_table": "2026.squads_and_players", "to_columns": ["player_id"], "status": "verified"},
    {"from_table": "2026.match_team_stats", "from_columns": ["match_id"], "to_table": "2026.matches", "to_columns": ["match_id"], "status": "verified"},
    {"from_table": "2026.match_team_stats", "from_columns": ["team_id"], "to_table": "2026.teams", "to_columns": ["team_id"], "status": "verified"},
    {"from_table": "2026.player_stats", "from_columns": ["player_id"], "to_table": "2026.squads_and_players", "to_columns": ["player_id"], "status": "verified"},
    {"from_table": "2026.player_stats", "from_columns": ["team_id"], "to_table": "2026.teams", "to_columns": ["team_id"], "status": "verified"},
    {"from_table": "historical_abecklas.WorldCupPlayers", "from_columns": ["matchid"], "to_table": "historical_abecklas.WorldCupMatches", "to_columns": ["matchid"], "status": "verified for non-null match IDs after cleanup"},
    {"from_table": "historical_abecklas.WorldCupMatches", "from_columns": ["year"], "to_table": "historical_abecklas.WorldCups", "to_columns": ["year"], "status": "verified after cleanup"},
    {"from_table": "historical_evangower.wcmatches", "from_columns": ["year"], "to_table": "historical_evangower.worldcups", "to_columns": ["year"], "status": "verified"},
]


def snake(name: str) -> str:
    s = re.sub(r"[^0-9a-zA-Z]+", "_", name.strip()).strip("_").lower()
    return re.sub(r"_+", "_", s)


def table_id_from_path(path: Path) -> str:
    dataset_dir = path.parent.name
    table = path.stem
    if dataset_dir.startswith("mominullptr"):
        prefix = "2026"
    elif dataset_dir.startswith("abecklas"):
        prefix = "historical_abecklas"
    elif dataset_dir.startswith("evangower"):
        prefix = "historical_evangower"
    else:
        prefix = dataset_dir
    return f"{prefix}.{table}"


def clean_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    out.columns = [snake(c) for c in out.columns]
    for col in out.select_dtypes(include=["object", "string"]).columns:
        out[col] = out[col].map(lambda x: x.strip() if isinstance(x, str) else x)
        out[col] = out[col].replace({"": pd.NA})
    out = out.dropna(how="all")
    for col in out.columns:
        if col.endswith("date") or col in {"date", "datetime", "last_updated", "last_verified", "date_of_birth"}:
            parsed = pd.to_datetime(out[col], errors="coerce")
            if parsed.notna().sum() > 0:
                out[col] = parsed.dt.strftime("%Y-%m-%d")
    return out


def value_profile(series: pd.Series) -> dict:
    non_null = series.dropna()
    result = {
        "dtype": str(series.dtype),
        "non_null": int(non_null.shape[0]),
        "nulls": int(series.isna().sum()),
        "null_pct": round(float(series.isna().mean() * 100), 2),
        "distinct": int(non_null.nunique(dropna=True)),
        "sample_values": [str(x) for x in non_null.drop_duplicates().head(5).tolist()],
    }
    if pd.api.types.is_numeric_dtype(series) and non_null.shape[0]:
        result.update(
            {
                "min": float(non_null.min()),
                "max": float(non_null.max()),
                "mean": round(float(non_null.mean()), 4),
            }
        )
    else:
        vc = non_null.astype(str).value_counts().head(8)
        result["top_values"] = [{"value": str(k), "count": int(v)} for k, v in vc.items()]
    return result


def uniqueness(df: pd.DataFrame, cols: list[str]) -> dict:
    present = [c for c in cols if c in df.columns]
    if not present:
        return {"columns_present": [], "unique": None, "duplicate_rows": None, "null_key_rows": None}
    duplicated = int(df.duplicated(subset=present, keep=False).sum())
    null_rows = int(df[present].isna().any(axis=1).sum())
    return {
        "columns_present": present,
        "unique": duplicated == 0 and null_rows == 0,
        "duplicate_rows": duplicated,
        "null_key_rows": null_rows,
    }


def profile_table(path: Path) -> tuple[dict, pd.DataFrame]:
    raw = pd.read_csv(path)
    cleaned = clean_dataframe(raw)
    rel = f"{path.parent.name}/{path.name}"
    source_ref = None
    for ref, info in DATASETS.items():
        if path.parent.name == info["local_dir"]:
            source_ref = ref
            break
    note_key = f"{source_ref}/{path.name}" if source_ref else rel
    notes = TABLE_NOTES.get(note_key, {})
    key_cols = [snake(c) for c in notes.get("keys", [])]
    table_profile = {
        "table_id": table_id_from_path(path),
        "source_dataset": source_ref,
        "source_file": str(path.relative_to(ROOT)),
        "clean_file_csv": f"data/clean/{table_id_from_path(path).replace('.', '__')}.csv",
        "clean_file_parquet": f"data/clean/{table_id_from_path(path).replace('.', '__')}.parquet",
        "rows_raw": int(raw.shape[0]),
        "rows_clean": int(cleaned.shape[0]),
        "columns_raw": list(raw.columns),
        "columns_clean": list(cleaned.columns),
        "grain": notes.get("grain", "Inferred table grain not manually assigned."),
        "data_class": notes.get("class", "unspecified"),
        "recommended_role": notes.get("recommended_role", ""),
        "candidate_key": key_cols,
        "candidate_key_check": uniqueness(cleaned, key_cols),
        "columns": {col: value_profile(cleaned[col]) for col in cleaned.columns},
    }
    if raw.shape[0] != cleaned.shape[0]:
        table_profile["row_cleanup_note"] = f"Dropped {raw.shape[0] - cleaned.shape[0]} all-null rows."
    return table_profile, cleaned


def load_metadata() -> dict:
    out = {}
    for ref, info in DATASETS.items():
        p = META / f"{info['local_dir']}.json"
        if p.exists():
            with p.open() as f:
                meta = json.load(f)
            out[ref] = {
                "title": meta.get("title"),
                "subtitle": meta.get("subtitle"),
                "last_updated": meta.get("lastUpdated"),
                "current_version": meta.get("currentVersionNumber"),
                "download_count": meta.get("downloadCount"),
                "vote_count": meta.get("voteCount"),
                "usability_rating": meta.get("usabilityRating"),
                **info,
            }
        else:
            out[ref] = info
    return out


def validate_relationships(relationships: list[dict], clean_tables: dict[str, pd.DataFrame]) -> list[dict]:
    validated = []
    for rel in relationships:
        item = dict(rel)
        left = clean_tables.get(rel["from_table"])
        right = clean_tables.get(rel["to_table"])
        if left is None or right is None:
            item["validation"] = {"checked": False, "reason": "table id not present in cleaned bundle"}
            validated.append(item)
            continue
        to_cols = rel["to_columns"]
        if len(to_cols) != 1:
            item["validation"] = {"checked": False, "reason": "multi-column target validation not implemented"}
            validated.append(item)
            continue
        target = to_cols[0]
        if target not in right.columns:
            item["validation"] = {"checked": False, "reason": f"target column {target} missing"}
            validated.append(item)
            continue
        target_values = set(right[target].dropna().tolist())
        checks = []
        for col in rel["from_columns"]:
            if col not in left.columns:
                checks.append({"column": col, "checked": False, "reason": "source column missing"})
                continue
            values = left[col].dropna()
            missing = sorted(set(values.tolist()) - target_values)
            checks.append(
                {
                    "column": col,
                    "checked": True,
                    "non_null_source_rows": int(values.shape[0]),
                    "missing_distinct_values": len(missing),
                    "sample_missing_values": [str(x) for x in missing[:10]],
                    "passes": len(missing) == 0,
                }
            )
        item["validation"] = {"checked": True, "column_checks": checks, "passes": all(c.get("passes", False) for c in checks)}
        validated.append(item)
    return validated


def write_markdown(dictionary: dict) -> None:
    lines = [
        "# World Cup Kaggle Data Dictionary",
        "",
        f"Generated: {dictionary['generated_at']}",
        "",
        "## Datasets",
    ]
    for ref, meta in dictionary["datasets"].items():
        lines += [
            f"### {ref}",
            f"- URL: {meta['url']}",
            f"- Scope: {meta['scope']}",
            f"- Role: {meta['primary_use']}",
            f"- License: {meta.get('license')}",
            f"- Kaggle last updated: {meta.get('last_updated')}",
            "",
        ]
    lines += ["## Tables"]
    for table in dictionary["tables"]:
        lines += [
            f"### {table['table_id']}",
            f"- Source file: `{table['source_file']}`",
            f"- Clean files: `{table['clean_file_csv']}`, `{table['clean_file_parquet']}`",
            f"- Grain: {table['grain']}",
            f"- Class: {table['data_class']}",
            f"- Rows: raw={table['rows_raw']}, clean={table['rows_clean']}",
            f"- Candidate key: `{', '.join(table['candidate_key'])}`; check={table['candidate_key_check']}",
            f"- Recommended role: {table['recommended_role']}",
            "",
            "| Column | dtype | non-null | null % | distinct | range/top values |",
            "|---|---:|---:|---:|---:|---|",
        ]
        for col, prof in table["columns"].items():
            if "min" in prof:
                values = f"{prof['min']} to {prof['max']}"
            else:
                values = "; ".join(f"{x['value']} ({x['count']})" for x in prof.get("top_values", [])[:4])
            lines.append(f"| `{col}` | {prof['dtype']} | {prof['non_null']} | {prof['null_pct']} | {prof['distinct']} | {values} |")
        lines.append("")
    lines += [
        "## Join Map",
        "",
        "| From | Columns | To | Columns | Status |",
        "|---|---|---|---|---|",
    ]
    for rel in dictionary["relationships"]:
        validation = rel.get("validation", {})
        if validation.get("checked"):
            status = f"{rel['status']}; validation passes={validation.get('passes')}"
        else:
            status = f"{rel['status']}; not checked: {validation.get('reason')}"
        lines.append(f"| {rel['from_table']} | `{', '.join(rel['from_columns'])}` | {rel['to_table']} | `{', '.join(rel['to_columns'])}` | {status} |")
    lines += ["", "## Cleaning Notes"]
    for note in dictionary["cleaning_notes"]:
        lines.append(f"- {note}")
    (OUT / "data_dictionary.md").write_text("\n".join(lines) + "\n")


def main() -> None:
    OUT.mkdir(exist_ok=True)
    CLEAN.mkdir(exist_ok=True)
    tables = []
    clean_tables = {}
    for path in sorted(RAW.glob("*/*.csv")):
        profile, cleaned = profile_table(path)
        base = profile["table_id"].replace(".", "__")
        cleaned.to_csv(CLEAN / f"{base}.csv", index=False)
        cleaned.to_parquet(CLEAN / f"{base}.parquet", index=False)
        tables.append(profile)
        clean_tables[profile["table_id"]] = cleaned

    relationships = validate_relationships(RELATIONSHIPS, clean_tables)
    dictionary = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "campaign": "World Cup — Surprising Truths",
        "purpose": "Layer 1 foundation: data dictionary and cleaned Kaggle bundle for World Cup discovery/visualization experiments.",
        "datasets": load_metadata(),
        "tables": tables,
        "relationships": relationships,
        "cleaning_notes": [
            "Column names normalized to snake_case in cleaned outputs; raw files are preserved separately.",
            "String columns were stripped of surrounding whitespace and empty strings normalized to null.",
            "All-null rows were dropped. This is material for abecklas WorldCupMatches.csv, whose raw file contains many trailing blank rows.",
            "Date-like columns were parsed and emitted as ISO yyyy-mm-dd strings when parseable.",
            "The 2026 dataset is post-match and in-progress as of the downloaded Kaggle version; experiments must state the download/version date before claiming tournament-wide truths.",
            "Historical datasets differ in coverage: abecklas downloaded files end at 2014; evangower downloaded files include tournaments through 2018. Neither downloaded historical bundle includes 2022 match-level results.",
        ],
        "known_gaps_and_traps": [
            "The 2026 dataset contains completed-match statistics and tournament metadata; because the tournament is in progress, final-stage/scheduled coverage can change in later Kaggle versions.",
            "The 2026 squads/player names include accents and some inconsistent transliteration in denormalized fields; prefer integer IDs for joins.",
            "abecklas WorldCupMatches.csv has 4,572 raw rows but far fewer non-empty match rows after cleanup; do not analyze raw row counts as match counts.",
            "abecklas WorldCups.csv stores attendance with dot thousands separators as strings, while evangower worldcups.csv stores numeric attendance.",
            "Historical team names vary across datasets, e.g. USA vs United States and Czechia/Czechoslovakia; join historical sources by careful normalization, not naive team-name equality.",
            "WorldCupPlayers.Event contains compact event codes in one text field; downstream event analyses need a parser and manual validation against FIFA conventions.",
        ],
    }
    (OUT / "data_dictionary.json").write_text(json.dumps(dictionary, indent=2, ensure_ascii=False))
    write_markdown(dictionary)
    bundle = OUT / "cleaned_world_cup_bundle.zip"
    if bundle.exists():
        bundle.unlink()
    with zipfile.ZipFile(bundle, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for p in sorted(CLEAN.glob("*")):
            zf.write(p, p.relative_to(ROOT))
        for p in [OUT / "data_dictionary.json", OUT / "data_dictionary.md"]:
            zf.write(p, p.relative_to(ROOT))
    print(json.dumps({"tables": len(tables), "dictionary": str(OUT / "data_dictionary.json"), "bundle": str(bundle)}, indent=2))


if __name__ == "__main__":
    main()
