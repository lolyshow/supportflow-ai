from app.core.ai import client
from app.core.config import settings

response = client.interactions.create(
    model=settings.GEMINI_MODEL,
    input="Classify this customer message: I transferred ₦50,000 but my wallet has not been credited."
)

print(response.output_text)