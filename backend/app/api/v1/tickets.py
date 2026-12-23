
import uuid

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.repositories.ticket_message_repository import get_ticket_messages
from app.models.ticket import Ticket
from sqlalchemy import select
from app.core.database import get_db
from app.schemas.ticket import (
    TicketCreateRequest,
    TicketCreateResponse
)
from app.workflows.ticket_workflow import process_customer_message
from app.schemas.ticket_message import (
    TicketMessageResponse,
    AgentMessageCreateRequest
)
from app.workflows.message_workflow import process_agent_message

router = APIRouter(
    prefix="/tickets",
    tags=["Tickets"]
)


@router.post(
    "/",
    response_model=TicketCreateResponse,
    status_code=201
)
async def create_ticket(
    payload: TicketCreateRequest,
    db: Session = Depends(get_db)
):

    # Temporary company ID for development.
    # We'll replace this with authenticated tenant context later.
    company_id = uuid.UUID(
        "00000000-0000-0000-0000-000000000001"
    )

    try:
        result = await process_customer_message(
            db=db,
            company_id=company_id,
            customer_id=payload.customer_id,
            message=payload.message
        )

        return result

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to process customer support request."
        )

@router.get("/{ticket_id}/messages", response_model=list[TicketMessageResponse])
def get_ticket_conversation(
    ticket_id: uuid.UUID,
    db: Session = Depends(get_db)
):
    ticket_statement = select(Ticket).where(
        Ticket.id == ticket_id
    )

    ticket = db.execute(ticket_statement).scalar_one_or_none()

    if not ticket:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found."
        )

    messages = get_ticket_messages(
        db=db,
        ticket_id=ticket_id
    )

    return messages



@router.post(
    "/{ticket_id}/messages",
    response_model=TicketMessageResponse,
    status_code=201
)
def create_agent_message(
    ticket_id: uuid.UUID,
    payload: AgentMessageCreateRequest,
    db: Session = Depends(get_db)
):
    try:
        message = process_agent_message(
            db=db,
            ticket_id=ticket_id,
            agent_id=payload.agent_id,
            content=payload.content,
            is_internal=payload.is_internal
        )

        return message

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to save agent message."
        )