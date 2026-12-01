from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import TextLoader

data = TextLoader("./notes.txt")

docs = data.load()

splitter = CharacterTextSplitter(
    separator="",
    chunk_size=8,
    chunk_overlap=1
)

chunks = splitter.split_documents(docs)
print(len(chunks))

for i in chunks:
    print(i)
    print("----------------------------------")


"""
**Chunk Overlap** means repeating a few characters from the end of the previous chunk at the beginning of the next chunk.

It helps prevent important information from getting lost when text is split.

**Example:**

Suppose:

- `chunk_size = 20`
- `chunk_overlap = 5`

Original text:

```
Machine learning is very useful for AI.
```

Chunks:

```
Chunk 1: Machine learning is
Chunk 2: ning is very useful
Chunk 3: useful for AI.
```

Notice that some characters are repeated between chunks.

**Why use chunk overlap?**

If a sentence is split between two chunks, overlap helps maintain context so the LLM can understand the information better.

**In simple Hindi:**

Chunk overlap ka matlab hai pichhle chunk ke kuch characters ko next chunk mein repeat karna, taaki text ka context break na ho.

"""