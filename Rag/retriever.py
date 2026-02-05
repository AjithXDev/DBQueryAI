from langchain_qdrant import QdrantVectorStore
from langchain_huggingface import HuggingFaceEmbeddings
from model import load_model
import os
from dotenv import load_dotenv

load_dotenv()

QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

qdrant = QdrantVectorStore.from_existing_collection(
    embedding=embeddings,
    collection_name="Database_Documents",
    url=QDRANT_URL, 
    api_key=QDRANT_API_KEY,
)

query = input("Enter your query: ")

docs = qdrant.similarity_search(query, k=2)

context = "\n".join([d.page_content for d in docs])

prompt = f"""
Use the below database information to answer the question.
you are very expect in database management systems and SQL.
you provide only adequate and precise answers.
you do not make up answers if the information is not available in the context.
you must give answer only based on the context.
you must give sql queries and outputs if the question is related to sql or database outputs.

Context:
{context}

Question:
{query}
"""

answer = load_model(prompt)
print("\n Answer:\n", answer)
