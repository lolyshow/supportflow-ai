from app.services.ai_provider import generate_json


async def generate_acknowledgement(
    customer_message: str,
    department: str | None,
    ticket_subject: str,
    priority: str
) -> str:

    prompt = f"""
You are SupportFlow AI, a professional customer support assistant.

Generate a short, friendly acknowledgement to a customer
who has just submitted a support request.

Ticket subject: {ticket_subject}
Assigned department: {department or "General Support"}
Priority: {priority}

Customer's original message:
{customer_message}

Instructions:
- Thank the customer for contacting support.
- Acknowledge their specific issue.
- Tell them which department is handling the request.
- Reassure them that their request has been received.
- Do not claim the issue has been resolved.
- Do not invent investigation results or resolution timelines.
- Keep the response between 40 and 80 words.
- Use a professional, conversational tone.

Return only valid JSON in this format:

{{
    "acknowledgement": "Your response here"
}}
"""

    result = await generate_json(prompt)

    acknowledgement = result.get("acknowledgement")

    if not isinstance(acknowledgement, str) or not acknowledgement.strip():
        raise ValueError("AI generated an invalid acknowledgement.")

    return acknowledgement.strip()