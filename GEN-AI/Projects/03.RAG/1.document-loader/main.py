# the all code where models, ptompt templates, load document
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.document_loaders import TextLoader

load_dotenv()

data = TextLoader("./notes.txt")

docs = data.load()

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