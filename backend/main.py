
import os
import logging
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI

# Configure logging
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Load environment variables
load_dotenv()

# Check for OpenAI API key
if not os.getenv("OPENAI_API_KEY"):
    logger.error("OPENAI_API_KEY environment variable is not set")
    raise ValueError(
        "OPENAI_API_KEY environment variable is not set. "
        "Please set it in your .env file or environment variables."
    )
else:
    logger.info("OpenAI API key loaded successfully")

# Models
class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    reply: str

app = FastAPI(title="Support Copilot API")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],  # Frontend URLs
    allow_credentials=True,
    allow_methods=["*"],  # Allow all HTTP methods
    allow_headers=["*"],  # Allow all headers
)

# --- LangGraph Setup ---
# Try to use gpt-4 first, fallback to gpt-3.5-turbo if not accessible
try:
    logger.info("Attempting to initialize GPT-4 model...")
    llm = ChatOpenAI(model="gpt-4")
    # Test the model with a simple prompt
    test_result = llm.invoke("Hello")
    logger.info("GPT-4 model initialized successfully")
except Exception as e:
    logger.warning(f"GPT-4 not accessible: {e}")
    logger.info("Falling back to GPT-3.5-turbo model...")
    try:
        llm = ChatOpenAI(model="gpt-3.5-turbo")
        # Test the model with a simple prompt
        test_result = llm.invoke("Hello")
        logger.info("GPT-3.5-turbo model initialized successfully")
    except Exception as e2:
        logger.error(f"Both models failed: {e2}")
        raise ValueError(f"Unable to initialize any OpenAI model. Please check your API key and model access: {e2}")

def llm_node(state: dict):
    """LLM Node that generates a reply"""
    result = llm.invoke(state["message"])
    return {"reply": result.content}

# Build LangGraph
graph = StateGraph(dict)
graph.add_node("llm_node", llm_node)
graph.set_entry_point("llm_node")
graph.add_edge("llm_node", END)
compiled_graph = graph.compile()

# --- API Endpoint ---
@app.get("/health")
async def health_check():
    """Health check endpoint to verify model status"""
    try:
        # Test the current model
        test_result = llm.invoke("Test")
        return {
            "status": "healthy",
            "model": llm.model_name,
            "message": "Model is working correctly"
        }
    except Exception as e:
        return {
            "status": "unhealthy",
            "model": getattr(llm, 'model_name', 'unknown'),
            "error": str(e)
        }

@app.post("/chat", response_model=ChatResponse)
async def chat(req: ChatRequest):
    logger.debug(f"Received chat request: {req.message}")
    try:
        logger.debug("Invoking LangGraph with message")
        result = compiled_graph.invoke({"message": req.message})
        logger.debug(f"LangGraph result: {result}")
        return ChatResponse(reply=result["reply"])
    except Exception as e:
        logger.error(f"Error in chat endpoint: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=500,
            detail=f"Error processing chat request: {str(e)}"
        )

