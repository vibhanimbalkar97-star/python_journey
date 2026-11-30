# how to load text document = from langchain import library textloader

from langchain_community.document_loaders import TextLoader

data = TextLoader("./notes.txt")

# convert into document object
docs = data.load()

print(docs[0].page_content) 
# [Document(metadata={'source': './notes.txt'}, page_content='Hello how are you \n\nI want to see what can I do and also I need your help \nplease help me')]

