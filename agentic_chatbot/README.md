# Agentic Chatbot

## Overview

Agentic Chatbot is a Python command-line assistant that accepts natural-language prompts and responds using Google's Gemini model. LangChain agents decide whether to answer directly or call registered tools.

The project includes tools for addition, subtraction, and greeting a named person. Users interact through a terminal loop until they enter `quit`.

## Features

- Interactive terminal chat loop.
- Streaming Gemini response text.
- LangChain agent execution with tool calling.
- Addition tool for calculating sums.
- Subtraction tool that is registered with the agent.
- Greeting tool for personalized messages.
- API key loading from a local `.env` file.
- Graceful request error handling.

## Tech Stack

- **Programming language:** Python 3.14
- **AI orchestration:** LangChain and LangGraph
- **AI model/API:** Google Gemini, accessed through `langchain-google-genai`
- **Model in source:** `gemini-3.5-flash-lite`
- **Environment variables:** python-dotenv
- **Package and environment management:** uv
- **Build backend:** `uv_build`

## Project Structure

```text
agentic_chatbot/
├── main.py
├── pyproject.toml
├── .python-version
├── requirements.txt
├── uv.lock
├── README.md
├── .gitignore
└── src/
    └── agentic_chatbot/
        └── __init__.py
```

- `main.py` — Contains the chatbot loop, Gemini model setup, LangChain agent, and tools.
- `pyproject.toml` — Defines project metadata, dependencies, Python requirements, and the package entry point.
- `.python-version` — Pins the project to Python 3.14.
- `requirements.txt` — Contains the exported pinned dependency list.
- `uv.lock` — Locks dependencies for reproducible `uv` installations.
- `src/agentic_chatbot/__init__.py` — Defines the current package entry-point function.
- `.gitignore` — Excludes virtual environments and the local `.env` file.

## How It Works

1. The application loads environment variables with `python-dotenv`.
2. It creates a `ChatGoogleGenerativeAI` instance using `gemini-3.5-flash-lite`.
3. It registers three LangChain tools: `add`, `subs`, and `greet`.
4. `create_agent` combines the model and tools into an executable agent.
5. The terminal prints a welcome message and waits for user input.
6. Each non-empty prompt is wrapped in a `HumanMessage`.
7. The agent streams model output and tool-aware events.
8. Only text chunks produced by the model node are printed to the terminal.
9. API or tool-processing exceptions are printed and the loop continues.
10. Entering `quit` ends the application.

The registered `subs` tool is intended for subtraction, but its current implementation returns the sum of the two values. This is a source-code behavior that is not corrected in this README change.

## Installation and Setup

### Prerequisites

- Python 3.14
- uv package manager
- A Google API key with access to the configured Gemini model

### Clone the Repository

```bash
git clone <repository-url>
cd <repository-folder>/agentic_chatbot
```

Replace `<repository-url>` and `<repository-folder>` with the repository details.

### Install Dependencies

From the `agentic_chatbot` project directory:

```bash
uv sync
```

### Configure the API Key

Create a `.env` file in the project directory:

```dotenv
GOOGLE_API_KEY=your_google_api_key
```

Do not commit the `.env` file or share your API key. The project `.gitignore` already excludes `.env`.

An alternative requirements export is available:

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
```

## Running the Project

Run the application's main source file:

```bash
uv run python main.py
```

The terminal will display the welcome prompt. Enter a message or command and type `quit` to exit.

The `pyproject.toml` file also defines an `agentic-chatbot` entry point, but the current package function in `src/agentic_chatbot/__init__.py` prints a placeholder. Use `uv run python main.py` for the implemented chatbot workflow.

## Screenshots

No screenshots are currently included. This is a terminal application, so a screenshot of its command prompt could be added to a `screenshots/` folder later.

Example placeholder for future documentation:

```markdown
![Terminal chatbot interaction](screenshots/terminal-chat.png)
```

## Learning Outcomes

- Building an interactive terminal application in Python.
- Connecting LangChain to a Google Gemini model.
- Creating and registering agent tools.
- Streaming model response chunks.
- Wrapping user input in LangChain messages.
- Loading secrets safely from environment variables.
- Using uv for dependency and project management.

## Future Improvements

The following are proposed ideas, not currently implemented features:

- Fix the subtraction tool so it calculates `a - b`.
- Add persistent conversation memory.
- Add input validation and clearer tool parameter errors.
- Move the actual chatbot entry point into the package module.
- Add unit tests for tools and agent setup.
- Add retry and rate-limit handling.
- Extend the tool set with additional safe operations.

## Author

**Bajpai Mayank**