import os
from openai import OpenAI
from dotenv import load_dotenv

# .env file load
load_dotenv()

# API key read
API_KEY = os.getenv("OPENROUTER_API_KEY")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=API_KEY
)

history = []

print("Simple GPT-5 Mini Chatbot (type 'quit' to exit)")

while True:
    user_input = input("\nYou: ").strip()
    if user_input.lower() in ["quit", "exit"]:
        print("Goodbye!")
        break

    history.append({"role": "user", "content": user_input})

    try:
        response = client.chat.completions.create(
            model="openai/gpt-5-mini",
            messages=history,
            max_tokens=500   # safe limit
        )
        bot_reply = response.choices[0].message.content
        print(f"Bot: {bot_reply}")

        history.append({"role": "assistant", "content": bot_reply})

    except Exception as e:
        print("Error:", e)
