"""
load_data.py - creates the tables and populates them from titanic_cleaned.csv.

Run with:
    python3 load_data.py

Uses DATABASE_URL from db.py (SQLite by default - see db.py's
for how to point this at Neon or a local Postgres server instead).
"""

import pandas as pd

from db import engine, get_session
from models import Base, Passenger, Port

PORT_LOOKUP = {
    "C": ("Cherbourg", "France"),
    "Q": ("Queenstown", "Ireland"),
    "S": ("Southampton", "United Kingdom"),
}


def main() -> None:
    print(f"Creating tables on: {engine.url}")
    Base.metadata.drop_all(engine)  
    Base.metadata.create_all(engine)

    df = pd.read_csv("titanic_cleaned.csv")
    session = get_session()

    try:
        ports = [
            Port(embarked_code=code, port_name=name, country=country)
            for code, (name, country) in PORT_LOOKUP.items()
        ]
        session.add_all(ports)
        session.flush()  
        # --- passengers (child table) ---
        passengers = [
            Passenger(
                passenger_id=int(row.PassengerId),
                survived=bool(row.Survived),
                pclass=int(row.Pclass),
                name=row.Name,
                sex=row.Sex,
                age=float(row.Age),
                sibsp=int(row.SibSp),
                parch=int(row.Parch),
                fare=float(row.Fare),
                has_cabin=bool(row.has_cabin),
                embarked_code=row.Embarked,
            )
            for row in df.itertuples(index=False)
        ]
        session.add_all(passengers)
        session.commit()

        print(f"[+] Loaded {len(ports)} ports and {len(passengers)} passengers.")
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()


if __name__ == "__main__":
    main()
