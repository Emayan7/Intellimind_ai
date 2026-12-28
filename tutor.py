# tutor.py - AI tutor using Groq
import os
from dotenv import load_dotenv
from openai import OpenAI

# read GROQ_API_KEY from the .env file
load_dotenv()


def ask_tutor(question):
    # no key: tell the user
    if not os.getenv("GROQ_API_KEY"):
        return {"answer": "AI tutor is not set up. Add GROQ_API_KEY to the .env file.",
                "provider": "not-configured"}

    try:
        # same openai library, only the address is Groq
        client = OpenAI(api_key=os.getenv("GROQ_API_KEY"),
                        base_url="https://api.groq.com/openai/v1")
        # system = how the AI should behave, user = the question
        messages = [
            {"role": "system", "content": "You are IntelliMind AI, a patient beginner-friendly AI/ML tutor. Explain clearly and use examples."},
            {"role": "user", "content": question},
        ]
        response = client.chat.completions.create(model="openai/gpt-oss-20b", messages=messages)
        answer = response.choices[0].message.content
        return {"answer": answer, "provider": "groq"}
    except Exception as error:
        # show the real reason in the backend terminal
        print(error)
        return {"answer": "AI tutor request failed. See the backend terminal.",
                "provider": "error"}