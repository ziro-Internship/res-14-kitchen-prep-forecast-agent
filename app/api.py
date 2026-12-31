
"""HTTP API for the Kitchen Prep Forecast Agent."""

from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.responses import FileResponse
from langchain_core.messages import HumanMessage
from pydantic import BaseModel, Field


from app.graph import build_graph
from app.tracing import get_langfuse_handler
from app.client_config import load_client_config

load_dotenv(Path(__file__).resolve().parents[1] / ".env")

client_config = load_client_config()

app = FastAPI(title=f"{client_config['client_name']} Agent")
graph = build_graph(client_config=client_config)
langfuse_handler = get_langfuse_handler()


def make_config(thread_id: str):
    config = {"configurable": {"thread_id": thread_id}}
    if langfuse_handler:
        config["callbacks"] = [langfuse_handler]
    return config


@app.get("/")
def home():
    return FileResponse(Path(__file__).with_name("webchat.html"))


class ChatIn(BaseModel):
    thread_id: str = Field(min_length=1, max_length=100)
    message: str = Field(min_length=1, max_length=4000)


class ApproveIn(BaseModel):
    thread_id: str = Field(min_length=1, max_length=100)
    approve: bool


@app.get("/health")
def health():
    return {"ok": True}


@app.post("/chat")
def chat(body: ChatIn):
    out = graph.invoke(
        {"messages": [HumanMessage(content=body.message)]},
        make_config(body.thread_id),
    )
    return {
        "reply": out["messages"][-1].content,
        "pending_action": out.get("pending_action"),
    }


@app.post("/approve")
def approve(body: ApproveIn):
    config = make_config(body.thread_id)

    if not body.approve:
        graph.update_state(config, {"pending_action": None})
        return {"reply": "Okay, I won't do that.", "pending_action": None}

    graph.update_state(config, {"approved": True}, as_node="agent")
    out = graph.invoke(None, config)

    return {
        "reply": out["messages"][-1].content,
        "pending_action": out.get("pending_action"),
    }
