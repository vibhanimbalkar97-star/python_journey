# the all code where models, ptompt templates, load document
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

load_dotenv()

# data = TextLoader("./notes.txt")
data = PyPDFLoader("../Projects/03.RAG/1.document-loader/GRU.pdf")

docs = data.load()

splitters = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=100
)

chunks = splitters.split_documents(docs)

template = ChatPromptTemplate.from_messages([
    ('system', 
    """
    You are the AI that summarizes text
    """),
    ('human', "{data}")
])

model = ChatGroq(model='openai/gpt-oss-20b')

prompt = template.format_messages(data=docs[0].page_content)

response = model.invoke(prompt)

print(response.content)