import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.models.ticket_message import MessageType

class TicketMessageResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    ticket_id: uuid.UUID
    sender_id: uuid.UUID | None
    message_type: MessageType
    content: str
    is_internal: bool
    created_at: datetime
    
    
class AgentMessageCreateRequest(BaseModel):
    agent_id: uuid.UUID
    content: str = Field(min_length=1, max_length=10000)
    is_internal: bool = False