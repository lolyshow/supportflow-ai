
import uuid

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.ticket import (
    TicketCreateRequest,
    TicketCreateResponse
)
from app.workflows.ticket_workflow import process_customer_message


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
