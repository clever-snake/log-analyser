# log-analyser

A small learning project: generate fake application logs, load them into SQLite, and analyze them with SQL and a command-line tool written in Python.

## What it does

1. `generate_logs.py` creates a fake log file (`app.log`) with 50,000 lines.
2. `parse_logs.py` reads `app.log`, skips corrupted lines, and loads the valid ones into a SQLite database (`logs.db`).
3. `queries.sql` contains a set of SQL queries (counting, grouping, `HAVING`, `JOIN`, indexes) that analyze the data.
4. `logs.py` is a command-line tool that builds queries from filters you pass as arguments.

## Log format

Each line looks like this:

```
2026-12-03 14:32:07 ERROR auth wrong password
```

| Field | Description |
|---|---|
| timestamp | date and time, `YYYY-MM-DD HH:MM:SS` |
| level | `INFO`, `WARNING` or `ERROR` (about 75% / 20% / 5%) |
| service | `auth`, `payments` or `api` |
| message | free text |

Every 400th line is intentionally corrupted, so the parser has bad input to deal with.

## Requirements

- Python 3 (only the standard library is used)
- The `sqlite3` command-line tool, to run `queries.sql` (it is preinstalled on macOS)

## How to run

From the project folder:

```
python3 generate_logs.py
python3 parse_logs.py
sqlite3 logs.db < queries.sql
```

1. `generate_logs.py` writes `app.log`. The data is random, so numbers change every time you regenerate it.
2. `parse_logs.py` creates `logs.db` with a `logs` table (`id`, `timestamp`, `level`, `service`, `message`) and prints how many lines were loaded and how many were skipped.
3. The last command runs every query in `queries.sql` and prints the results, each under its own heading.

`app.log` and `logs.db` are generated files and are ignored by git.

## Command-line tool

`logs.py` reads from `logs.db` and combines filters and grouping:

```
python3 logs.py --level ERROR
python3 logs.py --service api --limit 5
python3 logs.py --group-by service
python3 logs.py --level ERROR --group-by hour --limit 5
python3 logs.py --help
```

| Option | Description |
|---|---|
| `--level LEVEL` | only entries with this level (e.g. `ERROR`) |
| `--service SERVICE` | only entries from this service |
| `--group-by {level,service,hour}` | count entries per group instead of listing them, largest first |
| `--limit N` | maximum number of rows to print (default: 20) |

Values are passed to SQLite as bound parameters (`?`), and `--group-by` only accepts a fixed set of choices, so user input is never inserted directly into the SQL text.

## SQL queries

`queries.sql` covers, in order:

1. first rows, filtering with `WHERE`
2. counting and grouping with `GROUP BY`
3. top-N with `ORDER BY` and `LIMIT`
4. `HAVING` to filter groups
5. errors per hour with `strftime`
6. error percentage per service with `SUM(CASE ...)`
7. `JOIN` with a small `owners` table (service to team)
8. `EXPLAIN QUERY PLAN` before and after creating an index