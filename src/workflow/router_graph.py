"""Router workflow graph construction."""

from langgraph.graph import END, START, StateGraph

from src.agents.factory import create_all_agents
from src.models.state import RouterState
from src.nodes.classifier import classify_query, route_to_agents
from src.nodes.query_nodes import query_github, query_notion, query_slack, set_agents
from src.nodes.synthesizer import synthesize_results


def build_workflow(model_name: str = None):
    """Build and compile the router workflow graph.
    
    Args:
        model_name: The name of the model to use for agents (defaults to AGENT_MODEL from env)
        
    Returns:
        Compiled workflow graph ready for invocation
    """
    # Create all agents
    agents = create_all_agents(model_name)
    
    # Inject agents into query nodes
    set_agents(agents)
    
    # Build the graph
    workflow = (
        StateGraph(RouterState)
        .add_node("classify", classify_query)
        .add_node("github", query_github)
        .add_node("notion", query_notion)
        .add_node("slack", query_slack)
        .add_node("synthesize", synthesize_results)
        .add_edge(START, "classify")
        .add_conditional_edges("classify", route_to_agents, ["github", "notion", "slack"])
        .add_edge("github", "synthesize")
        .add_edge("notion", "synthesize")
        .add_edge("slack", "synthesize")
        .add_edge("synthesize", END)
        .compile()
    )
    
    return workflow
