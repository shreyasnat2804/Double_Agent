import time
import logging
from typing import Optional

from .config import PipelineConfig
from .router import QueryRouter
from .optimizer import PromptOptimizer
from .responder import Responder
from .logging_utils import InteractionLogger

# Configure internal logging for the pipeline execution flow (stdout)
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class PromptRefinerPipeline:
    """Orchestrates the 2-layer LLM pipeline."""

    def __init__(self, config: PipelineConfig):
        self.config = config
        self.router = QueryRouter(config)
        self.optimizer = PromptOptimizer(config)
        self.responder = Responder(config)
        self.interaction_logger = InteractionLogger()

    def run(self, user_message: str) -> str:
        """
        Runs the pipeline for a given user message.

        Args:
            user_message: The user's input string.

        Returns:
            The final response string.
        """
        used_optimization = False
        optimized_prompt: Optional[str] = None
        final_response: Optional[str] = None
        error_msg: Optional[str] = None

        try:
            # 1. Router Decision
            if self.router.should_optimize(user_message):
                logger.info("Optimization recommended.")
                used_optimization = True
                
                # 2. Optimizer Step (with retry)
                optimized_prompt = self._attempt_optimization(user_message)
                
                if optimized_prompt:
                    logger.info("Optimization successful.")
                    prompt_to_use = optimized_prompt
                else:
                    logger.warning("Optimization failed or timed out. Falling back to original message.")
                    prompt_to_use = user_message
                    # We mark used_optimization as True because we tried, but prompt is None
            else:
                logger.info("Optimization skipped (router decision).")
                prompt_to_use = user_message

            # 3. Responder Step
            final_response = self.responder.respond(prompt_to_use)

        except Exception as e:
            error_msg = str(e)
            logger.error(f"Pipeline error: {e}")
            final_response = "I'm sorry, but an error occurred while processing your request."

        # 4. Logging
        self.interaction_logger.log_interaction(
            user_message=user_message,
            used_optimization=used_optimization,
            optimized_prompt=optimized_prompt,
            final_response=final_response,
            error=error_msg
        )

        return final_response or ""

    def _attempt_optimization(self, user_message: str) -> Optional[str]:
        """
        Attempts to run the optimizer with retries and timeout handling.
        """
        for attempt in range(1, self.config.retry_attempts + 1):
            try:
                logger.info(f"Optimizer attempt {attempt}/{self.config.retry_attempts}")
                # Note: Actual timeout logic for the API call would typically be inside call_llm 
                # or handled via a library like `tenacity`. 
                # Here we simulate the structure as requested.
                return self.optimizer.optimize(user_message)
            except Exception as e:
                logger.warning(f"Optimizer attempt {attempt} failed: {e}")
                if attempt < self.config.retry_attempts:
                    time.sleep(1) # Simple backoff
                else:
                    logger.error("All optimizer attempts failed.")
        
        return None
