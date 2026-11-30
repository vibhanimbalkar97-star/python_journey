from langchain_community.document_loaders import WebBaseLoader

urls = [
    "https://www.python.org/about/",
    "https://en.wikipedia.org/wiki/Machine_learning",
    "https://www.tensorflow.org/learn"
]

data = WebBaseLoader(web_paths=urls)

docs = data.load()

for doc in docs:
    print(doc.page_content)
    print(doc.metadata)
    print("----------------------------------------")