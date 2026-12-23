from sqlalchemy.orm import Session

from app.models.ticket_message import TicketMessage, MessageType
from sqlalchemy import select

def create_ticket_message(
    db: Session,
    ticket_id,
    content: str,
    message_type: MessageType,
    sender_id=None,
    is_internal: bool = False
) -> TicketMessage:

    message = TicketMessage(
        ticket_id=ticket_id,
        sender_id=sender_id,
        message_type=message_type,
        content=content,
        is_internal=is_internal
    )

    db.add(message)
    db.flush()

    return message


def get_ticket_messages(
    db: Session,
    ticket_id,
    include_internal: bool = False
) -> list[TicketMessage]:

    statement = select(TicketMessage).where(
        TicketMessage.ticket_id == ticket_id
    )

    if not include_internal:
        statement = statement.where(
            TicketMessage.is_internal.is_(False)
        )

    statement = statement.order_by(
        TicketMessage.created_at.asc()
    )

    return list(db.execute(statement).scalars().all())