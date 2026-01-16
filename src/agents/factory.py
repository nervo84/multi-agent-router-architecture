"""Agent factory for creating specialized agents."""

from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langgraph.checkpoint.memory import InMemorySaver

from src.config.settings import AGENT_MODEL, AGENT_PROMPTS, MODEL_KWARGS
from src.tools import (
    get_page,
    get_thread,
    search_code,
    search_issues,
    search_notion,
    search_prs,
    search_slack,
)


class AgentFactory:
    """Factory class for creating and managing agents."""

    def __init__(self, model_name: str = None):
        """Initialize the factory with a language model.
        
        Args:
            model_name: The name of the model to use for agents (defaults to AGENT_MODEL from env)
        """
        self.model = init_chat_model(model_name or AGENT_MODEL, **MODEL_KWARGS)
        self._agents = {}

    def get_github_agent(self):
        """Create or retrieve the GitHub agent."""
        if "github" not in self._agents:
            self._agents["github"] = create_agent(
                self.model,
                tools=[search_code, search_issues, search_prs],
                system_prompt=AGENT_PROMPTS["github"],
            )
        return self._agents["github"]

    def get_notion_agent(self):
        """Create or retrieve the Notion agent."""
        if "notion" not in self._agents:
            self._agents["notion"] = create_agent(
                self.model,
                tools=[search_notion, get_page],
                system_prompt=AGENT_PROMPTS["notion"],
            )
        return self._agents["notion"]

    def get_slack_agent(self):
        """Create or retrieve the Slack agent."""
        if "slack" not in self._agents:
            self._agents["slack"] = create_agent(
                self.model,
                tools=[search_slack, get_thread],
                system_prompt=AGENT_PROMPTS["slack"],
            )
        return self._agents["slack"]

    def get_conversational_agent(self, search_kb_tool):
        """Create or retrieve the conversational agent.
        
        Args:
            search_kb_tool: The search_knowledge_base tool to use
        """
        if "conversational" not in self._agents:
            self._agents["conversational"] = create_agent(
                self.model,
                tools=[search_kb_tool],
                system_prompt=AGENT_PROMPTS["conversational"],
                checkpointer=InMemorySaver(),
            )
        return self._agents["conversational"]


def create_all_agents(model_name: str = None):
    """Create all specialized agents.
    
    Args:
        model_name: The name of the model to use for agents (defaults to AGENT_MODEL from env)
        
    Returns:
        Dictionary containing all agents
    """
    factory = AgentFactory(model_name)
    
    return {
        "github": factory.get_github_agent(),
        "notion": factory.get_notion_agent(),
        "slack": factory.get_slack_agent(),
        "factory": factory,  # Keep factory for conversational agent
    }
