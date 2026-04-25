from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, String, Float, Boolean, JSON

Base = declarative_base()

class Patient(Base):
    __tablename__ = "patients"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    phone = Column(String)
    consent = Column(Boolean)

class ReadingSession(Base):
    __tablename__ = "reading_sessions"
    id = Column(Integer, primary_key=True, index=True)
    device_id = Column(String)
    lot_id = Column(String)
    normalized_reads = Column(JSON)
    ml_output = Column(JSON)
    operator_id = Column(String)
