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
   python -m http.server 3001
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

## TODOs / Roadmap
- [ ] Implement a frontend in `app/client/` to display briefings and provide the chat interface (as specified in the project goal).
- [ ] Add more sophisticated anomaly detection (e.g., standard deviation for spread/total lines).
- [ ] Integrate live odds APIs to replace the sample JSON data.
