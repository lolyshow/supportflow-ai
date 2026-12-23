
from app.services.ai_provider import generate_json


async def analyze_customer_message(message: str) -> dict:

    prompt = f"""
You are an AI customer support analyst for a fintech company.

Analyse the customer message and classify it for an automated
customer support workflow.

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
- Do not invent transaction references, amounts or dates.
- Only extract information supported by the message.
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

    return result
