import uuid

from pydantic import BaseModel, Field


class TicketCreateRequest(BaseModel):
    customer_id: uuid.UUID
    message: str = Field(min_length=1, max_length=10000)


class TicketCreateResponse(BaseModel):
    ticket_id: uuid.UUID
    subject: str
    status: str
    priority: str
    department: str | None
    ai_analysis: dict
    ai_analysis_id: uuid.UUID
    acknowledgement: str