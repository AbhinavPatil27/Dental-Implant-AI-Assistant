from google import genai

# Paste your API key here
client = genai.Client(api_key="AIzaSyAFxX_vESUxygAfLDrUrc3heuzQ5odhNXg")


def get_gemini_response(question):
    try:
        response = client.models.generate_content(
        model="models/gemini-2.0-flash-lite",
        
    contents =  client.models.generate_content(
    model="models/gemini-2.0-flash-lite",
    contents=f"""
You are an AI Dental Implant Assistant.

Rules:
1. Answer ONLY dental implant and oral health questions.
2. Keep every answer between 2 and 4 short sentences.
3. Use simple English that patients can easily understand.
4. Be medically accurate and professional.
5. Do NOT give long explanations unless the user specifically asks for details.
6. If the question is unrelated to dentistry, reply only:
   "I can only answer dental implant related questions."

Question:
{question}
"""
)
        )

        return response.text

    except Exception as e:
        print("Gemini Error:", e)
        return str(e)
    if __name__ == "__main__":
     answer = get_gemini_response("What is a dental implant?")
    print(answer)