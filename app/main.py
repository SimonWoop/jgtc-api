
from fastapi import FastAPI, HTTPException
from .database import database, engine, metadata
from .models import teams, drivers, races
from .schemas import DriverIn, DriverOut, TeamIn, TeamOut, RaceIn, RaceOut, RaceWinnerOut


metadata.create_all(engine)

app = FastAPI(title="JGTC Bajnokság API", version="1.0")


@app.on_event("startup")
async def startup():
    await database.connect()

@app.on_event("shutdown")
async def shutdown():
    await database.disconnect()


# Drivers --------------------------------------------------

@app.get("/drivers", response_model=list[DriverOut])
async def get_drivers():
    query = drivers.select()
    return await database.fetch_all(query)


@app.post("/drivers", response_model=DriverOut)
async def create_driver(driver: DriverIn):
    query = drivers.insert().values(**driver.dict())
    driver_id = await database.execute(query)
    return {**driver.dict(), "id": driver_id}
    

@app.get("/drivers/{driver_id}", response_model=DriverOut)
async def get_driver(driver_id: int):
    query = drivers.select().where(drivers.c.id == driver_id)
    driver = await database.fetch_one(query)
    if not driver:
        raise HTTPException(status_code=404, detail="Driver not found")
    return driver
    
    
@app.put("/drivers/{driver_id}", response_model=DriverOut)
async def update_driver(driver_id: int, updated_driver: DriverIn):
    query = drivers.update().where(drivers.c.id == driver_id).values(**updated_driver.dict())
    result = await database.execute(query)
    return {**updated_driver.dict(), "id": driver_id}
    

@app.delete("/drivers/{driver_id}")
async def delete_driver(driver_id: int):
    query = drivers.delete().where(drivers.c.id == driver_id)
    await database.execute(query)
    return {"message": "Driver deleted successfully"}
    
    
# Teams ----------------------------------------------------

@app.get("/teams", response_model=list[TeamOut])
async def get_teams():
    query = teams.select()
    return await database.fetch_all(query)

@app.get("/teams/{team_id}", response_model=TeamOut)
async def get_team(team_id: int):
    query = teams.select().where(teams.c.id == team_id)
    team = await database.fetch_one(query)
    if not team:
        raise HTTPException(status_code=404, detail="Team not found")
    return team

@app.post("/teams", response_model=TeamOut)
async def create_team(team: TeamIn):
    query = teams.insert().values(**team.dict())
    team_id = await database.execute(query)
    return {**team.dict(), "id": team_id}
    

@app.put("/teams/{team_id}", response_model=TeamOut)
async def update_team(team_id: int, updated_team: TeamIn):
    query = teams.update().where(teams.c.id == team_id).values(**updated_team.dict())
    result = await database.execute(query)
    return {**updated_team.dict(), "id": team_id}

@app.delete("/teams/{team_id}")
async def delete_team(team_id: int):
    query = teams.delete().where(teams.c.id == team_id)
    await database.execute(query)
    return {"message": "Team deleted successfully"}


# Races ----------------------------------------------------

@app.get("/races", response_model=list[RaceOut])
async def get_races():
    query = races.select()
    return await database.fetch_all(query)


@app.post("/races", response_model=RaceOut)
async def create_race(race: RaceIn):
    query = races.insert().values(**race.dict())
    race_id = await database.execute(query)
    return {**race.dict(), "id": race_id}
    

@app.get("/races/{race_id}", response_model=RaceOut)
async def get_race(race_id: int):
    query = races.select().where(races.c.id == race_id)
    race = await database.fetch_one(query)
    if not race:
        raise HTTPException(status_code=404, detail="Race not found")
    return race
    

@app.get("/races/{race_id}/winner", response_model=RaceWinnerOut)
async def get_race_winner(race_id: int):
    query_race = races.select().where(races.c.id == race_id)
    race = await database.fetch_one(query_race)
    if not race:
        raise HTTPException(status_code=404, detail="Race not found!")

    query_team = teams.select().where(teams.c.id == race["winner_team_id"])
    team = await database.fetch_one(query_team)
    if not team:
        raise HTTPException(status_code=404, detail="Winning team not found!")

    return RaceWinnerOut(
        race=race["circuit"],
        date=race["date"],
        winner_team=team["name"],
        manufacturer=team["manufacturer"]
    )


@app.put("/races/{race_id}", response_model=RaceOut)
async def update_race(race_id: int, updated_race: RaceIn):
    query = races.update().where(races.c.id == race_id).values(**updated_race.dict())
    result = await database.execute(query)
    return {**updated_race.dict(), "id": race_id}


@app.delete("/races/{race_id}")
async def delete_race(race_id: int):
    query = races.delete().where(races.c.id == race_id)
    await database.execute(query)
    return {"message": "Race deleted successfully"}
