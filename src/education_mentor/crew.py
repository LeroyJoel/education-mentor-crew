from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List

# EducationMentor crew definition
@CrewBase
class EducationMentor():
    """EducationMentor crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    # Agents and Tasks configuration
    @agent
    def education_mentor(self) -> Agent:
        return Agent(
            config=self.agents_config['education_mentor'], # type: ignore[index]
            verbose=True
        )

    @agent
    def scholarship_finder(self) -> Agent:
        return Agent(
            config=self.agents_config['scholarship_finder'], # type: ignore[index]
            verbose=True
        )
    
    @agent
    def education_aggregator(self) -> Agent:
        return Agent(
            config=self.agents_config['education_aggregator'], # type: ignore[index]
            verbose=True
        )

     
    @task
    def education_mentor_task(self) -> Task:
        return Task(
            config=self.tasks_config['education_mentor_task'], # type: ignore[index]
        )
    
    @task
    def scholarship_finder_task(self) -> Task:
        return Task(
            config=self.tasks_config['scholarship_finder_task'], # type: ignore[index]
        )

    @task
    def education_aggregator_task(self) -> Task:
        return Task(
            config=self.tasks_config['education_aggregator_task'], # type: ignore[index]
            output_file='report.md'
        )

    @crew
    def crew(self) -> Crew:
        """Creates the EducationMentor crew"""
 
        return Crew(
            agents=self.agents,  
            tasks=self.tasks,  
            process=Process.sequential,
            verbose=True,
    
        )
