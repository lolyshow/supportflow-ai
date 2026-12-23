import uuid

from sqlalchemy import select

from app.core.database import SessionLocal
from app.models.user import User, UserRole


AGENT_ID = uuid.UUID("00000000-0000-0000-0000-000000000003")
COMPANY_ID = uuid.UUID("00000000-0000-0000-0000-000000000001")


def seed_agent():
    db = SessionLocal()

    try:
        existing_agent = db.execute(
            select(User).where(User.id == AGENT_ID)
        ).scalar_one_or_none()

        if existing_agent:
            print("Test agent already exists.")
            return

        agent = User(
            id=AGENT_ID,
            company_id=COMPANY_ID,
            full_name="Test Support Agent",
            email="agent@example.com",
            hashed_password="dev-only-placeholder",
            role=UserRole.AGENT
        )

        db.add(agent)
        db.commit()

        print("Test support agent created successfully.")
        print(f"Agent ID: {AGENT_ID}")

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


if __name__ == "__main__":
    seed_agent()