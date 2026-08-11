# Friday AI Assistant

Your intelligent, local AI assistant capable of accessing your computer and performing various tasks automatically.

## Architecture

* **Core:** The reasoning engine (LLM loop) and memory management.
* **Tools:** Capabilities allowing the AI to interact with your local OS and web.
* **Interfaces:** Ways to interact with Friday (CLI, Voice, etc.).

## Setup
1. Ensure you have Python 3.11+ installed.
2. Install dependencies: `pip install -r requirements.txt`
3. If you want to use browser tools, install playwright browsers: `playwright install`
4. Copy `.env.example` to `.env` and fill in your preferred API keys.
5. Run the assistant: `python main.py`
