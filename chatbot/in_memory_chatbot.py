from dotenv import load_dotenv
import os
from openai import OpenAI

def in_memory_chatbot():
    load_dotenv()
    client = OpenAI(
        base_url=os.getenv('OPENAI_ENDPOINT'),
        api_key=os.getenv('OPENAI_API_KEY'),
    )
    print("+" * 40)
    print("Welcome to Kishore AI Chatbot")
    print("+" * 40)

    history = []  # created once, outside the loop

    while True:
        user_question = input("\nAsk Question: ").strip()
        if user_question.lower() == "quit":
            print("Goodbye!")
            break
        if not user_question:
            continue

        history.append({"role": "user", "content": user_question})

        response = client.chat.completions.create(
            model=os.getenv('OPENAI_MODEL'),
            messages=history,
        )

        reply = response.choices[0].message.content
        history.append({"role": "assistant", "content": reply})

        print("\nAI:", reply)

in_memory_chatbot()