
import uuid

from sqlalchemy import (
    String,
    Text,
    Float,
    ForeignKey,
    JSON,
    Index
)
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.dialects.postgresql import UUID

from app.models.base import Base, UUIDMixin, TimestampMixin


class AIAnalysis(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "ai_analyses"

    __table_args__ = (
        Index("ix_ai_analyses_company_created", "company_id", "created_at"),
        Index("ix_ai_analyses_ticket", "ticket_id"),
    )

    company_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("companies.id"),
        nullable=False,
        index=True
    )

    ticket_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("tickets.id"),
        nullable=False,
        index=True
    )

    intent: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    category: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    sentiment: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    urgency: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    confidence_score: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )

    recommended_department_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("departments.id"),
        nullable=True
    )

    recommended_action: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    extracted_entities: Mapped[dict | None] = mapped_column(
        JSON,
        nullable=True
    )

    reasoning_summary: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )
