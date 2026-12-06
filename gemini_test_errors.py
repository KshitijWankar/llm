from google import genai
from google.genai import errors

# crating a client object that taalks with gemini on behalf of us

client = genai.Client()
# this is api call
# client-< gemini client
try:
    response=client.models.generate_content(
        model="gemini-3.8-flash",
        contents="explain python"
    )
    print(response.text)

# only gives output text instead of the whole interaction
except errors.APIError as e:
    print("gemini api error",e.code)
    print(e.message)

    