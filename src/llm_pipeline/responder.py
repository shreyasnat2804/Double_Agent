from .config import PipelineConfig
from .llm_client import call_llm

class Responder:
    """Generates the final response using the responder LLM."""

    def __init__(self, config: PipelineConfig):
        self.config = config

    def respond(self, prompt: str) -> str:
        """
        Generates a response for the given prompt.

        Args:
            prompt: The optimized (or original) prompt.

        Returns:
            The final answer from the LLM.
        """
        system_instructions = (
            "You are a helpful and precise AI assistant. "
            "Follow the instructions in the user's prompt carefully."
        )

        messages = [
            {"role": "system", "content": system_instructions},
            {"role": "user", "content": prompt}
        ]

        return call_llm(self.config.responder_model_name, messages)
