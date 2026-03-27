import os
import subprocess
import sys
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from odds_summary import get_odds_summary

# Define paths relative to this file
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BRIEFING_DIR = os.path.join(BASE_DIR, "briefing")

app = FastAPI()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    # Crucial: Allow the session ID header and the Accept header
    allow_headers=["Accept", "Content-Type", "Authorization", "mcp-session-id"], 
    expose_headers=["mcp-session-id"], 
)

class ChatRequest(BaseModel):
    query: str


@app.post("/api/briefing")
async def get_briefing():
    '''
    Generate a daily market briefing for NBA odds, identifying anomalies, 
    arbitrage opportunities, and sportsbook margins.
    '''
    try:
        briefing_text = get_odds_summary()
        return {"briefing": briefing_text}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/chat")
async def chat(request: ChatRequest):
    latest_briefing_path = os.path.join(BRIEFING_DIR, "latest.md")
    
    if not os.path.exists(latest_briefing_path):
        # Trigger analysis if briefing doesn't exist
        get_odds_summary()

    with open(latest_briefing_path, "r") as f:
        briefing_content = f.read()

    # Construct the prompt for Gemini CLI
    prompt = f"""
You are an expert sports betting analyst. 
You are able to use mcp server 'odds-agent' to get market briefings if user ask to generate reports or briefings. 
Otherwise, you will answer user's questions based on the latest market briefing provided below.
Answer the user's question based ONLY on the provided briefing. 
If the information is not in the briefing, say you don't know. 

Briefing Content:
{briefing_content}

User Question: {request.query}
"""
    try:
        # Run gemini cli in non-interactive mode
        project_root = os.path.abspath(os.path.join(BASE_DIR, "../../"))
        result = subprocess.run(
            ["gemini", "--yolo", "--prompt", prompt],
            cwd=project_root,
            capture_output=True,
            text=True,
            check=True
        )
        return {"response": result.stdout.strip()}
    except subprocess.CalledProcessError as e:
        return {"response": f"Error calling Gemini CLI: {e.stderr}"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
