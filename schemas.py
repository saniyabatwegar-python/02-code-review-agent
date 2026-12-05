from typing import List
from pydantic import BaseModel, Field


class CodeReviewReport(BaseModel):
    summary: str = Field(
        description="Short summary of what the code does"
    )
    quality_score: int = Field(
        ge=1,
        le=10,
        description="Code quality rating from 1 (poor) to 10 (production-ready)",
    )
    bugs_or_edge_cases: List[str] = Field(
        description="Bugs, unhandled edge cases, or error risks found"
    )
    improvements: List[str] = Field(
        description="Clear suggestions to improve readability, safety, or style"
    )
    refactored_code: str = Field(
        description="Cleaner, safer version of the code"
    )