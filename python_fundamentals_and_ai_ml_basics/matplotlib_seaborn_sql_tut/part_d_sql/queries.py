"""
queries.py - SELECT, WHERE, GROUP BY, and JOIN, run through Python via
SQLAlchemy, against whichever database db.py is pointed at.

Run with:
    python3 queries.py

Each query is shown TWO ways:
  (a) the SQLAlchemy ORM expression (what you'd actually write day to day)
  (b) the equivalent raw SQL (so the connection between "ORM code" and
      "actual SQL" stays visible instead of being a black box)
"""

from sqlalchemy import Float, Integer, func, select, text

from db import engine, get_session
from models import Passenger, Port


def section(title: str) -> None:
    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)


def main() -> None:
    session = get_session()

    # -----------------------------------------------------------------
    # SELECT + WHERE
    # -----------------------------------------------------------------
    section("SELECT + WHERE - first-class passengers under 18")

    stmt = (
        select(Passenger.name, Passenger.age, Passenger.pclass)
        .where(Passenger.pclass == 1, Passenger.age < 18)
        .order_by(Passenger.age)
    )
    rows = session.execute(stmt).all()
    print(f"ORM query found {len(rows)} row(s):")
    for name, age, pclass in rows:
        print(f"   {name:<40} age={age:<5} class={pclass}")

    print("\nEquivalent raw SQL:")
    print(
        "   SELECT name, age, pclass FROM passengers\n"
        "   WHERE pclass = 1 AND age < 18\n"
        "   ORDER BY age;"
    )

    # -----------------------------------------------------------------
    # GROUP BY
    # -----------------------------------------------------------------
    section("GROUP BY - survival rate per passenger class")

    stmt = (
        select(
            Passenger.pclass,
            func.count(Passenger.passenger_id).label("total"),
            func.sum(Passenger.survived.cast(Integer)).label("survived_count"),
            func.round(func.avg(Passenger.survived.cast(Float)) * 100, 1).label("survival_pct"),
        )
        .group_by(Passenger.pclass)
        .order_by(Passenger.pclass)
    )
    rows = session.execute(stmt).all()
    print("ORM query result:")
    for pclass, total, survived_count, survival_pct in rows:
        print(f"   Class {pclass}: {survived_count}/{total} survived ({survival_pct}%)")

    print("\nEquivalent raw SQL:")
    print(
        "   SELECT pclass, COUNT(*) AS total, SUM(survived) AS survived_count,\n"
        "          ROUND(AVG(CAST(survived AS FLOAT)) * 100, 1) AS survival_pct\n"
        "   FROM passengers\n"
        "   GROUP BY pclass\n"
        "   ORDER BY pclass;"
    )

    # -----------------------------------------------------------------
    # JOIN
    # -----------------------------------------------------------------
    section("JOIN - passengers with their embarkation port details")

    stmt = (
        select(Passenger.name, Passenger.pclass, Port.port_name, Port.country)
        .join(Port, Passenger.embarked_code == Port.embarked_code)
        .where(Passenger.survived.is_(True))
        .order_by(Passenger.pclass)
        .limit(5)
    )
    rows = session.execute(stmt).all()
    print("ORM query result (first 5 surviving passengers, joined with ports):")
    for name, pclass, port_name, country in rows:
        print(f"   {name:<40} class={pclass}  boarded at {port_name}, {country}")

    print("\nEquivalent raw SQL:")
    print(
        "   SELECT p.name, p.pclass, port.port_name, port.country\n"
        "   FROM passengers p\n"
        "   JOIN ports port ON p.embarked_code = port.embarked_code\n"
        "   WHERE p.survived = TRUE\n"
        "   ORDER BY p.pclass\n"
        "   LIMIT 5;"
    )

    # A second JOIN example combined with GROUP BY, to show they compose:
    # survival rate by PORT rather than by class.
    section("JOIN + GROUP BY combined - survival rate by embarkation port")

    stmt = (
        select(
            Port.port_name,
            func.count(Passenger.passenger_id).label("total"),
            func.round(func.avg(Passenger.survived.cast(Float)) * 100, 1).label("survival_pct"),
        )
        .join(Port, Passenger.embarked_code == Port.embarked_code)
        .group_by(Port.port_name)
        .order_by(func.count(Passenger.passenger_id).desc())
    )
    rows = session.execute(stmt).all()
    for port_name, total, survival_pct in rows:
        print(f"   {port_name:<15}: {total} passengers, {survival_pct}% survived")

    # -----------------------------------------------------------------
    # Raw SQL executed directly, for comparison (same result, no ORM)
    # -----------------------------------------------------------------
    section("Same GROUP BY, run as literal raw SQL via text()")

    with engine.connect() as conn:
        result = conn.execute(
            text(
                "SELECT pclass, COUNT(*) AS total "
                "FROM passengers GROUP BY pclass ORDER BY pclass"
            )
        )
        for pclass, total in result:
            print(f"   Class {pclass}: {total} passengers")

    session.close()


if __name__ == "__main__":
    main()
