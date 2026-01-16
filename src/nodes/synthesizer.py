"""Synthesizer node for combining results from multiple agents."""

from langchain.chat_models import init_chat_model

from src.config.settings import MODEL_KWARGS, ROUTER_MODEL, SYNTHESIS_PROMPT_TEMPLATE
from src.models.state import RouterState


# Initialize synthesis LLM
_synthesis_llm = None


def get_synthesis_llm():
    """Get or create the synthesis LLM instance."""
    global _synthesis_llm
    if _synthesis_llm is None:
        _synthesis_llm = init_chat_model(ROUTER_MODEL, **MODEL_KWARGS)
    return _synthesis_llm


def synthesize_results(state: RouterState) -> dict:
    """Combine results from all agents into a coherent answer.
    
    Args:
        state: Current router state with results from all agents
        
    Returns:
        Dictionary with final_answer
    """
    if not state["results"]:
        return {"final_answer": "No results found from any knowledge source."}

    formatted = [
        f"**From {r['source'].title()}:**\n{r['result']}"
        for r in state["results"]
    ]

    synthesis_llm = get_synthesis_llm()
    synthesis_response = synthesis_llm.invoke([
        {
            "role": "system",
            "content": SYNTHESIS_PROMPT_TEMPLATE.format(query=state["query"])
        },
        {"role": "user", "content": "\n\n".join(formatted)}
    ])

    return {"final_answer": synthesis_response.content}
