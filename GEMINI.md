# Gemini CLI Project Context: Odds Analysis Agent

This project is an AI-powered sports betting odds analysis tool designed to automate the detection of market anomalies, calculate betting margins (vig), and generate daily market briefings.

## Project Overview

- **Purpose:** Automate the manual review of sports betting odds data to identify stale lines, outlier prices, and value opportunities (e.g., arbitrage).
- **Core Technology:** 
    - **Backend:** Python FastAPI for API endpoints and analysis orchestration.
    - **Data Processing:** Pandas and built-in Python logic for odds calculations.
    - **AI Agent:** Integrates with Gemini CLI (via subprocess) to provide a chat interface for market briefings.
- **Architecture:** 
    - `app/server/analyzer.py`: Contains the `OddsAnalyzer` class which implements betting math (American to Implied Probability, Vig calculation) and anomaly detection logic.
    - `app/server/main.py`: The entry point for the FastAPI server, exposing endpoints for briefing generation and interactive chat.
    - `data/`: Contains the sample JSON dataset with NBA game odds across multiple sportsbooks.

## Getting Started

### Prerequisites
- Python 3.14+
- Gemini CLI (installed and configured globally as `gemini`)

### Building and Running

1. **Setup Backend:**
   ```bash
   cd app/server
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

2. **Run the Server:**
   ```bash
   python main.py
   ```
   The server will start on `http://0.0.0.0:8000`.

3. **Run the Frontend:**
   You can serve the frontend using any simple HTTP server (e.g., Python's built-in server):
   ```bash
   cd app/client
   ```
   Open `http://localhost:3001` in your browser.

4. **Endpoints:**
   - `POST /api/briefing`: Triggers the analysis of the sample data and returns a markdown-formatted briefing.
   - `POST /api/chat`: Takes a user query and returns a response grounded in the latest market briefing using the Gemini CLI.

### Data Format
The project uses a JSON dataset located at `data/sample_odds_data - Betstamp AI Odds Agent.json`. It includes:
- Spreads, Moneylines, and Totals in American format.
- 10 NBA games across 8 sportsbooks (DraftKings, FanDuel, Pinnacle, etc.).
- `last_updated` timestamps for stale line detection.

## Development Conventions

- **Odds Calculations:** All odds logic follows the formulas specified in `project_spec.txt`:
    - Implied Probability from American odds.
    - Vig/Margin calculation by summing implied probabilities.
    - Outlier detection based on consensus deviation.
- **Briefing Persistence:** Generated briefings are saved as Markdown files in `app/server/briefing/` with a timestamped filename and a `latest.md` symlink/copy for the chat context.
- **LLM Grounding:** The chat interface uses strictly grounded prompts to ensure the AI agent only answers based on the generated briefing.

## MCP Servers Setup

This project uses two MCP servers to expose its analysis capabilities to the Gemini CLI.

### 1. Local MCP Server (`odds-agent`)
A standard MCP server that runs locally via the project's Python virtual environment.

- **Purpose:** Direct access to the `get_odds_summary` function.
- **Setup:**
  Ensure the virtual environment is set up and dependencies are installed (see [Building and Running](#building-and-running)).
- **Configuration (in `.gemini/settings.json`):**
  ```json
  "mcpServers": {
    "odds-agent": {
      "command": "/path/to/venv/bin/python",
      "args": ["/path/to/app/server/odds_summary.py"]
    }
  }
  ```

### 2. FastAPI MCP Server (`fastapi-mcp`)
A remote MCP server that runs as a separate FastAPI instance, providing a web-based interface for tools.

- **Purpose:** Exposes analysis tools via a RESTful API (`/api/briefing`).
- **How to Run:**
  ```bash
  cd app/server
  source venv/bin/activate
  python fastapimcp.py
  ```
  The server will start on `http://localhost:8001`.
- **Configuration (in `.gemini/settings.json`):**
  ```json
  "mcpServers": {
    "fastapi-mcp": {
      "url": "http://localhost:8001/mcp"
    }
  }
  ```

## Agent Skills

### NBA Odds Analysis Skill (`nba-odds-analysis`)
A specialized skill for generating and analyzing NBA market briefings.

- **Purpose:** Automates the fetching of market data and provides a grounded interactive Q&A session.
- **How to Enable:**
  Run the following command in your interactive Gemini CLI session to load the skill:
  ```bash
  /skills reload
  ```
- **How to Trigger:**
  Use natural language commands such as:
  - "Generate an NBA market briefing"
  - "Give me an odds summary for today's games"
  - "Analyze the NBA betting data for anomalies"
- **Workflow:**
  1. **Phase 1 (Analysis):** The agent calls the `odds-agent` MCP tool to retrieve the latest odds summary.
  2. **Phase 2 (Q&A):** The agent enters a grounded Q&A mode, answering only from the summary's data to ensure mathematical accuracy and prevent hallucinations.

## TODOs / Roadmap
- [ ] Implement a frontend in `app/client/` to display briefings and provide the chat interface (as specified in the project goal).
- [ ] Add more sophisticated anomaly detection (e.g., standard deviation for spread/total lines).
- [ ] Integrate live odds APIs to replace the sample JSON data.
