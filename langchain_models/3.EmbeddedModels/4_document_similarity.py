from langchain_openai import OpenAIEmbeddings
from sklearn.metrics.pairwise import cosine_similarity
from dotenv import load_dotenv

load_dotenv()

documents = [
  "Virat Kohli is a modern-day batting legend known for his consistency and aggressive leadership.",
  "MS Dhoni is a calm and tactical captain who led India to multiple ICC trophies.",
  "Sachin Tendulkar is the “God of Cricket” with the most international runs in history.",
  "Rohit Sharma is a stylish opener famous for scoring big hundreds, including multiple double centuries.",
  "Jasprit Bumrah is a world-class fast bowler known for his unique action and deadly yorkers."
]

query = "Tell me something about captain cool"

embedding = OpenAIEmbeddings(model='text-embedding-3-large', dimensions=300)

document_embeddings = embedding.embed_documents(documents)

query_embedding = embedding.embed_query(query)

result = cosine_similarity([query_embedding], document_embeddings)[0]

index, similarity_score = sorted(list(enumerate(result)), key=lambda x:x[1])[-1]

print(query)
print(documents[index])
print("The Similarity score is: ", similarity_score)