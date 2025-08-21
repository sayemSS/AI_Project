from openai import OpenAI

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key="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"
)

history = []

print("Simple GPT-5 Mini Chatbot (type 'quit' to exit)")

while True:
    user_input = input("\nYou: ").strip()
    if user_input.lower() in ["quit", "exit"]:
        print("Goodbye! ")
        break

    history.append({"role": "user", "content": user_input})

    try:
        response = client.chat.completions.create(
            model="openai/gpt-5-mini",
            messages=history,
            max_tokens = 500
        )
        bot_reply = response.choices[0].message.content
        print(f" Bot: {bot_reply}")

        history.append({"role": "assistant", "content": bot_reply})

    except Exception as e:
        print("Error:", e)
