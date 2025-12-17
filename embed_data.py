import os, uuid
from pinecone import Pinecone
from sentence_transformers import SentenceTransformer

pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
index = pc.Index("vulnerability-index")

model = SentenceTransformer("all-MiniLM-L6-v2")

for file in os.listdir("data"):
    text = open(f"data\\{file}", encoding="utf-8").read()
    vector = model.encode(text).tolist()

    index.upsert([{
        "id": str(uuid.uuid4()),
        "values": vector,
        "metadata": {"text": text}
    }])

print("Vulnerability data indexed")
