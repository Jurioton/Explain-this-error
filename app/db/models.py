import uuid
from datetime import datetime
from sqlalchemy import Boolean, Column, ForeignKey, Integer, Numeric, String, DateTime, Text, Float
from sqlalchemy.dialects.postgresql import UUID
from pgvector.sqlalchemy import Vector
from app.db.session import Base


class ErrorRecord(Base):
    __tablename__ = "errors"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    raw_text = Column(Text, nullable=False)
    cleaned_text = Column(Text, nullable=False)
    language = Column(String(20), default="unknown", index=True)
    embedding = Column(Vector(384), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)


class ResponseRecord(Base):
    __tablename__ = "responses"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    error_id = Column(UUID(as_uuid=True), ForeignKey("errors.id"), nullable=False)
    model_used = Column(String(50), index=True)
    summary = Column(Text)
    likely_cause = Column(Text)
    fix_suggestion = Column(Text)
    confidence = Column(Float)
    severity = Column(String(20))
    latency_ms = Column(Integer)
    cost_usd = Column(Numeric(10, 6), default=0)
    was_retrieved = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)


class FeedbackRecord(Base):
    __tablename__ = "feedback"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    response_id = Column(UUID(as_uuid=True), ForeignKey("responses.id"), nullable=False)
    worked = Column(Boolean, nullable=False)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)