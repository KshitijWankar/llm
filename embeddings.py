from google import genai

client = genai.Client()

result = client.models.embed_content( #convert the content into embedding
    model="gemini-embedding-2",
    contents="refun requests are allowed within 7 days"
)

#print(result.embeddings) 
vector=result.embeddings[0].values#	The entire vector for the first input, as a list of numbers
print(vector) # list generated using these is call embedding vectors 
#gives pehle number ke embedddings
