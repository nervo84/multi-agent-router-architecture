"""Configuration settings and prompts."""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Model configuration from environment
AGENT_MODEL = os.getenv("AGENT_MODEL", "openai:gpt-4o")
ROUTER_MODEL = os.getenv("ROUTER_MODEL", "openai:gpt-4o-mini")

# LLM Generation Parameters
TEMPERATURE = float(os.getenv("TEMPERATURE", "0.7"))
TOP_P = float(os.getenv("TOP_P", "1.0"))
MAX_TOKENS = int(os.getenv("MAX_TOKENS")) if os.getenv("MAX_TOKENS") else None
FREQUENCY_PENALTY = float(os.getenv("FREQUENCY_PENALTY", "0.0"))
PRESENCE_PENALTY = float(os.getenv("PRESENCE_PENALTY", "0.0"))

# Model initialization parameters
MODEL_KWARGS = {
    "temperature": TEMPERATURE,
    "top_p": TOP_P,
    "frequency_penalty": FREQUENCY_PENALTY,
    "presence_penalty": PRESENCE_PENALTY,
}
if MAX_TOKENS:
    MODEL_KWARGS["max_tokens"] = MAX_TOKENS

# System prompts for each specialized agent
AGENT_PROMPTS = {
    "github": (
        "You are a GitHub expert. Answer questions about code, "
        "API references, and implementation details by searching "
        "repositories, issues, and pull requests."
    ),
    "notion": (
        "You are a Notion expert. Answer questions about internal "
        "processes, policies, and team documentation by searching "
        "the organization's Notion workspace."
    ),
    "slack": (
        "You are a Slack expert. Answer questions by searching "
        "relevant threads and discussions where team members have "
        "shared knowledge and solutions."
    ),
    "conversational": (
        "You are a helpful assistant that answers questions about our organization. "
        "Use the search_knowledge_base tool to find information across our code, "
        "documentation, and team discussions."
    ),
}

# Classifier prompt
CLASSIFIER_PROMPT = """Analyze this query and determine which knowledge bases to consult.
For each relevant source, generate a targeted sub-question optimized for that source.

Available sources:
- github: Code, API references, implementation details, issues, pull requests
- notion: Internal documentation, processes, policies, team wikis
- slack: Team discussions, informal knowledge sharing, recent conversations

Return ONLY the sources that are relevant to the query."""

# Synthesis prompt template
SYNTHESIS_PROMPT_TEMPLATE = """Synthesize these search results to answer the original question: "{query}"

- Combine information from multiple sources without redundancy
- Highlight the most relevant and actionable information
- Note any discrepancies between sources
- Keep the response concise and well-organized"""
