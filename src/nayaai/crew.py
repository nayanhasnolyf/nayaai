from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
# If you want to run a snippet of code before or after the crew starts,
# you can use the @before_kickoff and @after_kickoff decorators
# https://docs.crewai.com/concepts/crews#example-crew-class-with-decorators

@CrewBase
class Nayaai():
    """Nayaai crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    # Learn more about YAML configuration files here:
    # Agents: https://docs.crewai.com/concepts/agents#yaml-configuration-recommended
    # Tasks: https://docs.crewai.com/concepts/tasks#yaml-configuration-recommended
    
    # If you would like to add tools to your agents, you can learn more about it here:
    # https://docs.crewai.com/concepts/agents#agent-tools
    @agent
    def aarya(self) -> Agent:
        return Agent(
            config=self.agents_config['aarya'], # type: ignore[index]
            verbose=True
        )

    @agent
    def lex(self) -> Agent:
        return Agent(
            config=self.agents_config['lex'], # type: ignore[index]
            verbose=True
        )
    
    @agent
    def samvid(self) -> Agent:
        return Agent(
            config=self.agents_config['samvid'], # type: ignore[index]
            verbose=True
        )


    @agent
    def pragya(self) -> Agent:
        return Agent(
            config=self.agents_config['pragya'], # type: ignore[index]
            verbose=True
        )
    
    @agent
    def nyaya(self) -> Agent:
        return Agent(
            config=self.agents_config['nyaya'], # type: ignore[index]
            verbose=True
        )

    @agent
    def justina(self) -> Agent:
        return Agent(
            config=self.agents_config['justina'], # type: ignore[index]
            verbose=True
        )



    # To learn more about structured task outputs,
    # task dependencies, and task callbacks, check out the documentation:
    # https://docs.crewai.com/concepts/tasks#overview-of-a-task
    @task
    def fact_finding_task(self) -> Task:
        return Task(
            config=self.tasks_config['fact_finding_task'], # type: ignore[index]
            output_file='aarya.md'
        )

    @task
    def legal_research_and_retrieval(self) -> Task:
        return Task(
            config=self.tasks_config['legal_research_and_retrieval'], # type: ignore[index]
            output_file='lex.md'
        )


    @task
    def interest_and_motivation_analysis(self) -> Task:
        return Task(
            config=self.tasks_config['interest_and_motivation_analysis'], # type: ignore[index]
            output_file='samvid.md'
        )




    @task
    def settlement_option_generation(self) -> Task:
        return Task(
            config=self.tasks_config['settlement_option_generation'], # type: ignore[index]
            output_file='pragya.md'
        )



    @task
    def fairness_and_feasibility_evaluation(self) -> Task:
        return Task(
            config=self.tasks_config['fairness_and_feasibility_evaluation'], # type: ignore[index]
            output_file='nyaya.md'
        )
    @task
    def final_report_presentation(self) -> Task:
        return Task(
            config=self.tasks_config['final_report_presentation'], # type: ignore[index]
            output_file='justina_final_report.md'
        )

    @crew
    def crew(self) -> Crew:
        """Creates the Nayaai crew"""
        # To learn how to add knowledge sources to your crew, check out the documentation:
        # https://docs.crewai.com/concepts/knowledge#what-is-knowledge

        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
            # process=Process.hierarchical, # In case you wanna use that instead https://docs.crewai.com/how-to/Hierarchical/
        )
