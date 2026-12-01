In LangChain, when you load a document, you usually get two things:

1. **page_content:** The actual text or information extracted from the document.
2. **metadata:** Additional information about that document.

**Example:**

```
Document(    page_content="Machine learning helps computers learn from data.",    metadata={        "source": "machine_learning.txt"    })
```

| Field        | Meaning                        |
| ------------ | ------------------------------ |
| page_content | Actual document text           |
| metadata     | Information about the document |
| source       | Where the document came from   |

**Why metadata is useful?**

- To identify the original file or URL.
- To track which document contains particular information.
- To identify page numbers in PDFs.
- To filter documents during RAG searches.

**In simple Hindi:**

`page_content` matlab document ke andar ka actual text.

`metadata` matlab us document ki extra information, jaise file name, source, page number, etc.