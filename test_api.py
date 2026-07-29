from google import genai

client = genai.Client(api_key="AIzaSyAFxX_vESUxygAfLDrUrc3heuzQ5odhNXg")

try:
    response = client.models.generate_content(
        model="models/gemini-2.0-flash-lite",
        contents="Say Hello"
    )

    print("SUCCESS!")
    print(response.text)

except Exception as e:
    print("ERROR:")
    print(e)