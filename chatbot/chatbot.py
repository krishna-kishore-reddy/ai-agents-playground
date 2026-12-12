from dotenv import load_dotenv
import os
from openai import OpenAI

def simple_chat_bot():
    load_dotenv()
    client = OpenAI(
        base_url=os.getenv('OPENAI_ENDPOINT'),
        api_key=os.getenv('OPENAI_API_KEY'),
    )
    print("+" * 40)
    print("Welcome to Kishore AI Chatbot")
    print("+" * 40)

    while True:
        user_question = input("\nAsk Question: ").strip()
        if user_question.lower() == "quit":
            print("Goodbye!")
            break
        if not user_question:
            continue

        response = client.chat.completions.create(
            model=os.getenv('OPENAI_MODEL'),
            messages=[{"role": "user", "content": user_question}],
        )

        print("\nAI:", response.choices[0].message.content)

simple_chat_bot()