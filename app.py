import os
from sentence_transformers import SentenceTransformer
from pinecone import Pinecone
from llama_cpp import Llama
from dotenv import load_dotenv
load_dotenv()

embedder = SentenceTransformer("all-MiniLM-L6-v2")

pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
index = pc.Index("vulnerability-index")

llm = Llama(
    model_path="models\\llama-2-7b-chat.Q4_K_M.gguf",
    n_ctx=768,
    n_threads=6,
    n_batch=64,
    temperature=0.2,
    verbose=False
)

def analyze(input_text):
    vector = embedder.encode(input_text).tolist()
    results = index.query(vector=vector, top_k=3, include_metadata=True)

    context = "\n".join([m["metadata"]["text"] for m in results["matches"]])

    prompt = f"""
You are a security expert.
Analyze the input and return ONLY JSON.

INPUT:
{input_text}

CONTEXT:
{context}

FORMAT:
{{
  "vulnerability": "",
  "severity": "",
  "description": "",
  "impact": "",
  "remediation": []
}}
"""
    output = llm(prompt, max_tokens=200)
    return output["choices"][0]["text"]

if __name__ == "__main__":
    user_input = open("sample_input.txt", encoding="utf-8").read()
    print(analyze(user_input))
