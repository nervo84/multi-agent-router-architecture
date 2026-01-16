"""Query nodes for invoking specialized agents."""

from src.models.state import AgentInput


# Agent instances will be injected by the workflow builder
_agents = {}


def set_agents(agents: dict):
    """Set the agent instances to use in query nodes.
    
    Args:
        agents: Dictionary of agent instances
    """
    global _agents
    _agents = agents


def query_github(state: AgentInput) -> dict:
    """Query the GitHub agent.
    
    Args:
        state: Input state containing the query
        
    Returns:
        Dictionary with results list
    """
    result = _agents["github"].invoke({
        "messages": [{"role": "user", "content": state["query"]}]
    })
    return {"results": [{"source": "github", "result": result["messages"][-1].content}]}


def query_notion(state: AgentInput) -> dict:
    """Query the Notion agent.
    
    Args:
        state: Input state containing the query
        
    Returns:
        Dictionary with results list
    """
    result = _agents["notion"].invoke({
        "messages": [{"role": "user", "content": state["query"]}]
    })
    return {"results": [{"source": "notion", "result": result["messages"][-1].content}]}


def query_slack(state: AgentInput) -> dict:
    """Query the Slack agent.
    
    Args:
        state: Input state containing the query
        
    Returns:
        Dictionary with results list
    """
    result = _agents["slack"].invoke({
        "messages": [{"role": "user", "content": state["query"]}]
    })
    return {"results": [{"source": "slack", "result": result["messages"][-1].content}]}
