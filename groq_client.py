
import os
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")

if not API_KEY:
    raise ValueError("GROQ_API_KEY not found in .env file!")

# Connect to Groq
client = Groq(api_key=API_KEY)

MODEL = "openai/gpt-oss-120b"


def run_agent(name, system_prompt, user_input):

    print(f"\n{'=' * 12} {name} {'=' * 12}")

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_input}
            ],
            temperature=0.4,
            max_completion_tokens=1000
        )

        output = response.choices[0].message.content

        if not output:
            print("No response generated.")
            return None

        print(output)
        return output

    except Exception as error:
        print(f"Groq API Error: {error}")
        return None
