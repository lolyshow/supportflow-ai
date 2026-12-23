import uuid

from app.core.database import SessionLocal
from app.models.company import Company
from app.models.user import User, UserRole
from app.models.department import Department


COMPANY_ID = uuid.UUID("00000000-0000-0000-0000-000000000001")
CUSTOMER_ID = uuid.UUID("00000000-0000-0000-0000-000000000002")


def seed_database():
    db = SessionLocal()

    try:
        company = Company(
            id=COMPANY_ID,
            name="SupportFlow Demo",
            slug="supportflow-demo"
        )
        db.add(company)

        customer = User(
            id=CUSTOMER_ID,
            company_id=COMPANY_ID,
            full_name="Test Customer",
            email="customer@example.com",
            hashed_password="dev-only-placeholder",
            role=UserRole.CUSTOMER
        )
        db.add(customer)
        
        
        agent = User(
            id=uuid.UUID("00000000-0000-0000-0000-000000000003"),
            company_id=COMPANY_ID,
            full_name="Test Support Agent",
            email="agent@example.com",
            hashed_password="dev-only-placeholder",
            role=UserRole.AGENT
        )

        db.add(agent)
        

        departments = [
            Department(
                company_id=COMPANY_ID,
                name="Payments",
                description="Payment and transaction-related issues"
            ),
            Department(
                company_id=COMPANY_ID,
                name="Account Management",
                description="Login, password and account access issues"
            ),
            Department(
                company_id=COMPANY_ID,
                name="Technical Support",
                description="Application errors and technical problems"
            ),
            Department(
                company_id=COMPANY_ID,
                name="Fraud Prevention",
                description="Suspicious transactions and potential fraud"
            )
        ]

        db.add_all(departments)
        db.commit()

        print("Development data created successfully.")
        print(f"Company ID: {COMPANY_ID}")
        print(f"Customer ID: {CUSTOMER_ID}")

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


if __name__ == "__main__":
    seed_database()