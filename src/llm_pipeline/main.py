import sys
import logging
from .config import PipelineConfig
from .pipeline import PromptRefinerPipeline

def main():
    """
    CLI entry point for the LLM Pipeline.
    Reads user input from stdin and prints the response.
    """
    # Configure logging to file or stderr to avoid polluting stdout output
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        stream=sys.stderr
    )
    logger = logging.getLogger("main")

    try:
        # Load configuration
        config = PipelineConfig.default()
        
        # Initialize pipeline
        pipeline = PromptRefinerPipeline(config)

        logger.info("LLM Pipeline initialized. Waiting for input (Ctrl+D to finish)...")
        
        # Read input from stdin
        user_input = sys.stdin.read().strip()
        
        if not user_input:
            print("Error: No input provided.", file=sys.stderr)
            sys.exit(1)

        logger.info("Processing user input...")
        
        # Run pipeline
        response = pipeline.run(user_input)
        
        # Print result to stdout
        print(response)
        
    except KeyboardInterrupt:
        logger.info("Execution interrupted by user.")
        sys.exit(130)
    except Exception as e:
        logger.exception("Unhandled exception in main execution:")
        sys.exit(1)

if __name__ == "__main__":
    main()
