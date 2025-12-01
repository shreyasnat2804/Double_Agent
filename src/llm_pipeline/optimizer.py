from .config import PipelineConfig
from .llm_client import call_llm

class PromptOptimizer:
    """Rewrites user messages into ideal prompts using an LLM."""

    def __init__(self, config: PipelineConfig):
        self.config = config

    def optimize(self, user_message: str) -> str:
        """
        Optimizes the user message.

        Args:
            user_message: The raw user input.

        Returns:
            The optimized prompt string.
        """
        system_instructions = (
            "You are an expert Prompt Engineer. Your goal is to rewrite the user's raw message "
            "into an ideal, high-quality prompt for a large language model. "
            "Follow these rules:\n"
            "1. Normalize the request and fix any ambiguity.\n"
            "2. Infer reasonable constraints if missing.\n"
            "3. Inject explicit output formatting instructions when useful.\n"
            "4. Detect the task type (coding, math, explanation) and adapt instructions accordingly.\n"
            "5. Return ONLY the rewritten prompt text. Do not add any conversational filler or explanations."
        )

        if self.config.user_preferences:
            system_instructions += f"\nUser Preferences: {self.config.user_preferences}"

        messages = [
            {"role": "system", "content": system_instructions},
            {"role": "user", "content": f"Raw Message: {user_message}"}
        ]

        # Call the optimizer model
        optimized_prompt = call_llm(self.config.optimizer_model_name, messages)
        return optimized_prompt.strip()
