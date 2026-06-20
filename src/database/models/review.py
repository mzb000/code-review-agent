from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Text, Float
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass


class ReviewRecord(Base):
    __tablename__ = "reviews"

    id = Column(Integer, primary_key=True, autoincrement=True)
    file_path = Column(String(500), nullable=False)
    language = Column(String(50), nullable=False)
    repository = Column(String(200), nullable=True)
    branch = Column(String(100), nullable=True)
    commit_hash = Column(String(100), nullable=True)
    author = Column(String(200), nullable=True)
    total_issues = Column(Integer, default=0)
    overall_score = Column(Float, default=0.0)
    created_at = Column(DateTime, default=datetime.utcnow)
    raw_results = Column(Text, nullable=True)
