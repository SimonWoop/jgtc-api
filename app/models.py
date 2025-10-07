from sqlalchemy import Table, Column, Integer, String, Date, ForeignKey
from .database import metadata

teams = Table(
    "teams",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("name", String, nullable=False),
    Column("manufacturer", String, nullable=False)
)

drivers = Table(
    "drivers",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("name", String, nullable=False),
    Column("team_id", Integer, ForeignKey("teams.id")),
    Column("car", String),
    Column("points", Integer, default=0)
)

races = Table(
    "races",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("circuit", String, nullable=False),
    Column("date", Date, nullable=False),
    Column("winner_team_id", Integer, ForeignKey("teams.id"))
)
