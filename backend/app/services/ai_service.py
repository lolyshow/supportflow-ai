
from app.schemas.ai_analysis import AIAnalysisResponse
from app.services.ai_provider import generate_json


async def analyze_customer_message(message: str) -> dict:

    prompt = f"""
You are an AI customer support analyst for a fintech company.

Analyse the customer message and classify it for an automated
customer support workflow.

DEPARTMENT ROUTING RULES:

- Uncredited transfers, failed deposits, wallet funding,
  missing payments and transaction reversals → Payments.
- Login problems, password resets and account access →
  Account Management.
- Application errors, bugs and service downtime →
  Technical Support.
- Suspicious transactions, unauthorized transfers and
  suspected financial abuse → Fraud Prevention.

For payment-related issues, use "payment" as the category.
Do not classify a wallet funding problem as account management
simply because the wallet belongs to a customer.

Return ONLY valid JSON with exactly this structure:

{{
    "intent": "string",
    "category": "string",
    "sentiment": "positive | neutral | negative",
    "urgency": "low | medium | high | urgent",
    "confidence_score": 0.0,
    "recommended_department": "string",
    "recommended_action": "string",
    "extracted_entities": {{
        "amount": null,
        "currency": null,
        "transaction_reference": null,
        "issue": "string"
    }},
    "reasoning_summary": "string"
}}

Rules:
- Use snake_case for intent, for example wallet_funding_issue.
- Use a concise category such as payment, account, technical or fraud.
- Use only the currency code, such as NGN, USD or GBP.
- Amount must be numeric, not a string.
- Always include transaction_reference. Use null if unavailable.
- Do not invent transaction references, amounts or dates.
- Confidence score must be between 0 and 1.
- Use specific departments such as Payments, Technical Support,
  Account Management or Fraud Prevention.
- Recommend an action that a support workflow can execute
  or send for human review.
- Never recommend automatically crediting a wallet or retrying
  a financial transaction without verification.
- Keep reasoning_summary concise.

Customer message:
{message}
"""

    result = await generate_json(prompt)

    validated_result = AIAnalysisResponse.model_validate(result)

    return validated_result.model_dump()
