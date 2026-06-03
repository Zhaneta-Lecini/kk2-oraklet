from pydantic import BaseModel, Field
from typing import Dict, List


# 1. SCHEMAS FÖR API (FastAPI)


class DataStats(BaseModel):
    """Svaret som skickas tillbaka när användaren laddar upp en CSV-fil"""
    rows: int
    columns: List[str]
    dtypes: Dict[str, str]

class AskRequest(BaseModel):
    """Det användaren skickar in när de ställer en fråga till /ai/ask"""
    question: str = Field(..., description="Användarens fråga om datasetet")

class AskResponse(BaseModel):
    """Det färdiga, städade svaret som skickas tillbaka till användaren"""
    question: str
    answer: str
    model: str


# 2. SCHEMAS för min RUNNABLE-KEDJA


# Steg 1: In i PromptBuilder
class PromptBuilderInput(BaseModel):
    question: str
    stats: str  # Pandas-statistiken formaterad som text

# Steg 1 -> Steg 2: Ut ur PromptBuilder, in i LLMRunner
class PromptBuilderOutput(BaseModel):
    prompt: str

# Steg 2 -> Steg 3: Ut ur LLMRunner, in i ResponseParser
class LLMRunnerOutput(BaseModel):
    raw_response: str  # Den pratglada, orensade texten från AI-modellen

# Steg 3: Ut ur ResponseParser (redo att skickas till API:et)
class ResponseParserOutput(BaseModel):
    extracted_answer: str  # Det korta, städade svaret