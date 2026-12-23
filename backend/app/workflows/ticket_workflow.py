
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.department import Department
from app.models.ticket import Ticket, TicketPriority
from app.models.user import User

from app.repositories.ai_analysis_repository import create_ai_analysis
from app.services.ai_service import analyze_customer_message


def map_urgency_to_priority(urgency: str) -> TicketPriority:
    priority_mapping = {
        "low": TicketPriority.LOW,
        "medium": TicketPriority.MEDIUM,
        "high": TicketPriority.HIGH,
        "urgent": TicketPriority.URGENT,
    }

    return priority_mapping.get(
        urgency.lower(),
        TicketPriority.MEDIUM
    )


async def process_customer_message(
    db: Session,
    company_id,
    customer_id,
    message: str
) -> dict:

    # 1. Verify that the customer belongs to the company.
    customer_statement = select(User).where(
        User.id == customer_id,
        User.company_id == company_id,
        User.is_active.is_(True)
    )

    customer = db.execute(
        customer_statement
    ).scalar_one_or_none()

    if not customer:
        raise ValueError("Customer not found in this company.")

    if not message.strip():
        raise ValueError("Customer message cannot be empty.")

    # 2. Analyse the customer message using AI.
    analysis = await analyze_customer_message(message)

    # 3. Find the recommended department.
    department_statement = select(Department).where(
        Department.company_id == company_id,
        Department.name.ilike(
            analysis["recommended_department"]
        ),
        Department.is_active.is_(True)
    )

    department = db.execute(
        department_statement
    ).scalar_one_or_none()

    # 4. Create the support ticket.
    ticket = Ticket(
        company_id=company_id,
        customer_id=customer_id,
        department_id=department.id if department else None,
        subject=analysis["intent"].replace("_", " ").title(),
        description=message,
        category=analysis["category"],
        priority=map_urgency_to_priority(
            analysis["urgency"]
        )
    )

    try:
        db.add(ticket)
        db.flush()

        # 5. Save the AI analysis against the ticket.
        ai_record = create_ai_analysis(
            db=db,
            ticket=ticket,
            analysis=analysis
        )

        db.commit()
        db.refresh(ticket)
        db.refresh(ai_record)

    except Exception:
        db.rollback()
        raise

    # 6. Return the results.
    return {
        "ticket_id": str(ticket.id),
        "subject": ticket.subject,
        "status": ticket.status.value,
        "priority": ticket.priority.value,
        "department": department.name if department else None,
        "ai_analysis": analysis,
        "ai_analysis_id": str(ai_record.id)
    }
