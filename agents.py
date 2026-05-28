from crewai import Agent, LLM
from dotenv import load_dotenv
import os

load_dotenv()

llm = LLM(
    model=os.getenv("OPENAI_MODEL_NAME"),
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url=os.getenv("OPENAI_API_BASE")
)

incident_analyzer = Agent(
    role="Incident Analyzer",
    goal="Analyze technical incidents and identify issue categories.",
    backstory="Expert in identifying server, deployment, and API-related issues.",
    llm=llm,
    verbose=True
)

severity_classifier = Agent(
    role="Severity Classifier",
    goal="Classify issue severity levels.",
    backstory="Expert in incident prioritization and risk assessment.",
    llm=llm,
    verbose=True
)

resolution_agent = Agent(
    role="Resolution Specialist",
    goal="Suggest troubleshooting and resolution steps.",
    backstory="Experienced support engineer skilled in debugging production systems.",
    llm=llm,
    verbose=True
)

report_generator = Agent(
    role="Report Generator",
    goal="Generate structured incident reports.",
    backstory="Specialist in technical documentation and reporting.",
    llm=llm,
    verbose=True
)