import os
from dataclasses import dataclass, field
from typing import List, Optional

@dataclass
class PipelineConfig:
    """Configuration for the LLM Pipeline."""
    optimizer_model_name: str
    responder_model_name: str
    enable_optimization: bool
    min_length_for_optimization: int
    simple_query_keywords: List[str]
    user_preferences: str
    timeout_seconds: int
    retry_attempts: int
    
    # API Keys can be loaded here or handled by the client implementation
    openai_api_key: Optional[str] = field(default=None, repr=False)

    @classmethod
    def default(cls) -> 'PipelineConfig':
        """Creates a configuration with sensible defaults and env var loading."""
        return cls(
            optimizer_model_name=os.environ.get("OPTIMIZER_MODEL", "gpt-3.5-turbo"),
            responder_model_name=os.environ.get("RESPONDER_MODEL", "gpt-4"),
            enable_optimization=os.environ.get("ENABLE_OPTIMIZATION", "true").lower() == "true",
            min_length_for_optimization=int(os.environ.get("MIN_LENGTH_OPT", "10")),
            simple_query_keywords=[
                "what is", "define", "who is", "when", "simple", "explain briefly"
            ],
            user_preferences=os.environ.get("USER_PREFERENCES", ""),
            timeout_seconds=int(os.environ.get("LLM_TIMEOUT", "30")),
            retry_attempts=int(os.environ.get("LLM_RETRIES", "3")),
            openai_api_key=os.environ.get("OPENAI_API_KEY")
        )
