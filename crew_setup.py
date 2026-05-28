from crewai import Crew
from agents import (
    incident_analyzer,
    severity_classifier,
    resolution_agent,
    report_generator
)

from tasks import create_tasks

def run_crew(user_issue):

    tasks = create_tasks(user_issue)

    crew = Crew(
        agents=[
            incident_analyzer,
            severity_classifier,
            resolution_agent,
            report_generator
        ],
        tasks=tasks,
        verbose=True
    )

    result = crew.kickoff()

    return result