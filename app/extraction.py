import json

from pydantic import ValidationError

from app.llm import call_llm
from app.schemas import Invoice

PROMPT = """Extract the invoice data from the text below.
Return ONLY a JSON object matching this schema, with no explanation and no markdown.
Dates must be in ISO format (YYYY-MM-DD).
{schema}

Text:
{text}"""

def extract_invoice(text: str, retries: int = 2) -> Invoice:
    schema = json.dumps(Invoice.model_json_schema())
    prompt = PROMPT.format(schema=schema, text=text)
    last_error = None
    for _ in range(retries + 1):
        raw = call_llm(prompt).strip()
        raw = raw.removeprefix("```json").removesuffix("```")
        try:
            return Invoice.model_validate_json(raw)
        except ValidationError as e:
            last_error = e
            prompt += f"\n\nYour previous answer was invalid: {e}. Return corrected JSON only."
    raise last_error
