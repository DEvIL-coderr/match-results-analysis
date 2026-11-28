# Match Results Data Science Analysis

This repository contains the cricket match-results analysis for the Data Science Lab assignment.

## Dataset inputs
- `data/raw/batting_dataset.csv`: player-level batting records.
- `data/raw/match_results_dataset.xlsx`: workbook with `Batting`, `TeamBat`, and `Bowling` sheets.

## Run the analysis (Windows)
```cmd
py -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python run_match.py
```
You can also double-click `run_match.bat` after installing the dependencies.

## Questions covered
1. Top 10 batsmen by total runs.
2. Top 10 strike rates among players who faced at least 50 balls.
3. Leading players by fours and sixes.
4. Teams ranked by matches won.
5. Highest run scorer in each match.
6. Batting first versus chasing comparison.
7. Top bowlers by wickets and economy.
8. Boundary runs and strike-rate comparison.
9. Weighted Player Performance Score (percentile-based).
10. Weighted Match Impact Score for players with batting and bowling contributions.

## Outputs
- `results/match/`: question-wise CSV tables.
- `results/figures/`: charts for this section.

## Methodology notes
Strike rate is recalculated from total runs and balls faced. Cricket over notation is converted to legal balls before computing economy (for example, 3.5 overs means 23 balls). Team wins are counted once per match/team. Match grouping uses date plus the unordered pair of teams because the source does not provide a unique match ID. Composite scores are custom, dataset-relative ranking methods, not official cricket ratings.
