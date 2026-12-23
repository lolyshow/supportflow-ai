
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.ai_analysis import AIAnalysis
from app.models.department import Department
from app.models.ticket import Ticket


def create_ai_analysis(
    db: Session,
    ticket: Ticket,
    analysis: dict
) -> AIAnalysis:

    # Find the recommended department within the ticket's company.
    department_statement = select(Department).where(
        Department.company_id == ticket.company_id,
        Department.name.ilike(
            analysis["recommended_department"]
        ),
        Department.is_active.is_(True)
    )

    department = db.execute(
        department_statement
    ).scalar_one_or_none()

    record = AIAnalysis(
        company_id=ticket.company_id,
        ticket_id=ticket.id,
        intent=analysis["intent"],
        category=analysis["category"],
        sentiment=analysis["sentiment"],
        urgency=analysis["urgency"],
        confidence_score=analysis["confidence_score"],
        recommended_department_id=(
            department.id if department else None
        ),
        recommended_action=analysis["recommended_action"],
        extracted_entities=analysis["extracted_entities"],
        reasoning_summary=analysis["reasoning_summary"]
    )

    db.add(record)
    db.flush()

    return record