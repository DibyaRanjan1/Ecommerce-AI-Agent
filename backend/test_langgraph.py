import os
import logging
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI



logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Load environment variables
load_dotenv()

# ----- Models -----
class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    reply: str

# ----- FastAPI Setup -----
app = FastAPI(title="Support Copilot API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],  # Frontend URLs
    allow_credentials=True,
    allow_methods=["*"],  # Allow all HTTP methods
    allow_headers=["*"],  # Allow all headers
)

# LLM
llm = ChatOpenAI(model="gpt-3.5-turbo")

# ----- Nodes -----
def classify_intent(state: dict):
    """Simple intent classifier"""
    logger.debug(f"Classifying intent for state: {state}")
    msg = state.get("message", "").lower()
    if "order" in msg:
        logger.debug("Intent classified as: order_lookup")
        return {"intent": "order_lookup"}
    elif "refund" in msg or "policy" in msg:
        logger.debug("Intent classified as: faq")
        return {"intent": "faq"}
    elif "cancel" in msg or "angry" in msg:
        logger.debug("Intent classified as: escalate")
        return {"intent": "escalate"}
    else:
        logger.debug("Intent classified as: fallback")
        return {"intent": "fallback"}

def faq_node(state: dict):
    """Mock FAQ retrieval"""
    return {"reply": "Our refund policy is 7 days with full return."}

def order_lookup_node(state: dict):
    """Mock order lookup"""
    # Ensure we have the original message
    original_message = state.get("message", "your order")
    return {"reply": f"Order status for '{original_message}': Shipped and on the way."}

def fallback_node(state: dict):
    """Fallback to LLM free-form answer"""
    # Ensure we have the original message
    original_message = state.get("message", "Hello")
    response = llm.invoke(original_message)
    return {"reply": response.content}

def escalate_node(state: dict):
    """
    Human-in-the-loop escalation.
    Instead of auto-answering, we pause and ask a human to step in.
    """
    return {"reply": "⏸ Escalated to human agent. Please provide response."}

# ----- LangGraph -----
graph = StateGraph(dict)

graph.add_node("classify", classify_intent)
graph.add_node("faq", faq_node)
graph.add_node("order", order_lookup_node)
graph.add_node("fallback", fallback_node)
graph.add_node("escalate", escalate_node)

graph.set_entry_point("classify")

graph.add_conditional_edges(
    "classify",
    lambda state: state["intent"],
    {
        "faq": "faq",
        "order_lookup": "order",
        "escalate": "escalate",
        "fallback": "fallback",
    },
)

graph.add_edge("faq", END)
graph.add_edge("order", END)
graph.add_edge("fallback", END)

compiled_graph = graph.compile()

# ----- API -----
@app.post("/chat", response_model=ChatResponse)
async def chat(req: ChatRequest):
    result = compiled_graph.invoke({"message": req.message})
    return ChatResponse(reply=result["reply"])
