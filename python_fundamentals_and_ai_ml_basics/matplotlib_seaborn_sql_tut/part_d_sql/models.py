"""
models.py - SQLAlchemy ORM models.

Two related tables, so Part D's JOIN requirement has something real to
join:

    ports        - small reference/lookup table (Embarked code -> full
                   port name + country). One row per port.
    passengers   - one row per Titanic passenger, with a foreign key
                   (embarked_code) pointing at ports.embarked_code.

This mirrors the same "listings + cities lookup" pattern used for the
pandas .merge() example back in Task 04 Part B - same relational idea,
now expressed as real SQL tables instead of two in-memory DataFrames.
"""

from __future__ import annotations

from sqlalchemy import Boolean, Float, ForeignKey, Integer, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class Port(Base):
    """Lookup table: one row per embarkation port."""

    __tablename__ = "ports"

    embarked_code: Mapped[str] = mapped_column(String(1), primary_key=True)  # 'C' / 'Q' / 'S'
    port_name: Mapped[str] = mapped_column(String, nullable=False)
    country: Mapped[str] = mapped_column(String, nullable=False)

    passengers: Mapped[list["Passenger"]] = relationship(back_populates="port")

    def __repr__(self) -> str:
        return f"Port({self.embarked_code}: {self.port_name}, {self.country})"


class Passenger(Base):
    """One row per Titanic passenger - the cleaned dataset from Part A."""

    __tablename__ = "passengers"

    passenger_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    survived: Mapped[bool] = mapped_column(Boolean, nullable=False)
    pclass: Mapped[int] = mapped_column(Integer, nullable=False)
    name: Mapped[str] = mapped_column(String, nullable=False)
    sex: Mapped[str] = mapped_column(String(10), nullable=False)
    age: Mapped[float] = mapped_column(Float, nullable=False)
    sibsp: Mapped[int] = mapped_column(Integer, nullable=False)
    parch: Mapped[int] = mapped_column(Integer, nullable=False)
    fare: Mapped[float] = mapped_column(Float, nullable=False)
    has_cabin: Mapped[bool] = mapped_column(Boolean, nullable=False)

    embarked_code: Mapped[str] = mapped_column(String(1), ForeignKey("ports.embarked_code"))
    port: Mapped["Port"] = relationship(back_populates="passengers")

    def __repr__(self) -> str:
        return (
            f"Passenger(id={self.passenger_id}, name={self.name!r}, "
            f"class={self.pclass}, survived={self.survived})"
        )
