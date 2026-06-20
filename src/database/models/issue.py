from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey


class IssueRecord:
    __tablename__ = "issues"

    id = Column(Integer, primary_key=True, autoincrement=True)
    review_id = Column(Integer, ForeignKey("reviews.id"), nullable=False)
    line = Column(Integer, nullable=True)
    column = Column(Integer, nullable=True)
    severity = Column(String(20), nullable=False)
    message = Column(Text, nullable=False)
    rule_id = Column(String(20), nullable=False)
    category = Column(String(50), default="general")
    suggestion = Column(Text, nullable=True)
