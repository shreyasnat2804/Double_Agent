from typing import List
from .config import PipelineConfig

class QueryRouter:
    """Decides whether a user query requires optimization."""

    def __init__(self, config: PipelineConfig):
        self.config = config

    def should_optimize(self, user_message: str) -> bool:
        """
        Determines if the message should be optimized.

        Args:
            user_message: The raw message from the user.

        Returns:
            True if optimization is recommended, False otherwise.
        """
        if not self.config.enable_optimization:
            return False

        # Check for short length
        if len(user_message.strip()) < self.config.min_length_for_optimization:
            return False

        # Check for simple query keywords
        message_lower = user_message.lower()
        for keyword in self.config.simple_query_keywords:
            if keyword in message_lower:
                return False

        return True
