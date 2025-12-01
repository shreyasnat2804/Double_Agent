import json
import datetime
from typing import Optional, Any

class InteractionLogger:
    """Logs pipeline interactions to a JSONL file."""

    def __init__(self, log_file: str = "pipeline_logs.jsonl"):
        self.log_file = log_file

    def log_interaction(
        self,
        user_message: str,
        used_optimization: bool,
        optimized_prompt: Optional[str],
        final_response: Optional[str],
        error: Optional[str] = None
    ) -> None:
        """
        Appends a log entry to the JSONL file.

        Args:
            user_message: The original user message.
            used_optimization: Whether optimization was attempted/used.
            optimized_prompt: The optimized prompt (if any).
            final_response: The final answer from the responder.
            error: Error message if an exception occurred.
        """
        entry = {
            "timestamp": datetime.datetime.now().isoformat(),
            "user_message": user_message,
            "used_optimization": used_optimization,
            "optimized_prompt": optimized_prompt,
            "final_response": final_response,
            "error": error
        }

        try:
            with open(self.log_file, "a", encoding="utf-8") as f:
                f.write(json.dumps(entry) + "\n")
        except IOError as e:
            print(f"Failed to write to log file: {e}")
