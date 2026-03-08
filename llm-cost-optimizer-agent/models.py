import os
import time
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("SAMBANOVA_API_KEY"),
    base_url="https://api.sambanova.ai/v1",
    timeout=60
)

def call_model(model_name, query):

    max_retries = 3

    for attempt in range(max_retries):
        try:

            response = client.chat.completions.create(
                model=model_name,
                messages=[{"role": "user", "content": query}],
                temperature=0.7
            )

            return response.choices[0].message.content

        except Exception as e:

            error_message = str(e)

            # Handle rate limit
            if "rate limit" in error_message.lower() or "429" in error_message:
                print("Rate limit hit. Retrying...")
                time.sleep(5)

            else:
                print("API Error:", e)
                return "Error generating response from model."

    return "Model temporarily unavailable due to API rate limits."