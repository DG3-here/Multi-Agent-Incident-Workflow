from crewai import Task
from agents import (
    incident_analyzer,
    severity_classifier,
    resolution_agent,
    report_generator
)

def create_tasks(user_issue):

    analyze_task = Task(
        description=f"Analyze this issue: {user_issue}",
        expected_output="Issue category and technical analysis.",
        agent=incident_analyzer
    )

    severity_task = Task(
        description=f"Classify severity for this issue: {user_issue}",
        expected_output="Severity level with reasoning.",
        agent=severity_classifier
    )

    resolution_task = Task(
        description=f"Suggest fixes for this issue: {user_issue}",
        expected_output="Step-by-step troubleshooting solution.",
        agent=resolution_agent
    )

    report_task = Task(
        description=f"Generate final incident report for: {user_issue}",
        expected_output="Structured incident report.",
        agent=report_generator
    )

    return [
        analyze_task,
        severity_task,
        resolution_task,
        report_task
    ]