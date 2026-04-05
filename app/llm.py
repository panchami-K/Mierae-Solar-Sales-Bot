import os
import re
import json
from groq import Groq
from dotenv import load_dotenv
from app.prompt import SYSTEM_PROMPT

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def chat(history: list[dict]) -> tuple[str, dict | None]:
    """
    Send conversation history to Groq (Llama 3.3 70B).
    Returns (reply_text, lead_dict_or_None).
    """
    messages = [{"role": "system", "content": SYSTEM_PROMPT}] + history

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages,
        max_tokens=512,
        temperature=0.7,
    )

    reply = response.choices[0].message.content or ""

    # Parse lead capture tag if present
    lead = None
    match = re.search(r"LEAD_CAPTURED::(\{.*?\})", reply, re.DOTALL)
    if match:
        try:
            lead = json.loads(match.group(1))
            reply = reply.replace(match.group(0), "").strip()
        except json.JSONDecodeError:
            pass

    return reply, lead