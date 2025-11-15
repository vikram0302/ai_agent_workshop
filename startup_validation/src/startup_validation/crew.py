from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from crewai_tools import SerperDevTool
from typing import List
from crewai import LLM
import os
from dotenv import load_dotenv
load_dotenv()
# If you want to run a snippet of code before or after the crew starts,
# you can use the @before_kickoff and @after_kickoff decorators
# https://docs.crewai.com/concepts/crews#example-crew-class-with-decorators
print(f"API_KEY: {os.getenv("OPEN_ROUTER_API_KEY")}")
llm = LLM(
    api_key = os.getenv("OPEN_ROUTER_API_KEY"),
    model = os.getenv("MODEL"),
    base_url=os.getenv("BASE_URL")
)
@CrewBase
class StartupValidation():
    """StartupValidation crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    @agent
    def competitor_researcher(self) -> Agent:
        return Agent(
            config=self.agents_config['competitor_researcher'],  # type: ignore[index]
            llm= llm,
            verbose=True
        )

    @agent
    def risk_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config['risk_analyst'],  # type: ignore[index]
            llm=llm,
            verbose=True
        )

    @agent
    def feasibility_checker(self) -> Agent:
        return Agent(
            config=self.agents_config['feasibility_checker'],  # type: ignore[index]
            llm=llm,
            verbose=True
        )

    @agent
    def business_strategist(self) -> Agent:
        return Agent(
            config=self.agents_config['business_strategist'],  # type: ignore[index]
            llm=llm,
            verbose=True
        )

    @task
    def competitor_research_task(self) -> Task:
        return Task(
            config=self.tasks_config['competitor_research_task'],  # type: ignore[index]
            llm=llm,
            tools=[SerperDevTool()]
        )

    @task
    def risk_analysis_task(self) -> Task:
        return Task(
            config=self.tasks_config['risk_analysis_task'],  # type: ignore[index]
            llm=llm,
        )

    @task
    def feasibility_validation_task(self) -> Task:
        return Task(
            config=self.tasks_config['feasibility_validation_task'],  # type: ignore[index]
            llm=llm,
        )

    @task
    def business_strategy_task(self) -> Task:
        return Task(
            config=self.tasks_config['business_strategy_task'],  # type: ignore[index]
            llm=llm,
            output_file="strategic_report.md"
        )

    @crew
    def crew(self) -> Crew:
        """Creates the StartupValidation crew"""
        return Crew(
            agents=self.agents,  # Automatically created by the @agent decorator
            tasks=self.tasks,    # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
        )
