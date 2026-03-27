import os
from fastmcp import FastMCP
from analyzer import OddsAnalyzer

# Define paths relative to this file
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "../../data/sample_odds_data - Betstamp AI Odds Agent.json")

mcp = FastMCP("Odds Analysis Agent")


@mcp.tool()
def get_odds_summary() -> str:
    """
    Generates a daily market briefing for NBA odds, identifying anomalies, 
    arbitrage opportunities, and sportsbook margins.
    """
    # Ensure we are in BASE_DIR when calling analyzer so it saves to the correct 'briefing' folder
    current_cwd = os.getcwd()
    try:
        os.chdir(BASE_DIR)
        analyzer = OddsAnalyzer(DATA_PATH)
        return analyzer.analyze()
    finally:
        os.chdir(current_cwd)

if __name__ == "__main__":
    mcp.run()
