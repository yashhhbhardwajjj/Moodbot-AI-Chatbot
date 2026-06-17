from dotenv import load_dotenv
load_dotenv()

try:
    import streamlit as st  # type: ignore[import]
except ModuleNotFoundError as e:
    raise ModuleNotFoundError(
        "Streamlit is required to run this application. Install it with `pip install streamlit`."
    ) from e

from langchain_core.prompts import ChatPromptTemplate
from langchain_mistralai import ChatMistralAI

# Model
model = ChatMistralAI(model="mistral-small-2506")

# Prompt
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
])

# UI
st.set_page_config(
    page_title="Information Extractor",
    page_icon="📄",
    layout="wide"
)

st.title("📄 Information Extractor")
st.write("Paste any paragraph and extract useful information.")

paragraph = st.text_area(
    "Enter Paragraph",
    height=250,
    placeholder="Paste your paragraph here..."
)

if st.button("Extract Information", use_container_width=True):

    if paragraph.strip():

        with st.spinner("Analyzing..."):

            final_prompt = prompt.invoke(
                {"paragraph": paragraph}
            )

            response = model.invoke(final_prompt)

            st.subheader("Result")
            st.markdown(response.content)

    else:
        st.warning("Please enter a paragraph.")