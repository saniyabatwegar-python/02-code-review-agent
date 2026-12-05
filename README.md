# L2-01: AI Code Review Agent

A modular command-line code review assistant built with LangChain (`langchain-core` and `langchain-openai`), Pydantic structured outputs (`with_structured_output`), and Groq (`openai/gpt-oss-20b`). It inspects source code snippets or files on disk and returns a validated review report containing a summary, quality score, bugs/edge cases, improvement suggestions, and refactored code.

## Project Structure

```text
l2-01-code-review-agent/
├── src/
│   ├── __init__.py
│   ├── config.py       # Loads .env configuration and validates settings
│   ├── schemas.py      # Pydantic schema (CodeReviewReport) for structured output
│   ├── prompts.py      # System and human prompt templates for code review
│   ├── reviewer.py     # CodeReviewAgent with input validation and structured LLM chain
│   └── cli.py          # CLI entry point supporting default sample or file path input
├── .env.example        # Template for environment variables
├── .gitignore          # Ignored files and local secrets
├── requirements.txt    # Python dependencies
├── sample_review.txt   # Sample CLI review output
└── README.md