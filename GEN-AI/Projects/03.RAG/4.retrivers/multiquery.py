from langchain_core.documents import Document
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_classic.retrievers.multi_query import MultiQueryRetriever

load_dotenv()

docs = [
    Document(page_content="Gradient descent is an optimization algorithm used in machine learning."),
    Document(page_content="Gradient descent minimizes the loss function."),
    Document(page_content="Gradient descent is an optimization that minimizes the loss function."),
    Document(page_content="Neural networks use gradient descent for training."),
    Document(page_content="Support Vector Machines are supervised learning algorithms.")
]

embedding_model = HuggingFaceEmbeddings()

vectorstore = Chroma.from_documents(docs, embedding_model)

retrivers = vectorstore.as_retriever()

llm = ChatGroq(model='openai/gpt-oss-20b')

multi_query_retriver = MultiQueryRetriever(
    retriever=retrivers,
    llm = llm
)

query = "What is gradient descent?"

docs = multi_query_retriver.invoke(query)

print("\nRetrieved Documents:\n")

for doc in docs:
    print(doc.page_content)