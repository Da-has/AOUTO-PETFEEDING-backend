from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Float
from sqlalchemy.orm import relationship
from .database import Base
import datetime

class Pet(Base):
    __tablename__ = "pets"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    species = Column(String)
    
    # Cascade delete ensures that removing a pet removes their schedules/logs
    schedules = relationship("FeedingSchedule", back_populates="pet", cascade="all, delete-orphan")

class FeedingSchedule(Base):
    __tablename__ = "feeding_schedules"
    id = Column(Integer, primary_key=True, index=True)
    pet_id = Column(Integer, ForeignKey("pets.id"))
    time = Column(String)
    portion_size = Column(String)
    
    pet = relationship("Pet", back_populates="schedules")
    logs = relationship("FeedingLog", back_populates="schedule", cascade="all, delete-orphan")

class FeedingLog(Base):
    __tablename__ = "feeding_logs"
    id = Column(Integer, primary_key=True, index=True)
    schedule_id = Column(Integer, ForeignKey("feeding_schedules.id"))
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
    status = Column(String)

    schedule = relationship("FeedingSchedule", back_populates="logs")