from google import genai

# crating a client object that taalks with gemini on behalf of us

client = genai.Client()
# this is api call
# client-< gemini client
stream = client.interactions.create(
    model="gemini-3.8-flash",
    input="when he gets the chance to rule winterfell he says he always wanted it ,who says that "
    "",
    stream=True,

)
for event in stream:
    if event.event_type == "step.delta":
        if event.delta.type == "text":
            print(event.delta.text, end="", flush=True)


# only gives output text instead of the whole interaction
print()
