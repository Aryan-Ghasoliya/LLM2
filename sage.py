from dotenv import load_dotenv
load_dotenv()

from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel
from typing import List,Optional
from langchain_core.output_parsers import PydanticOutputParser




model = init_chat_model("groq:openai/gpt-oss-120b")


class Movie(BaseModel):
    title: str 
    release_year : Optional[int]
    genre: List[str]
    director: Optional[str]
    cast: List[str]
    rating: Optional[float]
    summary: str

parsa = PydanticOutputParser(pydantic_object = Movie)

prompt = ChatPromptTemplate.from_messages(
      [("system", """
  Extract movie information from the paragraph
  {format_instruction}

"""),
('human',"{paragraph}")
      ]
)

para = input("Give your paragarph :")

final_prompt = prompt.invoke(
  {"paragraph" : para,
   "format_instruction": parsa.get_format_instructions()
   }

)

response = model.invoke(final_prompt)



print(response.content)