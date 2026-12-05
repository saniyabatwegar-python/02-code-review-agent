from langchain_openai import ChatOpenAI

from src.config import ReviewSettings
from src.prompts import build_review_prompt
from src.schemas import CodeReviewReport


class CodeReviewAgent:
    def __init__(self, settings: ReviewSettings) -> None:
        self.settings = settings
        llm = ChatOpenAI(
            api_key=settings.groq_api_key,
            base_url="https://api.groq.com/openai/v1",
            model=settings.model_name,
            temperature=settings.temperature,
            timeout=30.0,
            max_retries=2,
        )
        prompt = build_review_prompt()
        self.chain = prompt | llm.with_structured_output(
    CodeReviewReport,
    method="json_schema",
)
    def review(
        self,
        code: str,
        language: str = "Python",
        source_name: str = "snippet",
    ) -> CodeReviewReport:
        cleaned = code.strip()
        if not cleaned:
            raise ValueError("Code snippet is empty.")

        if len(cleaned) > self.settings.max_chars:
            cleaned = cleaned[: self.settings.max_chars]
            source_name = f"{source_name} (truncated to {self.settings.max_chars} chars)"

        return self.chain.invoke({
            "language": language,
            "language_lower": language.lower(),
            "source_name": source_name,
            "code": cleaned,
        })