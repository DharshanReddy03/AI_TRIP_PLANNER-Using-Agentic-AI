from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from starlette.responses import JSONResponse

from agent.agentic_workflow import GraphBuilder

load_dotenv()

app = FastAPI(title="AI Trip Planner API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class QueryRequest(BaseModel):
    question: str


@app.get("/health")
async def health_check():
    return {"status": "ok"}


@app.post("/query")
async def query_travel_agent(query: QueryRequest):
    try:
        react_app = GraphBuilder(model_provider="groq")()
        output = react_app.invoke({"messages": [query.question]})
        if isinstance(output, dict) and "messages" in output:
            final_message = output["messages"][-1]
            answer = getattr(final_message, "content", str(final_message))
        else:
            answer = str(output)
        return {"answer": answer}
    except Exception as exc:
        return JSONResponse(status_code=500, content={"error": str(exc)})
