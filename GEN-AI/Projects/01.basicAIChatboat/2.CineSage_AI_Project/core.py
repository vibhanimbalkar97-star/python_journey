from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

model = ChatGroq(model='openai/gpt-oss-20b')

# create prompt template
prompt = ChatPromptTemplate.from_messages([
    (
    "system",
        """
        You are an expert movie information extractor.

        Extract useful movie information from the paragraph.

        Find these details:
        1. Movie Name
        2. Genre
        3. Director
        4. Main Cast
        5. Release Date
        6. Main Character
        7. Storyline
        8. Budget
        9. Worldwide Box Office Collection
        10. Main Themes

        Also provide a quick summary in 3-4 sentences.

        Instructions:
        - Extract information only from the given paragraph.
        - Do not make up missing information.
        - Write "Not mentioned" if information is unavailable.
        - Use clear headings and simple language.
        - Do not return JSON.
        """
    ),
    (
        "human",
        """
        Extract information from this movie paragraph:{movie_paragraph}
        """
        
    )
])

para = input("Give ypur paragraph: ")

final_prompt = prompt.invoke({"movie_paragraph": para})

response = model.invoke(final_prompt)

print(response.content)


"""
movies paragraph:
1\. **Inception (2010):** Inception is a science fiction thriller directed by Christopher Nolan. The movie stars Leonardo DiCaprio as Dom Cobb, a skilled thief who enters people's dreams to steal secrets. The film was released on July 16, 2010. Its budget was approximately $160 million, and it earned around $839 million worldwide. The movie explores dreams, reality, and subconscious thoughts.

2\. **Titanic (1997):** Titanic is a romantic disaster film directed by James Cameron. It stars Leonardo DiCaprio as Jack Dawson and Kate Winslet as Rose DeWitt Bukater. The movie was released on December 19, 1997. Its budget was approximately $200 million, and it earned over $2.2 billion worldwide. The story follows two people from different social classes who fall in love aboard the RMS Titanic.

3\. **Interstellar (2014):** Interstellar is a science fiction film directed by Christopher Nolan. It stars Matthew McConaughey as Cooper, a former NASA pilot who travels through a wormhole to find a habitable planet for humanity. The movie was released on November 7, 2014. Its budget was approximately $165 million, and it earned around $681 million worldwide. The film explores space exploration, time dilation, gravity, love, and survival.
"""