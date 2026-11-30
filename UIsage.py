
import streamlit as st
from dotenv import load_dotenv
load_dotenv()

from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel
from typing import List, Optional
from langchain_core.output_parsers import PydanticOutputParser

# Initialize model
model = init_chat_model("groq:openai/gpt-oss-120b")

# Pydantic Model
class Movie(BaseModel):
    title: str
    release_year: Optional[int] = None
    genre: List[str]
    director: Optional[str] = None
    cast: List[str]
    rating: Optional[float] = None
    summary: str

# Output Parser
parser = PydanticOutputParser(pydantic_object=Movie)

# Prompt Template
prompt = ChatPromptTemplate.from_messages([
    ("system", """
    Extract movie information from the given paragraph.
    Do not invent missing information.
    Use null for missing optional values and empty lists for missing lists.

    {format_instruction}
    """),
    ("human", "{paragraph}")
])

# Streamlit UI
st.set_page_config(
    page_title="Movie Information Extractor",
    page_icon="🎬",
    layout="centered"
)

st.title("🎬 Movie Information Extractor")
st.write("Extract structured movie information using AI.")
st.divider()

# User Input
para = st.text_area(
    "Enter your movie description:",
    placeholder="Example: Inception is a 2010 science fiction film directed by Christopher Nolan...",
    height=180
)

# Extract Button
if st.button("🚀 Extract Movie Information", use_container_width=True):

    if para.strip():

        with st.spinner("Analyzing movie information..."):

            final_prompt = prompt.invoke({
                "paragraph": para,
                "format_instruction": parser.get_format_instructions()
            })

            response = model.invoke(final_prompt)

            movie_data = parser.parse(response.content)

        st.success("Movie information extracted successfully!")

        st.subheader("🎥 Movie Details")

        st.write("**Movie Title:**", movie_data.title)

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Release Year",
                movie_data.release_year if movie_data.release_year is not None else "N/A"
            )

        with col2:
            st.metric(
                "Rating",
                movie_data.rating if movie_data.rating is not None else "N/A"
            )

        st.write("**🎭 Genre:**")
        st.write(", ".join(movie_data.genre) if movie_data.genre else "N/A")

        st.write("**🎬 Director:**", movie_data.director or "N/A")

        st.write("**⭐ Cast:**")
        if movie_data.cast:
            for actor in movie_data.cast:
                st.write("- ", actor)
        else:
            st.write("N/A")

        st.write("**📝 Summary:**")
        st.info(movie_data.summary)

        # Structured JSON
        st.subheader("📦 Structured Output")
        st.json(movie_data.model_dump())

    else:
        st.warning("Please enter a movie description first.")
