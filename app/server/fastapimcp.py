import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi_mcp import FastApiMCP
from odds_summary import get_odds_summary

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["Accept", "Content-Type", "Authorization", "mcp-session-id"], 
    expose_headers=["mcp-session-id"], 
)

@app.post("/api/briefing", operation_id="generate_briefing")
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

apimcp = FastApiMCP(
    app, 
    include_operations=["generate_briefing"], 
    name="Generate Briefing", 
    description="Generate a daily market briefing for NBA odds, identifying anomalies, arbitrage opportunities, and sportsbook margins.")
apimcp.mount_http()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
