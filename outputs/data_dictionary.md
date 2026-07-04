# World Cup Kaggle Data Dictionary

Generated: 2026-07-04T13:42:19.680523+00:00

## Datasets
### mominullptr/fifa-world-cup-2026-dataset
- URL: https://www.kaggle.com/datasets/mominullptr/fifa-world-cup-2026-dataset
- Scope: 2026 tournament, relational, updated during the tournament
- Role: Current-tournament match, event, lineup, squad, player-stat, venue and referee discovery.
- License: CC0: Public Domain
- Kaggle last updated: 2026-07-04T05:13:07.543Z

### abecklas/fifa-world-cup
- URL: https://www.kaggle.com/datasets/abecklas/fifa-world-cup
- Scope: Historical World Cups, 1930-2014 in source files
- Role: Legacy player lineup/event annotations and tournament summaries; needs blank-row cleanup.
- License: CC0: Public Domain
- Kaggle last updated: 2018-04-23T13:40:35.857Z

### evangower/fifa-world-cup
- URL: https://www.kaggle.com/datasets/evangower/fifa-world-cup
- Scope: Historical World Cup matches and tournaments, 1930-2018 in downloaded files
- Role: Clean match-level historical results with dates, stage, outcome and winner/loser fields.
- License: CC0: Public Domain
- Kaggle last updated: 2022-11-07T16:29:25.423Z

## Tables
### historical_abecklas.WorldCupMatches
- Source file: `data/raw/abecklas_fifa-world-cup/WorldCupMatches.csv`
- Clean files: `data/clean/historical_abecklas__WorldCupMatches.csv`, `data/clean/historical_abecklas__WorldCupMatches.parquet`
- Grain: One historical match row before cleanup; source contains trailing blank rows.
- Class: post-match historical match data
- Rows: raw=4572, clean=852
- Candidate key: `matchid`; check={'columns_present': ['matchid'], 'unique': False, 'duplicate_rows': 32, 'null_key_rows': 0}
- Recommended role: Historical match facts through 2014 where legacy columns are needed; clean blank rows first.

| Column | dtype | non-null | null % | distinct | range/top values |
|---|---:|---:|---:|---:|---|
| `year` | float64 | 852 | 0.0 | 20 | 1930.0 to 2014.0 |
| `datetime` | str | 842 | 1.17 | 329 | 1934-05-27 (8); 1958-06-08 (8); 1958-06-15 (8); 1958-06-11 (7) |
| `stage` | str | 852 | 0.0 | 23 | Round of 16 (72); Quarter-finals (66); Group 1 (62); Group B (60) |
| `stadium` | str | 852 | 0.0 | 181 | Estadio Azteca (19); Jalisco (14); Olympiastadion (14); Nou Camp - Estadio Le�n (11) |
| `city` | str | 852 | 0.0 | 151 | Mexico City (23); Montevideo (18); Rio De Janeiro (18); Guadalajara (17) |
| `home_team_name` | str | 852 | 0.0 | 78 | Brazil (82); Italy (57); Argentina (54); Germany FR (43) |
| `home_team_goals` | float64 | 852 | 0.0 | 11 | 0.0 to 10.0 |
| `away_team_goals` | float64 | 852 | 0.0 | 7 | 0.0 to 7.0 |
| `away_team_name` | str | 852 | 0.0 | 83 | Mexico (38); France (30); Spain (29); Argentina (27) |
| `win_conditions` | str | 65 | 92.37 | 42 | Italy win after extra time (5); Argentina win after extra time (4); Germany win after extra time (4); England win after extra time (3) |
| `attendance` | float64 | 850 | 0.23 | 622 | 2000.0 to 173850.0 |
| `half_time_home_goals` | float64 | 852 | 0.0 | 7 | 0.0 to 6.0 |
| `half_time_away_goals` | float64 | 852 | 0.0 | 6 | 0.0 to 5.0 |
| `referee` | str | 852 | 0.0 | 366 | Ravshan IRMATOV (UZB) (10); QUINIOU Joel (FRA) (8); RODRIGUEZ Marco (MEX) (8); LARRIONDA Jorge (URU) (8) |
| `assistant_1` | str | 852 | 0.0 | 387 | BERANEK Alois (AUT) (7); GONZALEZ ARCHUNDIA Alfonso (MEX) (7); VERGARA Hector (CAN) (7); HERMANS Peter (BEL) (7) |
| `assistant_2` | str | 852 | 0.0 | 408 | KOCHKAROV Bakhadyr (KGZ) (10); LISTKIEWICZ Michal (POL) (7); VERGARA Hector (CAN) (7); VROMANS Walter (BEL) (7) |
| `roundid` | float64 | 852 | 0.0 | 101 | 201.0 to 97410600.0 |
| `matchid` | float64 | 852 | 0.0 | 836 | 25.0 to 300186515.0 |
| `home_team_initials` | str | 852 | 0.0 | 77 | BRA (82); ITA (57); ARG (54); FRG (43) |
| `away_team_initials` | str | 852 | 0.0 | 82 | MEX (38); FRA (30); ESP (29); ARG (27) |

### historical_abecklas.WorldCupPlayers
- Source file: `data/raw/abecklas_fifa-world-cup/WorldCupPlayers.csv`
- Clean files: `data/clean/historical_abecklas__WorldCupPlayers.csv`, `data/clean/historical_abecklas__WorldCupPlayers.parquet`
- Grain: One historical player lineup row per match/team/player.
- Class: post-match historical lineup/event annotations
- Rows: raw=37784, clean=37784
- Candidate key: `roundid, matchid, team_initials, player_name`; check={'columns_present': ['roundid', 'matchid', 'team_initials', 'player_name'], 'unique': False, 'duplicate_rows': 1510, 'null_key_rows': 0}
- Recommended role: Historical starters/substitutes/positions and terse event-code analysis.

| Column | dtype | non-null | null % | distinct | range/top values |
|---|---:|---:|---:|---:|---|
| `roundid` | int64 | 37784 | 0.0 | 101 | 201.0 to 97410600.0 |
| `matchid` | int64 | 37784 | 0.0 | 836 | 25.0 to 300186515.0 |
| `team_initials` | str | 37784 | 0.0 | 82 | BRA (2403); ITA (1843); ARG (1807); ENG (1378) |
| `coach_name` | str | 37784 | 0.0 | 335 | SCOLARI Luiz Felipe (BRA) (575); SCHOEN Helmut (FRG) (550); PARREIRA Carlos Alberto (BRA) (514); MILUTINOVIC Bora (YUG) (443) |
| `line_up` | str | 37784 | 0.0 | 2 | N (19040); S (18744) |
| `shirt_number` | int64 | 37784 | 0.0 | 24 | 0.0 to 23.0 |
| `player_name` | str | 37784 | 0.0 | 7638 | RONALDO (33); KLOSE (32); OSCAR (28); M�LLER (28) |
| `position` | str | 4143 | 89.04 | 3 | GK (2441); C (1510); GKC (192) |
| `event` | str | 9069 | 76.0 | 1893 | OH46' (247); IH46' (206); Y1' (87); I77' (78) |

### historical_abecklas.WorldCups
- Source file: `data/raw/abecklas_fifa-world-cup/WorldCups.csv`
- Clean files: `data/clean/historical_abecklas__WorldCups.csv`, `data/clean/historical_abecklas__WorldCups.parquet`
- Grain: One World Cup tournament summary.
- Class: historical tournament summary
- Rows: raw=20, clean=20
- Candidate key: `year`; check={'columns_present': ['year'], 'unique': True, 'duplicate_rows': 0, 'null_key_rows': 0}
- Recommended role: Tournament-level winners, placements, goals, teams, matches and attendance through 2014.

| Column | dtype | non-null | null % | distinct | range/top values |
|---|---:|---:|---:|---:|---|
| `year` | int64 | 20 | 0.0 | 20 | 1930.0 to 2014.0 |
| `country` | str | 20 | 0.0 | 15 | Italy (2); France (2); Brazil (2); Mexico (2) |
| `winner` | str | 20 | 0.0 | 9 | Brazil (5); Italy (4); Germany FR (3); Uruguay (2) |
| `runners_up` | str | 20 | 0.0 | 10 | Argentina (3); Germany FR (3); Netherlands (3); Czechoslovakia (2) |
| `third` | str | 20 | 0.0 | 14 | Germany (3); Brazil (2); Sweden (2); France (2) |
| `fourth` | str | 20 | 0.0 | 16 | Uruguay (3); Yugoslavia (2); Brazil (2); Austria (1) |
| `goalsscored` | int64 | 20 | 0.0 | 17 | 70.0 to 171.0 |
| `qualifiedteams` | int64 | 20 | 0.0 | 5 | 13.0 to 32.0 |
| `matchesplayed` | int64 | 20 | 0.0 | 9 | 17.0 to 64.0 |
| `attendance` | str | 20 | 0.0 | 20 | 590.549 (1); 363.000 (1); 375.700 (1); 1.045.246 (1) |

### historical_evangower.wcmatches
- Source file: `data/raw/evangower_fifa-world-cup/wcmatches.csv`
- Clean files: `data/clean/historical_evangower__wcmatches.csv`, `data/clean/historical_evangower__wcmatches.parquet`
- Grain: One historical World Cup match.
- Class: post-match historical match data
- Rows: raw=900, clean=900
- Candidate key: `year, home_team, away_team, date, stage`; check={'columns_present': ['year', 'home_team', 'away_team', 'date', 'stage'], 'unique': True, 'duplicate_rows': 0, 'null_key_rows': 0}
- Recommended role: Preferred clean historical match-level table for 1930-2018 result/outcome analyses.

| Column | dtype | non-null | null % | distinct | range/top values |
|---|---:|---:|---:|---:|---|
| `year` | int64 | 900 | 0.0 | 21 | 1930.0 to 2018.0 |
| `country` | str | 900 | 0.0 | 17 | Germany (102); Brazil (86); Mexico (84); France (82) |
| `city` | str | 900 | 0.0 | 161 | Mexico City (23); Montevideo (18); Guadalajara (17); Rio de Janeiro (15) |
| `stage` | str | 900 | 0.0 | 20 | Round of 16 (89); Group A (69); Group B (69); Quarterfinals (66) |
| `home_team` | str | 900 | 0.0 | 81 | Brazil (84); Argentina (60); Italy (49); West Germany (43) |
| `away_team` | str | 900 | 0.0 | 82 | Uruguay (37); Italy (34); Spain (33); England (33) |
| `home_score` | int64 | 900 | 0.0 | 11 | 0.0 to 10.0 |
| `away_score` | int64 | 900 | 0.0 | 9 | 0.0 to 8.0 |
| `outcome` | str | 900 | 0.0 | 3 | H (429); A (302); D (169) |
| `win_conditions` | str | 62 | 93.11 | 48 | Italy won in AET (5); England won in AET (3); Argentina won in AET (3); Belgium won in AET (2) |
| `winning_team` | str | 731 | 18.78 | 66 | Brazil (76); Argentina (47); Italy (46); West Germany (40) |
| `losing_team` | str | 731 | 18.78 | 85 | Mexico (29); Argentina (24); England (22); France (21) |
| `date` | str | 900 | 0.0 | 355 | 1934-05-27 (8); 1958-06-08 (8); 1958-06-15 (8); 1958-06-11 (7) |
| `month` | str | 900 | 0.0 | 3 | Jun (727); Jul (150); May (23) |
| `dayofweek` | str | 900 | 0.0 | 7 | Sunday (196); Saturday (152); Wednesday (148); Tuesday (119) |

### historical_evangower.worldcups
- Source file: `data/raw/evangower_fifa-world-cup/worldcups.csv`
- Clean files: `data/clean/historical_evangower__worldcups.csv`, `data/clean/historical_evangower__worldcups.parquet`
- Grain: One World Cup tournament summary.
- Class: historical tournament summary
- Rows: raw=21, clean=21
- Candidate key: `year`; check={'columns_present': ['year'], 'unique': True, 'duplicate_rows': 0, 'null_key_rows': 0}
- Recommended role: Preferred clean tournament-level summary through 2018 in downloaded files.

| Column | dtype | non-null | null % | distinct | range/top values |
|---|---:|---:|---:|---:|---|
| `year` | int64 | 21 | 0.0 | 21 | 1930.0 to 2018.0 |
| `host` | str | 21 | 0.0 | 16 | Italy (2); France (2); Brazil (2); Mexico (2) |
| `winner` | str | 21 | 0.0 | 9 | Brazil (5); Italy (4); West Germany (3); Uruguay (2) |
| `second` | str | 21 | 0.0 | 11 | Argentina (3); West Germany (3); Netherlands (3); Czechoslovakia (2) |
| `third` | str | 21 | 0.0 | 15 | Germany (3); Brazil (2); Sweden (2); France (2) |
| `fourth` | str | 21 | 0.0 | 16 | Uruguay (3); Yugoslavia (2); Brazil (2); England (2) |
| `goals_scored` | int64 | 21 | 0.0 | 18 | 70.0 to 171.0 |
| `teams` | int64 | 21 | 0.0 | 5 | 13.0 to 32.0 |
| `games` | int64 | 21 | 0.0 | 9 | 17.0 to 64.0 |
| `attendance` | int64 | 21 | 0.0 | 21 | 395000.0 to 3568567.0 |

### 2026.match_events
- Source file: `data/raw/mominullptr_fifa-world-cup-2026-dataset/match_events.csv`
- Clean files: `data/clean/2026__match_events.csv`, `data/clean/2026__match_events.parquet`
- Grain: One recorded event per match minute/player/team in completed 2026 matches.
- Class: post-match event data
- Rows: raw=694, clean=694
- Candidate key: `event_id`; check={'columns_present': ['event_id'], 'unique': True, 'duplicate_rows': 0, 'null_key_rows': 0}
- Recommended role: Goal, assist, card and VAR event mining; join match_id/team_id/player_id.

| Column | dtype | non-null | null % | distinct | range/top values |
|---|---:|---:|---:|---:|---|
| `event_id` | int64 | 694 | 0.0 | 694 | 1.0 to 694.0 |
| `match_id` | int64 | 694 | 0.0 | 88 | 1.0 to 88.0 |
| `minute` | int64 | 694 | 0.0 | 97 | 2.0 to 121.0 |
| `event_type` | str | 694 | 0.0 | 7 | Goal (257); Yellow Card (218); Assist (170); Penalty Shootout Goal (18) |
| `team_id` | int64 | 694 | 0.0 | 48 | 1.0 to 48.0 |
| `player_id` | int64 | 694 | 0.0 | 422 | 2.0 to 1239.0 |

### 2026.match_lineups
- Source file: `data/raw/mominullptr_fifa-world-cup-2026-dataset/match_lineups.csv`
- Clean files: `data/clean/2026__match_lineups.csv`, `data/clean/2026__match_lineups.parquet`
- Grain: One player appearance slot per match/team/player in completed 2026 matches.
- Class: post-match lineup data
- Rows: raw=4576, clean=4576
- Candidate key: `lineup_id`; check={'columns_present': ['lineup_id'], 'unique': True, 'duplicate_rows': 0, 'null_key_rows': 0}
- Recommended role: Starting XI, minutes, tactical-position and squad-usage analysis.

| Column | dtype | non-null | null % | distinct | range/top values |
|---|---:|---:|---:|---:|---|
| `lineup_id` | int64 | 4576 | 0.0 | 4576 | 1.0 to 4576.0 |
| `match_id` | int64 | 4576 | 0.0 | 88 | 1.0 to 88.0 |
| `player_id` | int64 | 4576 | 0.0 | 1248 | 1.0 to 1248.0 |
| `team_id` | int64 | 4576 | 0.0 | 48 | 1.0 to 48.0 |
| `is_starting_xi` | int64 | 4576 | 0.0 | 2 | 0.0 to 1.0 |
| `tactical_position` | str | 4576 | 0.0 | 4 | DEF (1537); MID (1355); FWD (1152); GK (532) |
| `minutes_played` | int64 | 4576 | 0.0 | 99 | 0.0 to 120.0 |

### 2026.match_team_stats
- Source file: `data/raw/mominullptr_fifa-world-cup-2026-dataset/match_team_stats.csv`
- Clean files: `data/clean/2026__match_team_stats.csv`, `data/clean/2026__match_team_stats.parquet`
- Grain: One team per match in completed 2026 matches.
- Class: post-match team statistics
- Rows: raw=156, clean=156
- Candidate key: `match_id, team_id`; check={'columns_present': ['match_id', 'team_id'], 'unique': True, 'duplicate_rows': 0, 'null_key_rows': 0}
- Recommended role: Possession, shots, corners, fouls, offsides, saves and xG-adjacent analysis.

| Column | dtype | non-null | null % | distinct | range/top values |
|---|---:|---:|---:|---:|---|
| `match_id` | int64 | 156 | 0.0 | 78 | 1.0 to 88.0 |
| `team_id` | int64 | 156 | 0.0 | 48 | 1.0 to 48.0 |
| `possession_pct` | float64 | 152 | 2.56 | 52 | 19.0 to 76.0 |
| `total_shots` | float64 | 152 | 2.56 | 30 | 2.0 to 33.0 |
| `shots_on_target` | float64 | 152 | 2.56 | 14 | 0.0 to 15.0 |
| `corners` | float64 | 150 | 3.85 | 16 | 0.0 to 19.0 |
| `fouls` | float64 | 152 | 2.56 | 18 | 1.0 to 22.0 |
| `offsides` | float64 | 150 | 3.85 | 6 | 0.0 to 5.0 |
| `saves` | float64 | 150 | 3.85 | 11 | 0.0 to 15.0 |
| `player_of_the_match` | str | 76 | 51.28 | 65 | José Vozinha (3); Lionel Andrés Messi (3); Julián Andrés Quinones (2); Folarin Jolaoluwa Balogun (2) |
| `data_source` | str | 156 | 0.0 | 2 | fifa.com (96); sofascore.com (60) |
| `last_updated` | str | 156 | 0.0 | 8 | 2026-06-24 (88); 2026-06-25 (16); 2026-06-28 (12); 2026-06-30 (12) |

### 2026.matches
- Source file: `data/raw/mominullptr_fifa-world-cup-2026-dataset/matches.csv`
- Clean files: `data/clean/2026__matches.csv`, `data/clean/2026__matches.parquet`
- Grain: One row per scheduled or completed 2026 World Cup match.
- Class: post-match facts plus schedule metadata
- Rows: raw=89, clean=89
- Candidate key: `match_id`; check={'columns_present': ['match_id'], 'unique': True, 'duplicate_rows': 0, 'null_key_rows': 0}
- Recommended role: Canonical 2026 match fact table; join by *_team_id, venue_id, stage_id, referee_id.

| Column | dtype | non-null | null % | distinct | range/top values |
|---|---:|---:|---:|---:|---|
| `match_id` | int64 | 89 | 0.0 | 89 | 1.0 to 89.0 |
| `date` | str | 89 | 0.0 | 24 | 2026-06-26 (6); 2026-06-27 (6); 2026-06-13 (4); 2026-06-14 (4) |
| `kickoff_time_utc` | str | 89 | 0.0 | 19 | 18:00 (23); 22:00 (13); 15:00 (11); 21:00 (11) |
| `stage_id` | int64 | 89 | 0.0 | 3 | 1.0 to 3.0 |
| `venue_id` | int64 | 89 | 0.0 | 16 | 1.0 to 16.0 |
| `home_team_id` | int64 | 89 | 0.0 | 48 | 1.0 to 48.0 |
| `away_team_id` | int64 | 89 | 0.0 | 48 | 1.0 to 48.0 |
| `home_score` | float64 | 88 | 1.12 | 8 | 0.0 to 7.0 |
| `away_score` | float64 | 88 | 1.12 | 6 | 0.0 to 5.0 |
| `home_penalty_score` | float64 | 3 | 96.63 | 2 | 2.0 to 3.0 |
| `away_penalty_score` | float64 | 3 | 96.63 | 2 | 3.0 to 4.0 |
| `status` | str | 89 | 0.0 | 2 | Completed (88); Scheduled (1) |
| `result_type` | str | 88 | 1.12 | 3 | Regular (83); Penalties (3); AET (2) |
| `home_xg` | float64 | 88 | 1.12 | 69 | 0.13 to 4.82 |
| `away_xg` | float64 | 88 | 1.12 | 67 | 0.08 to 3.58 |
| `referee_id` | int64 | 89 | 0.0 | 28 | 1.0 to 28.0 |
| `player_of_the_match_id` | float64 | 86 | 3.37 | 71 | 7.0 to 1207.0 |

### 2026.matches_detailed
- Source file: `data/raw/mominullptr_fifa-world-cup-2026-dataset/matches_detailed.csv`
- Clean files: `data/clean/2026__matches_detailed.csv`, `data/clean/2026__matches_detailed.parquet`
- Grain: One denormalized row per 2026 World Cup match.
- Class: post-match denormalized convenience table
- Rows: raw=89, clean=89
- Candidate key: `match_id`; check={'columns_present': ['match_id'], 'unique': True, 'duplicate_rows': 0, 'null_key_rows': 0}
- Recommended role: Human-readable convenience table; prefer normalized tables for joins.

| Column | dtype | non-null | null % | distinct | range/top values |
|---|---:|---:|---:|---:|---|
| `match_id` | int64 | 89 | 0.0 | 89 | 1.0 to 89.0 |
| `date` | str | 89 | 0.0 | 24 | 2026-06-26 (6); 2026-06-27 (6); 2026-06-13 (4); 2026-06-14 (4) |
| `kickoff_time_utc` | str | 89 | 0.0 | 19 | 18:00 (23); 22:00 (13); 15:00 (11); 21:00 (11) |
| `stage_name` | str | 89 | 0.0 | 3 | Group Stage (72); Round of 32 (16); Round of 16 (1) |
| `stadium_name` | str | 89 | 0.0 | 16 | New York New Jersey Stadium (MetLife Stadium) (8); Los Angeles Stadium (SoFi Stadium) (7); Boston Stadium (Gillette Stadium) (7); Seattle Stadium (Lumen Field) (6) |
| `city` | str | 89 | 0.0 | 16 | East Rutherford (8); Inglewood (7); Foxborough (7); Seattle (6) |
| `country` | str | 89 | 0.0 | 3 | USA (68); MEX (12); CAN (9) |
| `home_team_name` | str | 89 | 0.0 | 48 | Mexico (3); Canada (3); USA (3); Brazil (3) |
| `home_fifa_code` | str | 89 | 0.0 | 48 | MEX (3); CAN (3); USA (3); BRA (3) |
| `away_team_name` | str | 89 | 0.0 | 48 | Paraguay (4); Bosnia and Herzegovina (3); Morocco (3); Japan (3) |
| `away_fifa_code` | str | 89 | 0.0 | 48 | PAR (4); BIH (3); MAR (3); JPN (3) |
| `home_score` | float64 | 88 | 1.12 | 8 | 0.0 to 7.0 |
| `away_score` | float64 | 88 | 1.12 | 6 | 0.0 to 5.0 |
| `home_penalty_score` | float64 | 3 | 96.63 | 2 | 2.0 to 3.0 |
| `away_penalty_score` | float64 | 3 | 96.63 | 2 | 3.0 to 4.0 |
| `status` | str | 89 | 0.0 | 2 | Completed (88); Scheduled (1) |
| `result_type` | str | 88 | 1.12 | 3 | Regular (83); Penalties (3); AET (2) |
| `home_xg` | float64 | 88 | 1.12 | 69 | 0.13 to 4.82 |
| `away_xg` | float64 | 88 | 1.12 | 67 | 0.08 to 3.58 |
| `home_goalkeeper` | str | 88 | 1.12 | 50 | José Raúl Rangel (3); Ramsés Alisson (3); Manuel Peter Neuer (3); Bart Verbruggen (3) |
| `away_goalkeeper` | str | 88 | 1.12 | 53 | Nikola Vasilj (3); Yassine Bounou (3); Zion Suzuki (3); José Vozinha (3) |
| `player_of_the_match_name` | str | 86 | 3.37 | 71 | Lionel Andrés Messi (4); José Vozinha (3); Julián Andrés Quinones (2); Folarin Jolaoluwa Balogun (2) |
| `referee_name` | str | 89 | 0.0 | 28 | Clément Turpin (6); Danny Makkelie (6); Jesús Valenzuela (6); Wilton Sampaio (6) |

### 2026.player_stats
- Source file: `data/raw/mominullptr_fifa-world-cup-2026-dataset/player_stats.csv`
- Clean files: `data/clean/2026__player_stats.csv`, `data/clean/2026__player_stats.parquet`
- Grain: One player tournament-stat row for the 2026 World Cup.
- Class: post-match accumulated player statistics
- Rows: raw=1248, clean=1248
- Candidate key: `player_id`; check={'columns_present': ['player_id'], 'unique': True, 'duplicate_rows': 0, 'null_key_rows': 0}
- Recommended role: Tournament player production and goalkeeper/discipline summaries.

| Column | dtype | non-null | null % | distinct | range/top values |
|---|---:|---:|---:|---:|---|
| `player_id` | int64 | 1248 | 0.0 | 1248 | 1.0 to 1248.0 |
| `player_name` | str | 1248 | 0.0 | 1241 | Mc (7); Ali Ahmed (2); José Raúl Rangel (1); Jorge Eduardo Sanchez (1) |
| `team_id` | int64 | 1248 | 0.0 | 48 | 1.0 to 48.0 |
| `position` | str | 1248 | 0.0 | 4 | DEF (421); MID (369); FWD (313); GK (145) |
| `matches_played` | int64 | 1248 | 0.0 | 5 | 0.0 to 4.0 |
| `matches_started` | int64 | 1248 | 0.0 | 5 | 0.0 to 4.0 |
| `minutes_played` | int64 | 1248 | 0.0 | 320 | 0.0 to 390.0 |
| `goals` | int64 | 1248 | 0.0 | 8 | 0.0 to 7.0 |
| `assists` | int64 | 1248 | 0.0 | 6 | 0.0 to 6.0 |
| `shots` | float64 | 0 | 100.0 | 0 |  |
| `shots_on_target` | float64 | 0 | 100.0 | 0 |  |
| `yellow_cards` | int64 | 1248 | 0.0 | 3 | 0.0 to 2.0 |
| `red_cards` | int64 | 1248 | 0.0 | 2 | 0.0 to 1.0 |
| `penalty_goals` | int64 | 1248 | 0.0 | 2 | 0.0 to 1.0 |
| `own_goals` | int64 | 1248 | 0.0 | 2 | 0.0 to 1.0 |
| `clean_sheets` | float64 | 145 | 88.38 | 5 | 0.0 to 4.0 |
| `saves` | float64 | 145 | 88.38 | 21 | 0.0 to 25.0 |
| `goals_conceded` | float64 | 145 | 88.38 | 11 | 0.0 to 10.0 |
| `average_rating` | float64 | 0 | 100.0 | 0 |  |
| `data_source` | str | 1020 | 18.27 | 1 | sofascore.com (1020) |
| `last_verified` | str | 1248 | 0.0 | 1 | 2026-07-01 (1248) |

### 2026.referees
- Source file: `data/raw/mominullptr_fifa-world-cup-2026-dataset/referees.csv`
- Clean files: `data/clean/2026__referees.csv`, `data/clean/2026__referees.parquet`
- Grain: One referee assigned in the 2026 dataset.
- Class: referee metadata
- Rows: raw=28, clean=28
- Candidate key: `referee_id`; check={'columns_present': ['referee_id'], 'unique': True, 'duplicate_rows': 0, 'null_key_rows': 0}
- Recommended role: Referee country and average-card context.

| Column | dtype | non-null | null % | distinct | range/top values |
|---|---:|---:|---:|---:|---|
| `referee_id` | int64 | 28 | 0.0 | 28 | 1.0 to 28.0 |
| `name` | str | 28 | 0.0 | 28 | Szymon Marciniak (1); Daniele Orsato (1); Michael Oliver (1); Anthony Taylor (1) |
| `country` | str | 28 | 0.0 | 24 | Italy (2); England (2); Brazil (2); Argentina (2) |
| `avg_cards_per_game` | float64 | 16 | 42.86 | 15 | 3.4 to 5.5 |

### 2026.squads_and_players
- Source file: `data/raw/mominullptr_fifa-world-cup-2026-dataset/squads_and_players.csv`
- Clean files: `data/clean/2026__squads_and_players.csv`, `data/clean/2026__squads_and_players.parquet`
- Grain: One rostered player for a 2026 team.
- Class: roster metadata with pre/during-tournament attributes
- Rows: raw=1248, clean=1248
- Candidate key: `player_id`; check={'columns_present': ['player_id'], 'unique': True, 'duplicate_rows': 0, 'null_key_rows': 0}
- Recommended role: Roster age, height, caps, club, market value and national-team goal context.

| Column | dtype | non-null | null % | distinct | range/top values |
|---|---:|---:|---:|---:|---|
| `player_id` | int64 | 1248 | 0.0 | 1248 | 1.0 to 1248.0 |
| `team_id` | int64 | 1248 | 0.0 | 48 | 1.0 to 48.0 |
| `player_name` | str | 1248 | 0.0 | 1241 | Mc (7); Ali Ahmed (2); José Raúl Rangel (1); Jorge Eduardo Sanchez (1) |
| `position` | str | 1248 | 0.0 | 4 | DEF (421); MID (369); FWD (313); GK (145) |
| `club_team` | str | 1248 | 0.0 | 450 | Manchester City FC (19); FC Bayern München (17); Paris Saint-Germain (16); Arsenal FC (15) |
| `market_value_eur` | int64 | 1248 | 0.0 | 92 | 25000.0 to 200000000.0 |
| `caps` | int64 | 1248 | 0.0 | 137 | 0.0 to 229.0 |
| `date_of_birth` | str | 1248 | 0.0 | 1115 | 2001-08-25 (4); 1997-02-24 (3); 2000-07-07 (3); 2000-10-10 (3) |
| `height_cm` | int64 | 1248 | 0.0 | 40 | 160.0 to 205.0 |
| `goals` | int64 | 1248 | 0.0 | 55 | 0.0 to 143.0 |

### 2026.teams
- Source file: `data/raw/mominullptr_fifa-world-cup-2026-dataset/teams.csv`
- Clean files: `data/clean/2026__teams.csv`, `data/clean/2026__teams.parquet`
- Grain: One national team in the 2026 tournament.
- Class: team metadata
- Rows: raw=48, clean=48
- Candidate key: `team_id`; check={'columns_present': ['team_id'], 'unique': True, 'duplicate_rows': 0, 'null_key_rows': 0}
- Recommended role: Team names, FIFA codes, groups, confederations, ranking and Elo.

| Column | dtype | non-null | null % | distinct | range/top values |
|---|---:|---:|---:|---:|---|
| `team_id` | int64 | 48 | 0.0 | 48 | 1.0 to 48.0 |
| `team_name` | str | 48 | 0.0 | 48 | Mexico (1); South Africa (1); South Korea (1); Czechia (1) |
| `fifa_code` | str | 48 | 0.0 | 48 | MEX (1); RSA (1); KOR (1); CZE (1) |
| `group_letter` | str | 48 | 0.0 | 12 | A (4); B (4); C (4); D (4) |
| `confederation` | str | 48 | 0.0 | 6 | UEFA (16); CAF (10); AFC (9); CONCACAF (6) |
| `fifa_ranking_pre_tournament` | int64 | 48 | 0.0 | 48 | 1.0 to 85.0 |
| `elo_rating` | int64 | 48 | 0.0 | 48 | 1510.0 to 2150.0 |
| `manager_name` | str | 48 | 0.0 | 48 | Javier Aguirre (1); Hugo Broos (1); Hong Myung-bo (1); Miroslav Koubek (1) |

### 2026.tournament_stages
- Source file: `data/raw/mominullptr_fifa-world-cup-2026-dataset/tournament_stages.csv`
- Clean files: `data/clean/2026__tournament_stages.csv`, `data/clean/2026__tournament_stages.parquet`
- Grain: One 2026 tournament stage.
- Class: stage metadata
- Rows: raw=7, clean=7
- Candidate key: `stage_id`; check={'columns_present': ['stage_id'], 'unique': True, 'duplicate_rows': 0, 'null_key_rows': 0}
- Recommended role: Stage labels and knockout/group-stage partitioning.

| Column | dtype | non-null | null % | distinct | range/top values |
|---|---:|---:|---:|---:|---|
| `stage_id` | int64 | 7 | 0.0 | 7 | 1.0 to 7.0 |
| `stage_name` | str | 7 | 0.0 | 7 | Group Stage (1); Round of 32 (1); Round of 16 (1); Quarter-finals (1) |
| `is_knockout` | bool | 7 | 0.0 | 2 | 0.0 to 1.0 |

### 2026.venues
- Source file: `data/raw/mominullptr_fifa-world-cup-2026-dataset/venues.csv`
- Clean files: `data/clean/2026__venues.csv`, `data/clean/2026__venues.parquet`
- Grain: One 2026 host venue.
- Class: venue metadata
- Rows: raw=16, clean=16
- Candidate key: `venue_id`; check={'columns_present': ['venue_id'], 'unique': True, 'duplicate_rows': 0, 'null_key_rows': 0}
- Recommended role: Venue, host-country, capacity, coordinate and altitude analysis.

| Column | dtype | non-null | null % | distinct | range/top values |
|---|---:|---:|---:|---:|---|
| `venue_id` | int64 | 16 | 0.0 | 16 | 1.0 to 16.0 |
| `stadium_name` | str | 16 | 0.0 | 16 | Mexico City Stadium (Estadio Azteca) (1); New York New Jersey Stadium (MetLife Stadium) (1); Los Angeles Stadium (SoFi Stadium) (1); Dallas Stadium (AT&T Stadium) (1) |
| `city` | str | 16 | 0.0 | 16 | Mexico City (1); East Rutherford (1); Inglewood (1); Arlington (1) |
| `country` | str | 16 | 0.0 | 3 | USA (11); MEX (3); CAN (2) |
| `capacity` | int64 | 16 | 0.0 | 16 | 30000.0 to 82500.0 |
| `latitude` | float64 | 16 | 0.0 | 16 | 19.3031 to 49.2768 |
| `longitude` | float64 | 16 | 0.0 | 16 | -123.112 to -71.2643 |
| `elevation_meters` | int64 | 16 | 0.0 | 15 | 2.0 to 2200.0 |

## Join Map

| From | Columns | To | Columns | Status |
|---|---|---|---|---|
| 2026.matches | `home_team_id, away_team_id` | 2026.teams | `team_id` | verified; validation passes=True |
| 2026.matches | `stage_id` | 2026.tournament_stages | `stage_id` | verified; validation passes=True |
| 2026.matches | `venue_id` | 2026.venues | `venue_id` | verified; validation passes=True |
| 2026.matches | `referee_id` | 2026.referees | `referee_id` | verified; validation passes=True |
| 2026.matches | `player_of_the_match_id` | 2026.squads_and_players | `player_id` | nullable, verified for non-null values; validation passes=True |
| 2026.match_events | `match_id` | 2026.matches | `match_id` | verified; validation passes=True |
| 2026.match_events | `team_id` | 2026.teams | `team_id` | verified; validation passes=True |
| 2026.match_events | `player_id` | 2026.squads_and_players | `player_id` | verified; validation passes=True |
| 2026.match_lineups | `match_id` | 2026.matches | `match_id` | verified; validation passes=True |
| 2026.match_lineups | `team_id` | 2026.teams | `team_id` | verified; validation passes=True |
| 2026.match_lineups | `player_id` | 2026.squads_and_players | `player_id` | verified; validation passes=True |
| 2026.match_team_stats | `match_id` | 2026.matches | `match_id` | verified; validation passes=True |
| 2026.match_team_stats | `team_id` | 2026.teams | `team_id` | verified; validation passes=True |
| 2026.player_stats | `player_id` | 2026.squads_and_players | `player_id` | verified; validation passes=True |
| 2026.player_stats | `team_id` | 2026.teams | `team_id` | verified; validation passes=True |
| historical_abecklas.WorldCupPlayers | `matchid` | historical_abecklas.WorldCupMatches | `matchid` | verified for non-null match IDs after cleanup; validation passes=True |
| historical_abecklas.WorldCupMatches | `year` | historical_abecklas.WorldCups | `year` | verified after cleanup; validation passes=True |
| historical_evangower.wcmatches | `year` | historical_evangower.worldcups | `year` | verified; validation passes=True |

## Cleaning Notes
- Column names normalized to snake_case in cleaned outputs; raw files are preserved separately.
- String columns were stripped of surrounding whitespace and empty strings normalized to null.
- All-null rows were dropped. This is material for abecklas WorldCupMatches.csv, whose raw file contains many trailing blank rows.
- Date-like columns were parsed and emitted as ISO yyyy-mm-dd strings when parseable.
- The 2026 dataset is post-match and in-progress as of the downloaded Kaggle version; experiments must state the download/version date before claiming tournament-wide truths.
- Historical datasets differ in coverage: abecklas downloaded files end at 2014; evangower downloaded files include tournaments through 2018. Neither downloaded historical bundle includes 2022 match-level results.
