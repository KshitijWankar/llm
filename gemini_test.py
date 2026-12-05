from google import genai

# crating a client object that taalks with gemini on behalf of us

client = genai.Client()
# this is api call
# client-< gemini client
interactions = client.interactions.create(
    model="gemini-3.8-flash",
    input="when he gets the chance to rule winterfell he says he always wanted it ,who says that "
    ""

)

# only gives output text instead of the whole interaction
print(interactions.output_text)
