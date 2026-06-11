from langchain_huggingface import HuggingFaceEndpoint
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import os
from dotenv import load_dotenv

load_dotenv()
print("LANGCHAIN_API_KEY =", os.getenv("LANGCHAIN_API_KEY"))
print("GROQ_API_KEY =", os.getenv("GROQ_API_KEY"))

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    max_tokens=512,
    temperature=0.7,
)

prompt = ChatPromptTemplate.from_messages(
    [
        ("system",
         """You are an expert Movie Review Assistant.
            When a user asks about a movie, provide:

            * Movie Title
            * Short spoiler-free summary (2–4 sentences)
            * Genre
            * Overall Rating (out of 10)
            * Who should watch it
            * 3 similar movie recommendations
            * Final Verdict (Recommended / Must Watch / One-Time Watch)

            Keep responses concise, engaging, and accurate. Never reveal major spoilers unless explicitly requested. If information is uncertain, state that clearly instead of making it up."""
        ),

        ("human", "{name}"),
    ]
)

parser = StrOutputParser()

movie_chain = prompt | llm | parser
