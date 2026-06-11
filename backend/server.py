from fastapi import FastAPI
from langserve import add_routes
import uvicorn
import os
from model import movie_chain

app = FastAPI(
    title="Movie Review API",
    version="1.0",
    description="Movie Review Assistant using Groq + LangChain"
)

add_routes(
    app,
    movie_chain,
    path="/movie"
)

if __name__ == "__main__":
    uvicorn.run(
    app,
    host="0.0.0.0",
    port=int(os.environ.get("PORT", 8000))
)