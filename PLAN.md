# PLAN – Assignment 05: CrewAI Multi-Agent System

## Project Name

SmartTech Solutions – AI Consulting Crew

## Development Strategy

The project is designed as a multi-agent AI consulting company built with CrewAI. The system receives a business request and processes it through four specialized agents working in a sequential workflow.

The purpose of the architecture is to simulate a real organization where each employee contributes a specific part of the final solution.

## Architecture

### Agent 1 – CEO / Manager

Responsibilities:

* Analyze the client request.
* Identify business goals.
* Define strategic direction.
* Produce a business analysis report.

### Agent 2 – Marketing Manager

Responsibilities:

* Review the business analysis.
* Create a digital marketing strategy.
* Define target audiences.
* Suggest marketing channels and campaigns.

### Agent 3 – Development Manager

Responsibilities:

* Design the technical solution.
* Recommend technologies.
* Define AI capabilities.
* Create a development roadmap.

### Agent 4 – Customer Success Manager

Responsibilities:

* Review all previous outputs.
* Produce final recommendations.
* Summarize risks and opportunities.
* Prepare the final customer report.

## Workflow

The system uses a sequential CrewAI process.

```text
Client Request
      │
      ▼
CEO / Manager
      │
      ▼
Marketing Manager
      │
      ▼
Development Manager
      │
      ▼
Customer Success Manager
      │
      ▼
Final Customer Report
```

Each agent receives context from previous tasks and builds on the results generated earlier in the process.

## Technologies

* Python 3.12
* CrewAI
* Gemini API
* python-dotenv
* GitHub
* PowerShell

## LLM Integration

The system connects to Gemini through an API key stored in a local `.env` file.

The key is loaded during runtime and is not included in the GitHub repository.

## Execution Process

1. Load environment variables.
2. Connect to Gemini API.
3. Create four agents.
4. Create four tasks.
5. Link task contexts.
6. Create Crew.
7. Execute Crew using `Process.sequential`.
8. Generate final output.

## Validation Plan

The project will be considered successful if:

* All agents are created successfully.
* Tasks are connected correctly.
* Context passes between tasks.
* CrewAI executes in sequential mode.
* Final output is generated.
* Repository contains all required documentation files.

## Deliverables

* README.md
* PRD.md
* PLAN.md
* TODO.md
* requirements.txt
* src/main.py
* GitHub repository
