from google import genai

client = genai.Client()

print("Sending request to Gemini...", flush=True)

stream = client.interactions.create(
    model="gemini-3.8-flash",
    input=(
        "In Game of Thrones, who says he always wanted to rule Winterfell? "
        "Explain the character's journey in three short paragraphs."
    ),
    stream=True,
)

for event in stream:
    print(f"\n[event: {event.event_type}]", flush=True)

    if event.event_type == "step.delta" and event.delta.type == "text":
        print(event.delta.text, end="", flush=True)

print()