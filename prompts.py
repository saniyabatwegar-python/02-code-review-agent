from langchain_core.prompts import ChatPromptTemplate


def build_review_prompt() -> ChatPromptTemplate:
    return ChatPromptTemplate.from_messages([
        (
            "system",
            "You are a helpful, practical senior software engineer reviewing code. "
            "Spot real bugs and edge cases (like empty inputs or division by zero), "
            "suggest clear improvements, and write clean refactored code.",
        ),
        (
            "human",
            "Language: {language}\n"
            "Source: {source_name}\n\n"
            "Code:\n```{language_lower}\n{code}\n```",
        ),
    ])