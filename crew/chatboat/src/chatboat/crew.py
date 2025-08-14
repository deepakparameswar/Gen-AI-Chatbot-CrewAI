from crewai import Agent, Crew, Process, Task, LLM
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
from crewai.memory import LongTermMemory, ShortTermMemory, EntityMemory
from crewai.memory.storage.ltm_sqlite_storage import LTMSQLiteStorage
from chatboat.tools.task_writer_tool import TaskWriterTool
from langchain_community.embeddings import OllamaEmbeddings
from crewai.memory.storage.rag_storage import RAGStorage
from crewai.memory.external.external_memory import ExternalMemory
from pydantic import BaseModel, Field

import os

new_categories = []

os.environ["MEM0_API_KEY"] = "m0-SUw03XaqTfsnuhyNTSVFKp1mDXP8gvT7CoYWW7gg"
os.environ["CREWAI_TELEMETRY"] = "False"

# llm = LLM( model="ollama/llama3.2",base_url="http://localhost:11434" )
llm = LLM(
    model="huggingface/openai/gpt-oss-120b"
)
ollama_embeddings = OllamaEmbeddings(model="nomic-embed-text")

external_memory = ExternalMemory(
    embedder_config={
        "provider": "mem0",
        "config": {
            "user_id": "dpk4",
            "custom_categories": new_categories
        }
    }
)

# class TaskModel(BaseModel):
#     """ A company that is in the news and attracting attention """
#     policyNumber: str = Field(description="The policy number of the user.")
#     description: str = Field(description="Description of the the user problem.")

@CrewBase
class Chatboat():
    """Chatboat crew"""

    agents_config = 'config/agents.yaml'
    tasks_config = 'config/tasks.yaml'


    @agent
    def chat_assistant(self) -> Agent:
        return Agent(
            config=self.agents_config['chat_assistant'],
            llm=llm,
            verbose=True,
            memory=external_memory,
            max_iter=1
        )

    @agent
    def issue_analyser(self) -> Agent:
        return Agent(
            config=self.agents_config['issue_analyser'],
            llm=llm,
            verbose=True,
            memory=external_memory,
            max_iter=1
        )
    
    @agent
    def task_desk(self) -> Agent:
        return Agent(
            config=self.agents_config['task_desk'],
            llm=llm,
            tools=[TaskWriterTool()],
            verbose=True,
            memory=external_memory,
            max_iter=2
        )
        
    @agent
    def manager(self) -> Agent:
        return Agent(
            config=self.agents_config['manager'],
            llm=llm,
            allow_delegation=True,
            max_iter=1
        )

    
    @task
    def collect_user_query(self) -> Task:
        return Task(
            config=self.tasks_config['collect_user_query']
        )
    
    @task
    def analyse_issue(self) -> Task:
        return Task(
            config=self.tasks_config['analyse_issue'],
            # output_pydantic=TaskModel
        )

    @task
    def decide_and_reply(self) -> Task:
        return Task(
            config=self.tasks_config['decide_and_reply'],
            # output_pydantic=TaskModel
        )

    @task
    def create_task(self) -> Task:
        return Task(
            config=self.tasks_config['create_task']
        )

    @task
    def reply_to_user(self) -> Task:
        return Task(
            config=self.tasks_config['reply_to_user']
        )
    
    @crew
    def crew(self) -> Crew:
        """Creates the Chatboat crew"""

        # manager = Agent(
        #     config=self.agents_config['manager'],
        #     llm=llm,
        #     allow_delegation=True,
        #     max_iter=1
        # )

        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            # process=Process.hierarchical,
            verbose=True,
            # manager_agent=manager,
            external_memory=external_memory,
            # memory=True,
            # embedder={
            #     "provider": "ollama",
            #     "config": {
            #         "model": "mxbai-embed-large",
            #         "url": "http://10.23.50.101:11434/api/embeddings",
            #     }
            #  }
            # Long-term memory for persistent storage across sessions
            # long_term_memory = LongTermMemory(
            #     storage=LTMSQLiteStorage(
            #         db_path="./memory/long_term_memory_storage.db"
            #     )
            # ),
            # short_term_memory = ShortTermMemory(
            #     storage = RAGStorage(
            #         embedder_config={
            #             "provider": "ollama",
            #             "config": {
            #                 "model": "mxbai-embed-large",
            #                 "url": "http://10.23.50.101:11434/api/embeddings",
            #             }
            #         },
            #         type="short_term",
            #         path="./memory/"
            #     )
            # )
        )
