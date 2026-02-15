import base64
import json
from openai import OpenAI
from config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)


def encode_image(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


def extract_event_from_image(image_path):
    base64_image = encode_image(image_path)

    response = client.responses.create(
        model="gpt-4.1",
        input=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "input_text",
                        "text": """
Extract calendar event details from this screenshot.

Return ONLY valid JSON in this format:

{
  "title": "...",
  "start_time": "... ISO format ...",
  "end_time": "... ISO format ...",
  "location": "..."
}

Rules:
- Use Asia/Kolkata timezone
- If end_time not found, assume 1 hour duration
- No explanation text
"""
                    },
                    {
                        "type": "input_image",
                        "image_url": f"data:image/png;base64,{base64_image}",
                    },
                ],
            }
        ],
    )

    output_text = response.output[0].content[0].text.strip()

    # Strip markdown code fences if present (e.g. ```json ... ```)
    if output_text.startswith("```"):
        lines = output_text.split("\n")
        # Remove first line (```json) and last line (```)
        lines = lines[1:]
        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]
        output_text = "\n".join(lines).strip()

    return json.loads(output_text)
