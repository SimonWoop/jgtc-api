from pydantic import BaseModel
from datetime import date

class DriverIn(BaseModel):
    name: str
    team_id: int
    car: str
    points: int

class DriverOut(BaseModel):   
    id: int
    name: str
    team_id: int
    car: str
    points: int 

class TeamIn(BaseModel):
    name: str
    manufacturer: str

class TeamOut(TeamIn):
    id: int
    name: str
    manufacturer: str

class RaceIn(BaseModel):
    circuit: str
    date: date
    winner_team_id: int

class RaceOut(BaseModel):
    id: int
    circuit: str
    date: date
    winner_team_id: int

class RaceWinnerOut(BaseModel):
    race: str
    date: date
    winner_team: str
    manufacturer: str