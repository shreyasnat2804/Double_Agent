from typing import List, Dict

def call_llm(model_name: str, messages: List[Dict[str, str]]) -> str:
    """
    Placeholder client for calling an LLM.
    
    Args:
        model_name: The name of the model to use.
        messages: A list of message dictionaries (role, content).
        
    Returns:
        The string response from the LLM.
        
    Raises:
        NotImplementedError: Always, as this is a placeholder.
    """
    raise NotImplementedError(
        f"Backend API call not implemented for model {model_name}. "
        "User must implement the actual API client (e.g., OpenAI, Anthropic)."
    )
