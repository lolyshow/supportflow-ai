from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.ticket import Ticket
from app.models.user import User, UserRole
from app.models.ticket_message import MessageType

from app.repositories.ticket_message_repository import (
    create_ticket_message
)


def process_agent_message(
    db: Session,
    ticket_id,
    agent_id,
    content: str,
    is_internal: bool = False
):
    # Find the agent.
    agent_statement = select(User).where(
        User.id == agent_id,
        User.is_active.is_(True),
        User.role.in_([UserRole.AGENT, UserRole.ADMIN])
    )

    agent = db.execute(agent_statement).scalar_one_or_none()

    if not agent:
        raise ValueError("Active support agent not found.")

    # Ensure the ticket belongs to the agent's company.
    ticket_statement = select(Ticket).where(
        Ticket.id == ticket_id,
        Ticket.company_id == agent.company_id
    )

    ticket = db.execute(ticket_statement).scalar_one_or_none()

    if not ticket:
        raise ValueError("Ticket not found in this company.")

    if not content.strip():
        raise ValueError("Message content cannot be empty.")

    # Save the agent message.
    try:
        message = create_ticket_message(
            db=db,
            ticket_id=ticket.id,
            content=content.strip(),
            message_type=(
                MessageType.INTERNAL_NOTE
                if is_internal
                else MessageType.AGENT
            ),
            sender_id=agent.id,
            is_internal=is_internal
        )

        db.commit()
        db.refresh(message)

        return message

    except Exception:
        db.rollback()
        raise