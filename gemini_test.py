from google import genai
from google.genai import errors

# crating a client object that taalks with gemini on behalf of us

client = genai.Client()
# this is api call
# client-< gemini client
interactions = client.interactions.create(
    model="gemini-3.8-flash",
    input="give me names of top 3 ai startup ",
    generation_config={
        "temperature": 1.0,
        "max_output_tokens": 300
    }

)

# only gives output text instead of the whole interaction
print(interactions.output_text)
