# 2-Layer LLM Pipeline

[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A production-quality, modular Python project implementing a 2-layer LLM pipeline with an optimizer model and a responder model.

## Overview

This system intelligently processes user prompts to ensure high-quality responses. It uses a **Router** to decide if a prompt needs optimization. If so, an **Optimizer** model rewrites the prompt to be more effective. Finally, a **Responder** model generates the answer.

### Architecture

```mermaid
graph LR
    User[User Message] --> Router{Should Optimize?}
    Router -- Yes --> Optimizer[Optimizer LLM]
    Optimizer -->|Optimized Prompt| Responder[Responder LLM]
    Router -- No --> Responder
    Responder --> Final[Final Response]
    Optimizer -.->|Fallback on Failure| Responder
```

## Features

- **Intelligent Routing**: Analyzes prompt length and keywords to determine if optimization is worth the cost/latency.
- **Prompt Optimization**: Rewrites raw user input into structured, high-quality prompts using an LLM.
- **Resilience**: Automatic retries and graceful fallback to the original message if the optimizer fails.
- **Logging**: Comprehensive JSONL logging of all interactions for analysis.
- **Modular Design**: Clean separation of concerns (Router, Optimizer, Responder, Config).
- **Type Safety**: Fully type-hinted codebase.

## Project Structure

```
.
├── src/
│   └── llm_pipeline/       # Source code
│       ├── __init__.py
│       ├── config.py       # Configuration management
│       ├── router.py       # Query routing logic
│       ├── optimizer.py    # Prompt optimization logic
│       ├── responder.py    # Response generation logic
│       ├── pipeline.py     # Main pipeline orchestration
│       ├── logging_utils.py# Interaction logging
│       ├── llm_client.py   # LLM API client stub
│       └── main.py         # CLI entry point
├── tests/                  # Unit tests
├── pyproject.toml          # Project configuration
└── README.md               # Documentation
```

## Getting Started

### Prerequisites

- Python 3.9 or higher

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/llm-pipeline.git
   cd llm-pipeline
   ```

2. Install dependencies (if any):
   ```bash
   pip install -e .
   ```

### Configuration

The pipeline is configured via environment variables or `src/llm_pipeline/config.py`.

| Variable              | Description            | Default         |
| --------------------- | ---------------------- | --------------- |
| `OPTIMIZER_MODEL`     | Model for optimization | `gpt-3.5-turbo` |
| `RESPONDER_MODEL`     | Model for response     | `gpt-4`         |
| `ENABLE_OPTIMIZATION` | Toggle optimization    | `true`          |
| `OPENAI_API_KEY`      | Your API Key           | `None`          |

### Usage

Run the pipeline interactively via the CLI:

```bash
python3 -m src.llm_pipeline.main
```
*Note: You will need to implement the actual API calls in `src/llm_pipeline/llm_client.py` to connect to a real LLM provider.*

## Development

### Running Tests

Run the unit test suite:

```bash
python3 -m unittest discover tests
```

### Code Quality

This project uses `ruff`, `black`, and `mypy` for code quality.

```bash
ruff check .
black .
mypy src
```
