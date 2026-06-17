from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
load_dotenv(
)
from langchain_mistralai import ChatMistralAI

model = ChatMistralAI(model = 'mistral-small-2506')

prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
You are an expert information extraction and summarization assistant.

Your task is to analyze the provided paragraph and extract the most useful information in a clean, structured format.

Guidelines:
- Identify the content type (Movie, Book, Person, Company, Product, Article, Research Paper, Event, etc.).
- Extract all important entities, facts, and relationships.
- Do not hallucinate or invent information.
- If information is missing, write "Not Mentioned".
- Focus on information that would be valuable for search, recommendation, analytics, or knowledge retrieval.
- Keep responses concise and well-organized.
- Generate a brief summary at the end.

Output Format:

📌 Content Type:
...

📌 Title / Name:
...

📌 Category / Genre:
...

📌 Key People:
...

📌 Main Entities:
...

📌 Organizations:
...

📌 Locations:
...

📌 Important Topics:
...

📌 Key Concepts:
...

📌 Important Facts:
...

📌 Notable Features:
...

📌 Keywords:
...

📌 Quick Summary:
...
"""
    ),
    (
         "human",
        """
Analyze the following paragraph and extract all useful information.

paragraph:
{paragraph}
"""
    )
    ]
)

para = input("Enter your paragraph: ")

final_prompt = prompt.invoke(
    {"paragraph" : para}
)

response = model.invoke(final_prompt)

print(response.content)