# AI Multi-Agent Incident Response System

## Overview

The AI Multi-Agent Incident Response System is an intelligent incident analysis platform developed using Python, Streamlit, CrewAI, and OpenRouter API integration.

The system uses multiple AI agents to collaboratively analyze technical incidents, classify severity levels, recommend troubleshooting solutions, and generate structured incident reports automatically.

This project demonstrates the implementation of Agentic AI concepts using a multi-agent workflow architecture.

---

# Features

* Multi-Agent AI Workflow
* Automated Incident Analysis
* Severity Classification
* AI-Based Resolution Recommendations
* Structured Incident Report Generation
* Interactive Streamlit Dashboard
* Downloadable Incident Reports
* OpenRouter API Integration
* CrewAI Agent Orchestration

---

# Technologies Used

* Python
* Streamlit
* CrewAI
* OpenRouter API
* LangChain
* LiteLLM
* dotenv

---

# System Architecture

The system consists of four specialized AI agents:

## 1. Incident Analyzer Agent

Responsible for analyzing the technical incident and identifying possible root causes.

## 2. Severity Classifier Agent

Determines the severity level and impact of the incident.

## 3. Resolution Specialist Agent

Suggests troubleshooting steps and possible resolutions.

## 4. Report Generator Agent

Combines all outputs into a structured technical report.

---

# Project Workflow

1. User enters technical incident.
2. AI agents process the incident sequentially.
3. Incident is analyzed.
4. Severity level is classified.
5. Resolution steps are generated.
6. Final structured report is created.
7. User downloads the generated report.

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
└── lab_doc.md
```

---

# Installation

## Clone Repository

```bash
git clone <repository_url>
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Environment Variables

Create a `.env` file:

```env
OPENROUTER_API_KEY=your_api_key_here
```

---

# Running the Application

```bash
streamlit run app.py
```

Application will run on:

```text
http://localhost:8501
```

---

# Sample Incident

```text
Server returns 500 error after deployment and users cannot access dashboard.
```

---

# Output

The system generates:

* Incident Analysis
* Severity Classification
* Recommended Resolutions
* Structured Technical Report

---

# Challenges Faced

* OpenRouter model compatibility
* CrewAI configuration
* Multi-agent orchestration
* Streamlit UI alignment
* API response formatting

---

# Future Scope

* PDF report generation
* Database integration
* Real-time monitoring
* Cloud deployment
* Incident history tracking
* Advanced analytics
* Authentication system

---

# Conclusion

The project successfully demonstrates the implementation of a Multi-Agent AI system for automated incident analysis and reporting.

It provides practical understanding of CrewAI orchestration, Agentic AI workflows, API integration, and AI-powered technical support systems.

---
