import json
from groq_ai import get_groq_response


def get_bot_response(user_message):

    # Try Groq AI first
    try:
        response = get_groq_response(user_message)

        if response:
            print("✅ Groq Response:", response)
            return response

    except Exception as e:
        print("❌ Groq Error:", e)

    # ---------------- JSON Fallback ----------------
    try:
        with open("data/implant_faq.json", "r") as file:
            faq = json.load(file)

        message = user_message.lower()

        for item in faq:
            for keyword in item["keywords"]:
                if keyword.lower() in message:
                    return item["answer"]

    except Exception as e:
        print("FAQ Error:", e)

    return "Sorry, I couldn't answer that question."