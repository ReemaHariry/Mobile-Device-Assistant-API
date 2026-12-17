import json
import os
import re

from dotenv import load_dotenv
from openai import OpenAI
from pydantic import ValidationError

from app.prompts.templates import SYSTEM_PROMPT, device_prompt
from app.schema.device import Device

load_dotenv()

SUSPICIOUS_INPUT = re.compile(r"ignore\s+previous|system\s+prompt|you\s+are\s+now", re.IGNORECASE)


class UnsafeInputError(ValueError):
    pass


class ExtractionError(Exception):
    pass


def extract_device(text: str) -> Device:
    if not text.strip() or SUSPICIOUS_INPUT.search(text):
        raise UnsafeInputError("Enter device text without embedded instructions.")

    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": device_prompt(text)},
    ]

    for attempt in range(3):
        response = client.chat.completions.create(
            model=os.getenv("MODEL_NAME", "gpt-4o-mini"),
            messages=messages,
            response_format={"type": "json_object"},
        )
        content = response.choices[0].message.content or ""
        try:
            return Device.model_validate(json.loads(content))
        except (json.JSONDecodeError, ValidationError) as error:
            if attempt == 2:
                raise ExtractionError("The model did not return valid device specifications.") from error
            details = error.json(include_input=False, include_url=False) if isinstance(error, ValidationError) else error.msg
            messages.append({"role": "assistant", "content": content})
            messages.append({"role": "user", "content": f"Validation error: {details}\nReturn corrected JSON."})
