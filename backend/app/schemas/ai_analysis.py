
from typing import Literal
from pydantic import BaseModel, Field, ConfigDict


class ExtractedEntities(BaseModel):
    model_config = ConfigDict(extra="ignore")

    amount: float | None = None
    currency: str | None = None
    transaction_reference: str | None = None
    issue: str


class AIAnalysisResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    intent: str
    category: str
    sentiment: Literal["positive", "neutral", "negative"]
    urgency: Literal["low", "medium", "high", "urgent"]
    confidence_score: float = Field(ge=0, le=1)
    recommended_department: str
    recommended_action: str
    extracted_entities: ExtractedEntities
    reasoning_summary: str
