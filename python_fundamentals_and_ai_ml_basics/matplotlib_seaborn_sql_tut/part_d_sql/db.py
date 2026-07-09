"""
db.py - SQLAlchemy engine/session setup.

--------------------------------------------------------------------------
Which DATABASE_URL to use
--------------------------------------------------------------------------

1) SQLite (default here - zero setup, a single .db file on disk):
     sqlite:///titanic.db
   No extra driver needed - sqlite3 ships with Python's standard library.
   This is what runs by default so the project works out of the box with
   no credentials required.

2) Local Postgres server (e.g. installed via `apt`/`brew`, or Docker):
     postgresql+psycopg2://USER:PASSWORD@localhost:5432/DBNAME
   Requires: pip install psycopg2-binary

3) Neon (managed cloud Postgres - https://neon.tech):
     postgresql+psycopg2://USER:PASSWORD@ep-xxxx-pooler.region.aws.neon.tech/DBNAME?sslmode=require
   - Copy this exact string from the Neon dashboard -> "Connection string".
   - Note the `?sslmode=require` - Neon requires TLS; without it the
     connection is rejected outright.
   - Use the "pooled" connection string (the one with `-pooler` in the
     hostname) for a normal app - it goes through Neon's PgBouncer
     connection pooler, which handles many short-lived connections (like
     this script opening/closing a session) far better than a direct
     connection.
   Requires: pip install psycopg2-binary

--------------------------------------------------------------------------
How to switch
--------------------------------------------------------------------------
Set the DATABASE_URL environment variable before running, e.g.:

    export DATABASE_URL="postgresql+psycopg2://user:pass@ep-xxx-pooler.aws.neon.tech/neondb?sslmode=require"
    python3 load_data.py
    python3 queries.py
"""

import os

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = os.environ.get("DATABASE_URL", "sqlite:///titanic.db")

# echo=False keeps normal output clean; flip to True to see every SQL
# statement SQLAlchemy actually sends to the database (very useful the
# first time you're debugging an ORM query and want to see the real SQL).
engine = create_engine(DATABASE_URL, echo=False)

SessionLocal = sessionmaker(bind=engine)


def get_session():
    """Context-manager-friendly session factory: `with get_session() as s:`"""
    return SessionLocal()
