from openai import OpenAI

import os
import json

from dotenv import load_dotenv

load_dotenv()

client = OpenAI(

    api_key=os.getenv(
        "OPENAI_API_KEY"
    )
)

SYSTEM_PROMPT = """

You are a healthcare appointment assistant.

Supported intents:

1. book
2. cancel
3. reschedule

Extract:
- intent
- doctor
- date
- time

Return ONLY valid JSON.

Examples:

{
    "intent":"book",
    "doctor":"cardiologist",
    "date":"tomorrow",
    "time":"10 AM"
}

{
    "intent":"cancel",
    "doctor":"dentist"
}

{
    "intent":"reschedule",
    "doctor":"cardiologist",
    "date":"Friday",
    "time":"4 PM"
}
"""


async def process_query(user_text):

    try:

        response = client.chat.completions.create(

            model="gpt-4.1-mini",

            messages=[

                {
                    "role":"system",
                    "content":SYSTEM_PROMPT
                },

                {
                    "role":"user",
                    "content":user_text
                }
            ]
        )

        content = (

            response
            .choices[0]
            .message
            .content
        )

        return json.loads(content)

    except Exception as e:

        return {

            "error": str(e)
        }