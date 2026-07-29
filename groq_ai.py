from groq import Groq
import os

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def get_groq_response(question):
    try:
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "system",
                    "content": """
You are SmileCare Dental Clinic AI Assistant.

Rules:
1. Answer ONLY dental implant and oral health questions.
2. Keep answers short (2-3 sentences).
3. Use simple English.
4. If the question is unrelated to dentistry, reply:
'I can only answer dental implant related questions.'
"""
                },
                {
                    "role": "user",
                    "content": question
                }
            ],
            temperature=0.3,
            max_tokens=80
        )

        return completion.choices[0].message.content

    except Exception as e:
        print("Groq Error:", e)
        return None


if __name__ == "__main__":
    answer = get_groq_response("What is a dental implant?")
    print(answer)