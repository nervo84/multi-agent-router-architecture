"""Classifier node for routing queries to appropriate agents."""

from langchain.chat_models import init_chat_model
from langgraph.types import Send

from src.config.settings import CLASSIFIER_PROMPT, MODEL_KWARGS, ROUTER_MODEL
from src.models.state import ClassificationResult, RouterState


# Initialize router LLM
_router_llm = None


def get_router_llm():
    """Get or create the router LLM instance."""
    global _router_llm
    if _router_llm is None:
        _router_llm = init_chat_model(ROUTER_MODEL, **MODEL_KWARGS)
    return _router_llm


def classify_query(state: RouterState) -> dict:
    """Classify query and determine which agents to invoke.
    
    Args:
        state: Current router state containing the query
        
    Returns:
        Dictionary with classifications list
    """
    router_llm = get_router_llm()
    structured_llm = router_llm.with_structured_output(ClassificationResult)

    result = structured_llm.invoke([
        {"role": "system", "content": CLASSIFIER_PROMPT},
        {"role": "user", "content": state["query"]}
    ])

    return {"classifications": result.classifications}


def route_to_agents(state: RouterState) -> list[Send]:
    """Fan out to agents based on classifications.
    
    Args:
        state: Current router state with classifications
        
    Returns:
        List of Send objects for parallel agent invocation
    """
    return [
        Send(c["source"], {"query": c["query"]})
        for c in state["classifications"]
    ]
