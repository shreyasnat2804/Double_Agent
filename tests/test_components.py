import unittest
from unittest.mock import patch, MagicMock
import json
import os
import tempfile

from llm_pipeline.config import PipelineConfig
from llm_pipeline.router import QueryRouter
from llm_pipeline.optimizer import PromptOptimizer
from llm_pipeline.pipeline import PromptRefinerPipeline
from llm_pipeline.logging_utils import InteractionLogger

class TestComponents(unittest.TestCase):
    def setUp(self):
        self.config = PipelineConfig.default()
        self.config.enable_optimization = True
        self.config.min_length_for_optimization = 10
        self.config.simple_query_keywords = ["simple", "what is"]

    def test_router_should_optimize(self):
        router = QueryRouter(self.config)
        
        # Short message -> False
        self.assertFalse(router.should_optimize("hi"))
        
        # Keyword match -> False
        self.assertFalse(router.should_optimize("This is a simple query"))
        
        # Long complex message -> True
        long_msg = "Please explain the theory of relativity in detail with examples."
        self.assertTrue(router.should_optimize(long_msg))

    @patch("llm_pipeline.optimizer.call_llm")
    def test_optimizer_call(self, mock_call_llm):
        optimizer = PromptOptimizer(self.config)
        mock_call_llm.return_value = "Optimized Prompt"
        
        result = optimizer.optimize("Raw input")
        
        self.assertEqual(result, "Optimized Prompt")
        mock_call_llm.assert_called_once()
        args, _ = mock_call_llm.call_args
        self.assertEqual(args[0], self.config.optimizer_model_name)
        self.assertIn("Raw Message: Raw input", args[1][1]["content"])

    def test_logging_utils(self):
        with tempfile.NamedTemporaryFile(mode="w+", delete=False) as tmp:
            log_file = tmp.name
        
        try:
            logger = InteractionLogger(log_file)
            logger.log_interaction("input", True, "opt", "response")
            
            with open(log_file, "r") as f:
                line = f.readline()
                entry = json.loads(line)
                self.assertEqual(entry["user_message"], "input")
                self.assertEqual(entry["used_optimization"], True)
                self.assertEqual(entry["final_response"], "response")
        finally:
            os.remove(log_file)

class TestPipeline(unittest.TestCase):
    def setUp(self):
        self.config = PipelineConfig.default()
        self.config.retry_attempts = 1 # Speed up tests

    @patch("llm_pipeline.responder.call_llm")
    @patch("llm_pipeline.optimizer.call_llm")
    def test_pipeline_flow_optimization(self, mock_opt, mock_resp):
        pipeline = PromptRefinerPipeline(self.config)
        
        # Setup mocks
        mock_opt.return_value = "Better Prompt"
        mock_resp.return_value = "Final Answer"
        
        # Input that triggers optimization
        user_input = "Please explain quantum mechanics in detail."
        
        response = pipeline.run(user_input)
        
        self.assertEqual(response, "Final Answer")
        mock_opt.assert_called()
        mock_resp.assert_called()
        
        # Verify responder got the optimized prompt
        resp_args = mock_resp.call_args[0]
        self.assertIn("Better Prompt", resp_args[1][1]["content"])

    @patch("llm_pipeline.responder.call_llm")
    @patch("llm_pipeline.optimizer.call_llm")
    def test_pipeline_fallback_on_failure(self, mock_opt, mock_resp):
        pipeline = PromptRefinerPipeline(self.config)
        
        # Optimizer fails
        mock_opt.side_effect = Exception("API Error")
        mock_resp.return_value = "Fallback Answer"
        
        user_input = "Please explain quantum mechanics in detail."
        
        response = pipeline.run(user_input)
        
        self.assertEqual(response, "Fallback Answer")
        # Responder should receive original input
        resp_args = mock_resp.call_args[0]
        self.assertIn(user_input, resp_args[1][1]["content"])

if __name__ == "__main__":
    unittest.main()
