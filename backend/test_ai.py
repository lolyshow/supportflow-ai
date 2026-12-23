import asyncio
import json

from app.services.ai_service import analyze_customer_message


async def main():
    message = (
        "I transferred ₦50,000 yesterday, "
        "but my wallet hasn't been credited. "
        "Please help me resolve this."
    )

    result = await analyze_customer_message(message)

    print(json.dumps(result, indent=4, ensure_ascii=False))


asyncio.run(main())