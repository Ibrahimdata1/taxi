# NYC # NYC Yellow Taxi Analysis (January 2026)

Which weekday earns the most? Analysis with Python and DuckDB.

## Findings
- Thursday had the highest average daily fare (about $2.87M).
- Saturday had the most trips (about 133,000 per day) but ranked 4th by fare.
- 39,463 rows with negative fares were excluded.
- Limits: one month only, including a snowstorm on Jan 25.

## How to run
```bash
curl -O https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2026-01.parquet
uv run main.py
uv run weather.py
```