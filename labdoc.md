# AI Multi-Agent Incident Response System

## Introduction

The AI Multi-Agent Incident Response System is an intelligent incident analysis platform developed using Python, Streamlit, CrewAI, and OpenRouter API integration.

The system is designed to simulate how multiple AI agents collaboratively analyze technical incidents, classify severity levels, recommend troubleshooting steps, and generate structured incident reports automatically.

This project demonstrates the practical implementation of Agentic AI systems where multiple specialized agents work together to solve real-world technical problems.

---

# Objective

The primary objectives of this project are:

* To understand Multi-Agent AI systems
* To implement CrewAI agents for task collaboration
* To analyze technical incidents automatically
* To classify incident severity levels
* To generate structured incident reports
* To build an interactive frontend using Streamlit
* To integrate external LLM APIs using OpenRouter
* To understand agent-based workflows and orchestration

---

# Technologies Used

* Python
* Streamlit
* CrewAI
* OpenRouter API
* dotenv
* LangChain
* LiteLLM

---

# Project Workflow

1. User enters a technical incident in the Streamlit interface.
2. Incident Analyzer Agent studies the issue.
3. Severity Classifier Agent determines risk level.
4. Resolution Specialist Agent suggests troubleshooting steps.
5. Report Generator Agent prepares the final structured report.
6. The generated report is displayed on the dashboard.
7. User can download the incident report.

---

# Installation Steps

## Step 1: Create Project Folder

```bash
mkdir Assignment_2
cd Assignment_2
```

---

## Step 2: Create Virtual Environment

```bash
python -m venv venv
```

Activate virtual environment:

### Windows

```bash
venv\Scripts\activate
```

---

## Step 3: Install Dependencies

```bash
pip install streamlit crewai python-dotenv openai langchain litellm
```

---

# Project Structure

```text
Assignment_2/
│
├── screenshots/
├── .env
├── app.py
├── crew_setup.py
├── requirements.txt
├── README.md
├── lab_doc.md
└── demo_video.mp4
```

---

# Environment Variable Setup

Create a `.env` file and add:

```env
OPENROUTER_API_KEY=your_api_key_here
```

---

# Multi-Agent Architecture

The system uses four specialized AI agents.

## 1. Incident Analyzer Agent

Responsibilities:

* Understand the technical issue
* Identify possible root causes
* Extract incident information

---

## 2. Severity Classifier Agent

Responsibilities:

* Analyze impact level
* Determine severity category
* Prioritize the issue

Severity Levels:

* Low
* Medium
* High
* Critical

---

## 3. Resolution Specialist Agent

Responsibilities:

* Suggest troubleshooting steps
* Recommend fixes
* Provide recovery workflow

---

## 4. Report Generator Agent

Responsibilities:

* Combine all agent outputs
* Generate structured technical report
* Format response professionally

---

# Conceptual Explanation

The project follows the concept of Agentic AI systems where multiple AI agents collaborate to complete a complex workflow.

Instead of using a single AI model for all tasks, responsibilities are divided among multiple agents.

Each agent specializes in a specific role:

* Analysis
* Classification
* Resolution
* Reporting

CrewAI is used to orchestrate communication between agents and execute tasks sequentially.

The Streamlit frontend provides an interactive user interface for entering incidents and viewing generated reports.

OpenRouter API acts as the LLM provider for agent reasoning and response generation.

---

# Running the Application

Run the Streamlit application using:

```bash
streamlit run app.py
```

If the application starts successfully, terminal will display:

```text
Local URL: http://localhost:8501
```

---

# Sample Incident Input

```text
Server returns 500 error after deployment and users cannot access dashboard.
```

---

# Sample Generated Output

```text
Incident Report:
Server Returns 500 Error After Deployment

Severity:
High

Possible Causes:
- Server misconfiguration
- Dependency issues
- Database connection failure

Recommended Resolution:
- Check deployment logs
- Verify environment variables
- Restart backend services
- Validate database connectivity
```

---

# User Interface Features

The frontend interface includes:

* Modern dashboard layout
* Multi-agent system overview
* Incident input area
* Report generation workflow
* Download report functionality
* Responsive UI design

---

# Error Handling

The system includes error handling for:

## Invalid API Key

Reason:
Incorrect OpenRouter API key.

Solution:

* Verify `.env` configuration
* Restart application

---

## Model Not Found Error

Reason:
Incorrect OpenRouter model name.

Solution:

* Use valid supported model
* Verify API configuration

---

## API Rate Limits

Reason:
Free API usage exceeded.

Solution:

* Retry after some time
* Use alternate API model

---

# Visual Checkpoints

### Screenshot 1

[SCREENSHOT: Project folder structure in VS Code]

### Screenshot 2

[SCREENSHOT: Streamlit dashboard homepage]

### Screenshot 3

[SCREENSHOT: Incident entered in input box]

### Screenshot 4

[SCREENSHOT: Generated incident report]

### Screenshot 5

[SCREENSHOT: Download report functionality]

---

# Verification Steps

1. Start the Streamlit application.
2. Open browser using localhost URL.
3. Enter technical incident.
4. Click Analyze Incident.
5. Wait for AI agents to process request.
6. Verify generated report.
7. Download generated report.

---

# Advantages of the System

* Faster incident analysis
* Automated technical reporting
* Agent-based task specialization
* Improved troubleshooting workflow
* Structured AI collaboration
* Easy-to-use dashboard interface

---

# Challenges Faced

* OpenRouter model compatibility issues
* CrewAI configuration setup
* Streamlit UI alignment
* API response formatting
* Error handling for failed requests

---

# Future Scope

Possible future improvements include:

* Real-time monitoring integration
* Database connectivity
* Incident history tracking
* User authentication system
* PDF report generation
* Cloud deployment
* Advanced AI analytics
* Live server log analysis

---

# Conclusion

This assignment helped in understanding Multi-Agent AI systems, CrewAI orchestration, Streamlit frontend development, API integration, and automated incident response workflows.

The project successfully demonstrates how multiple AI agents can collaborate together to analyze technical incidents, classify severity levels, recommend solutions, and generate structured reports automatically.

The system provides a practical implementation of Agentic AI concepts for real-world technical support and incident management scenarios.
