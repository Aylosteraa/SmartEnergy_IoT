from sqlalchemy import Column, Integer, String, ForeignKey, Table, DateTime, Float, Boolean
from sqlalchemy.orm import relationship
from .database import Base
from datetime import datetime

user_meters = Table(
    "user_meters",
    Base.metadata,
    Column("user_id", Integer, ForeignKey("users.id", ondelete="CASCADE")),
    Column("meter_id", Integer, ForeignKey("meters.id", ondelete="CASCADE")),
)

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    hashed_password = Column(String, nullable=False)

    meters = relationship("Meter", secondary=user_meters, back_populates="users", passive_deletes=True)
    messages = relationship("Message", back_populates="user", cascade="all, delete-orphan")

class Meter(Base):
    __tablename__ = "meters"

    id = Column(Integer, primary_key=True)
    serial_number = Column(String, unique=True, nullable=False)
    district = Column(String, nullable=False)
    area = Column(String, nullable=False)
    city = Column(String, nullable=False)
    street = Column(String, nullable=False)
    house_num = Column(String, nullable=False)
    appartment_num = Column(String)
    has_solar_panel = Column(Boolean, default=False, nullable=False)

    users = relationship("User", secondary=user_meters, back_populates="meters", passive_deletes=True)
    readings = relationship("EnergyReading", back_populates="meter", cascade="all, delete-orphan")
    blackouts = relationship("Blackout", back_populates="meter", cascade="all, delete-orphan")


class EnergyReading(Base):
    __tablename__ = "energy_readings"

    id = Column(Integer, primary_key=True)
    meter_id = Column(Integer, ForeignKey("meters.id", ondelete="CASCADE"))
    Datetime = Column(DateTime)
    kWh = Column(Float)
    day_of_week = Column(Integer)
    is_weekend = Column(Integer)
    temp_dry = Column(Float)

    meter = relationship("Meter", back_populates="readings")

class Message(Base):
    __tablename__ = "messages"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    content = Column(String, nullable=False)
    created_at = Column(DateTime,  default=datetime.now)
    is_warning = Column(Boolean, default=False, nullable=False)
    is_blackout = Column(Boolean, default=False, nullable=False)

    user = relationship("User", back_populates="messages")

class Blackout(Base):
    __tablename__ = "blackouts"

    id = Column(Integer, primary_key=True)
    meter_id = Column(Integer, ForeignKey("meters.id", ondelete="CASCADE"), nullable=False)
    start_time = Column(DateTime, nullable=False)
    end_time = Column(DateTime, nullable=False)

    meter = relationship("Meter", back_populates="blackouts")
