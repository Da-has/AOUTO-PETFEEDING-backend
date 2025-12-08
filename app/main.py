from typing import List
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from . import models, schemas, database
from datetime import date

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Pet Feeder API")


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "https://auto-petfeeding-frontend.vercel.app"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

# PETS
@app.get("/pets/", response_model=List[schemas.Pet])
def list_pets(db: Session = Depends(get_db)):
    return db.query(models.Pet).all()

@app.get("/pets/{pet_id}/schedules", response_model=List[schemas.FeedingSchedule])
def get_pet_schedules(pet_id: int, db: Session = Depends(get_db)):
    return db.query(models.FeedingSchedule).filter(models.FeedingSchedule.pet_id == pet_id).all()

@app.post("/pets/", response_model=schemas.Pet)
def create_pet(pet: schemas.PetCreate, db: Session = Depends(get_db)):
    db_pet = models.Pet(name=pet.name, species=pet.species)
    db.add(db_pet)
    db.commit()
    db.refresh(db_pet)
    return db_pet

@app.delete("/pets/{pet_id}")
def delete_pet(pet_id: int, db: Session = Depends(get_db)):
    db_pet = db.query(models.Pet).filter(models.Pet.id == pet_id).first()
    if not db_pet:
        raise HTTPException(status_code=404, detail="Pet not found")
    db.delete(db_pet)
    db.commit()
    return {"message": "Success"}

# SCHEDULES
@app.post("/schedules/", response_model=schemas.FeedingSchedule)
def create_schedule(schedule: schemas.FeedingScheduleCreate, db: Session = Depends(get_db)):
    db_schedule = models.FeedingSchedule(**schedule.model_dump())
    db.add(db_schedule)
    db.commit()
    db.refresh(db_schedule)
    return db_schedule

@app.get("/schedules/{schedule_id}/logs/today")
def check_today_log(schedule_id: int, db: Session = Depends(get_db)):
    today = date.today()
    return db.query(models.FeedingLog).filter(
        models.FeedingLog.schedule_id == schedule_id,
        models.FeedingLog.timestamp >= today
    ).first()

# LOGS
@app.post("/logs/", response_model=schemas.FeedingLog)
def create_log(log: schemas.FeedingLogCreate, db: Session = Depends(get_db)):
    db_log = models.FeedingLog(**log.model_dump())
    db.add(db_log)
    db.commit()
    db.refresh(db_log)
    return db_log

@app.get("/schedules/{schedule_id}/logs", response_model=List[schemas.FeedingLog])
def read_logs(schedule_id: int, db: Session = Depends(get_db)):
    return db.query(models.FeedingLog).filter(models.FeedingLog.schedule_id == schedule_id).all()

@app.post("/logs/complete/{schedule_id}")
def mark_complete(schedule_id: int, db: Session = Depends(get_db)):
    # Simple logic to record that the specific schedule was fulfilled NOW
    db_log = models.FeedingLog(schedule_id=schedule_id, status="Task Completed Manually")
    db.add(db_log)
    db.commit()
    db.refresh(db_log)
    return db_log