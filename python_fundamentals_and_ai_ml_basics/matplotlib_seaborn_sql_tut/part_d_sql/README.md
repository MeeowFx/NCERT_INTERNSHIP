# Part D - SQL Fundamentals with Python

Built with **SQLAlchemy** (ORM), against the cleaned Titanic dataset from
Part A. Two tables so JOIN has something real to join:

- `ports` - lookup table (embarkation code -> port name, country)
- `passengers` - one row per passenger, with a foreign key to `ports`

## Setup

```bash
pip install -r ../requirements.txt   # sqlalchemy + psycopg2-binary + pandas
python3 load_data.py                 # creates tables, loads titanic_cleaned.csv
python3 queries.py                   # runs SELECT / WHERE / GROUP BY / JOIN
```

## Choosing a database

`db.py` reads a `DATABASE_URL` environment variable and defaults to a local
SQLite file if it isn't set - so the project runs with **zero setup** out
of the box. To point it at a real Postgres instance instead, set
`DATABASE_URL` before running either script:

### Option 1 - Neon (cloud Postgres)

1. Create a free project at [neon.tech](https://neon.tech).
2. On the dashboard, copy the **pooled** connection string (hostname
   contains `-pooler`) - it routes through Neon's connection pooler, which
   handles many short-lived connections (exactly what these scripts do -
   open a session, run a query, close it) much better than a direct
   connection.
3. Convert Neon's `postgresql://...` string to SQLAlchemy's driver-qualified
   form (`postgresql+psycopg2://...`) and keep `?sslmode=require`:

   ```bash
   export DATABASE_URL="postgresql+psycopg2://USER:PASSWORD@ep-xxxx-pooler.region.aws.neon.tech/DBNAME?sslmode=require"
   ```

4. Run `load_data.py` then `queries.py` exactly as above - no code changes.

### Option 2 - Local Postgres server

```bash
# after creating a local database, e.g.: createdb titanic
export DATABASE_URL="postgresql+psycopg2://USER:PASSWORD@localhost:5432/titanic"
python3 load_data.py
python3 queries.py
```

### Option 3 - SQLite (default, no setup)

Do nothing - `db.py` falls back to `sqlite:///titanic.db` automatically.
Good for grading/demo; not what you'd deploy behind a real app.

**Because this all goes through SQLAlchemy's ORM, none of `models.py`,
`load_data.py`, or `queries.py` change between these three options** -
only the connection string does. That portability is the main practical
reason to reach for an ORM instead of hand-writing driver-specific SQL.

## Queries demonstrated (in `queries.py`)

Every query is shown both as SQLAlchemy ORM code and as the equivalent
raw SQL, so the mapping between the two stays visible:

1. **SELECT + WHERE** - first-class passengers under 18.
2. **GROUP BY** - survival count/rate per passenger class (matches Task 04's
   pandas result exactly: 63.0% / 47.3% / 24.2% for classes 1/2/3 - a good
   sanity check that the data loaded correctly).
3. **JOIN** - passengers joined with their embarkation port's full name and
   country (`passengers.embarked_code = ports.embarked_code`).
4. **JOIN + GROUP BY combined** - survival rate by embarkation port, showing
   the two clauses compose naturally once you're past each in isolation.
5. A raw `text()` query, run with no ORM at all, for direct comparison.

## Why an ORM instead of raw SQL strings

- **Portability**: same Python code runs against SQLite, local Postgres, or
  Neon - only `DATABASE_URL` changes (see above).
- **Type safety / autocomplete**: `Passenger.age` is a real Python attribute
  your editor can check, versus a bare `"age"` string in a hand-written
  query that only fails at runtime if mistyped.
- **SQL injection protection**: query parameters are bound safely by
  SQLAlchemy by construction, rather than you having to remember to
  escape/parameterize every raw string yourself.
- **Trade-off, honestly**: for a single complex analytical query, raw SQL
  is sometimes more direct to write and read than the equivalent ORM
  expression - which is exactly why `queries.py` also shows the raw-SQL
  form of every query side by side, and why the last example runs literal
  SQL with `text()` directly. An ORM doesn't replace knowing SQL; it's a
  more maintainable way to generate it from application code.
