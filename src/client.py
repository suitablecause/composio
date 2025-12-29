from composio import Composio
from composio_openai_agents import OpenAIAgentsProvider

from .config import getEnvVariable

def get_client(provider=None) -> Composio:
    """
    Create a Composio client.

    If no provider is passed, OpenAIAgentsProvider is used by default.
    """
    if provider is None:
        return Composio(
            api_key=getEnvVariable("COMPOSIO_API_KEY"),
        )
    else:
        return Composio(
            api_key=getEnvVariable("COMPOSIO_API_KEY"),
            provider=provider,
        )