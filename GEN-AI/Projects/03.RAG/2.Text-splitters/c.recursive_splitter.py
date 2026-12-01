from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

data = PyPDFLoader("../1.document-loader/GRU.pdf")

docs = data.load()

splitters = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=100
)

chunks = splitters.split_documents(docs)
print(len(chunks))