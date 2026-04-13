# AI Agent: Autonomous System for Code Exploring & Editing

## Overview
This project is a powerful, autonomous AI coding agent powered by the Google Gemini API (`gemini-2.5-flash`). It’s designed to act as an independent software engineer inside your coding environment. Instead of just answering questions, the agent accepts a prompt from you and immediately goes to work—iteratively exploring the codebase, reading files, executing scripts, and writing code until it believes your request is fully resolved, all without needing to ask for help!

## Features
- **File System Exploration**: Automatically lists directories and views file sizes to orient itself (`get_files_info`).
- **Deep Code Context**: Capable of reading file contents to understand existing implementations and bugs (`get_file_content`).
- **Python Execution**: Runs your test scripts or main apps, passing command-line arguments and reading `stdout`/`stderr` to dynamically debug implementations! (`run_python_file`).
- **Autonomous Editing**: Creates and overwrites codebase files directly (`write_file`).
- **Iterative Planner**: The agent runs in an intelligent loop (up to 20 cycles) where it builds a plan, observes the responses of its tools, and course-corrects entirely on its own.

## Prerequisites
- Python 3+
- [`uv`](https://github.com/astral-sh/uv) (for running scripts and package management) or standard `pip`.
- A valid Google Gemini API Key.

## Setup Instructions
1. Install dependencies using your preferred method (e.g. `uv sync` if applicable).
2. Create a `.env` file in the root directory and add your API Key:
   ```env
   GEMINI_API_KEY=your_actual_key_here
   ```

## Usage
Run the agent by providing an objective in quotes. 

### Basic Command:
```bash
uv run main.py "Fix the bug: 3 + 7 * 2 shouldn't be 20."
```

### Debugging & Verbose Mode:
If you want to see the "thought process" of the AI—such as the exact tools it is invoking, token usage, and tool responses—add the `--verbose` flag:
```bash
uv run main.py "Explain how the calculator renders the result to the console." --verbose
```

### How It Works Behind the Scenes
1. **The Request**: Your prompt is combined with a rigorous "System Prompt" that locks the agent into being autonomous and explicitly forbids it from lazily asking for file paths.
2. **The Loop**: It enters a maximum 20-iteration loop. 
3. **Action & Observation**: The Gemini model returns a structured "Tool Call" (like `get_files_info()`). `main.py` catches this, executes the physical local Python function, and returns the result (the text of the files) back to the agent as a "User Message" history.
4. **Resolution**: The looping continues until the agent has successfully diagnosed the root cause, run and verified a fix, and feels prepared to give you a definitive text answer. 

## ⚠️ Warning: Rate Limiting & Costs 
Because this agent is fully autonomous, a single complex user request could trigger **10 to 20 rapid-fire API requests** to Google Gemini as the agent loops and explores.
- **Rate Limits**: If you are on the free tier of the Gemini API, you may quickly hit Rate Limit Overdraft errors (e.g., HTTP 429) if you give it complex tasks or run multiple prompts in sequence. 
- **Token Costs**: Context windows stack heavily each step of the loop. Each subsequent call re-submits the history (all the files read, all the test outputs), which can result in massive token usage. If you are on a paid plan, monitor your usage dashboard regularly to avoid surprises! 
- **Fail-Safes**: The loop is hard-capped in `main.py` at 20 iterations to prevent runaway execution. If it fails to answer by the 20th attempt, it will intentionally kill the process (`exit(1)`).
