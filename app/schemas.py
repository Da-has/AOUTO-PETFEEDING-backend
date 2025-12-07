from pydantic import BaseModel
from typing import List, Optional
import datetime

class PetBase(BaseModel):
    name: str
    species: str

class PetCreate(PetBase):
    pass

class Pet(PetBase):
    id: int
    class Config:
        from_attributes = True

class FeedingScheduleBase(BaseModel):
    time: str
    portion_size: float
    pet_id: int

class FeedingScheduleCreate(FeedingScheduleBase):
    pass

class FeedingSchedule(FeedingScheduleBase):
    id: int
    class Config:
        from_attributes = True

class FeedingLogBase(BaseModel):
    schedule_id: int
    status: str

class FeedingLogCreate(FeedingLogBase):
    pass

class FeedingLog(FeedingLogBase):
    id: int
    timestamp: datetime.datetime
    class Config:
        from_attributes = True