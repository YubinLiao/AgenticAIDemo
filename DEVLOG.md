# Development Log

This document tracks the development process, key decisions, and the role of AI in building the Odds Analysis Agent.

## Phase 1: Initial Setup & Planning
- **AI Tool Selection:** Gemini Cli is used to do code assisit. This tool is Free with daily quote. Alternatively, online AI model API could works as well, but need to obtain API key and to pay on token usage. Gemini Cli also selected for chatbot
- **Initial Project Setup:** Mnaully create project directory structure.
    * /app/client
    * /app/server
    * /app/server/briefing
    * /data

- **Create project spec:** Extrac project spec from the assignment pdf by removing the instruction for enginner/human


### AI Tool Usage

- **Create Backend API:** Used Gemini CLI's context understanding to interpret the request based on the `project_spec.txt`, to create back end api with Python Fastapi. Prompt like below:
```
you are a software engineer to complete a project "odds analysis, project spec in @... the project should design with client (a web page to trigger odd analysis job, and UI for chatbot), and backend api. 

at this step, let's Do the backend api first,  use python fastapi framework, create venv, place package requirment in requirement.txt, install required packages,  all source code should be in @app/server folder. 
API spec: 
1. post('/api/briefing') which call analyze_odds calss (analyze_odds will fetch data @data/ that detect anomalies, analyze, do math, create brifing if .md format, and place in @app/server/briefing/ folder, return the text of briefing in response )
2. post('/api/chat'), which use local gemini cli in non interactive mode, that read briefing md file, and answer passed query, sample query 'tell me what is the lowest vig in the report'
```
- **Task Interpretation:** Run and debug backend api service. Used Gemini CLI's context understanding to understand the bugs, and provide fix to the bug. Prompt example:
```
the briefing (or chat) api getting error with messasge of '...' with input of ..., find the root cause and fix the bug
```
- **Front End UI:** Create front end base on 'project_spec'.txt, with prompt:
```
the backend apis have been completed, base on @project_spec.txt, and @app/server/main.py for api implementation, now create a frontend web page under folder @app/client,  create a simply web page with a button for user to call post    api/briefing api, and display the response in a text filed. And a chatbot user input text field, and a button to submit the query to post /api/chat, display the response to user  
```

- **Create GEMINI.md and Devlog:** The request to create this DEVLOG is a direct result of the model parsing the project requirements. (might be better to creat DEVLOG in earlier step, so it could be log more prompt.)

### Key Decisions & Rationale

- **Log Format:** Creating this `DEVLOG.md` as the first step to ensure compliance with the project specification. The format will follow the structure requested in `project_spec.txt`: AI tool usage, prompt iterations, key decisions, and future improvements.
- **Technology Stack:** The initial stack (Python/FastAPI) was provided. The immediate plan is to build out the core analysis logic in `analyzer.py` as outlined in the `GEMINI.md` file.
- **Architecture:** The application will follow a client-server model. 
- **Backend:** A Python FastAPI server (`app/server`) will handle data analysis, anomaly detection, and briefing generation. It will expose API endpoints for the client.
- **Frontend:** A simple HTML/JavaScript client (`app/client`) will provide the user interface for triggering analysis, displaying briefings, and interacting with the chat agent.  

### Prompt Iterations

*No significant prompt engineering has occurred yet. This section will be updated as the agent's system prompts and tool-use prompts are developed.*
### local deployment Screenshot 
![API Screenshot](docs/apiscreen.png)
![UI Screenshot](docs/UIscreen.png)

### Future Improvements

*This section will be populated with ideas for future work as the project progresses.*

- Implement the core odds calculation and anomaly detection logic with AI code assist. Myself know nothing about odds math, existing calculation created by AI, which looks correct as of now. Definitly can be enriched and improved. Especially the "Bonus" part in the project spec.
- Build the MCP tool for briefing generation with FastMacp, that turn a FastAPI endpoints to MCP tool, so that enable LLM to generate briefing.
- Build agent skills, enable LLM to fetch briefing doc, instead of hard coded ppromt
- Deployment to public hosting platform (limitation of environment: I do not have account in any of Vercel, Railway, Fly.io, or equivalent, I do not pay for AI api key, so that only can use local model)
- Kubernete deployment, should be easy to create docker file build image, and helm chat or menifest file, with AI assist
- adding capability to switching LLM model
