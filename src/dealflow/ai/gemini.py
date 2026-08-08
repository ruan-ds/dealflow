from google import genai
from google.genai import types

from dealflow.config import (
    GOOGLE_GEMINI_API_KEY,
    GOOGLE_GEMINI_MODEL,
)


_client = genai.Client(api_key=GOOGLE_GEMINI_API_KEY)


COUPON_EXTRACTION_INSTRUCTION = (
    "Extract coupon codes exactly as written. "
    "Do not alter, infer, or invent codes. "
    "Return [] if none."
)


def extract_coupons(text: str) -> list[str] | None:
    response = _client.models.generate_content(
        model=GOOGLE_GEMINI_MODEL,
        contents=text,
        config=types.GenerateContentConfig(
            system_instruction=COUPON_EXTRACTION_INSTRUCTION,
            response_mime_type="application/json",
            response_schema=list[str],
            max_output_tokens=64,
        ),
    )

    result = response.parsed

    if not result:
        return None

    return result