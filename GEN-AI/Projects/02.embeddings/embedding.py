from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv

load_dotenv()

# Load embedding model
embeddings = HuggingFaceEmbeddings(model='sentence-transformers/all-MiniLM-L6-v2')

# Input sentences
sentences = [
    "I love learning Generative AI",
    "I am studying machine learning",
    "I like eating pizza"
]

# Generate embeddings
vector = embeddings.embed_documents(sentences)

print(vector)