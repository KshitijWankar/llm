from google import genai
client=genai.Client()

interactions=client.interactions.create(
    model="gemini-3.8-flash",
    input="explain machine learning in one simple sentence."
)

print(interactions.output_text)