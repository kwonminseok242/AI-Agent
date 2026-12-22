<div align="center">

# 🤖 AI Agent Studio

**Hands-on notes from revisiting AI agent fundamentals, one practical exercise at a time.**

![Python](https://img.shields.io/badge/Python-3.13.2-3776AB?logo=python&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-API-412991?logo=openai&logoColor=white)
![Anthropic](https://img.shields.io/badge/Anthropic-API-D97757)
![Status](https://img.shields.io/badge/status-in%20progress-yellow)

</div>

---

## 📖 About

I have built several AI agent projects before, and this repository is where I
deliberately slow down and go deeper. While those projects taught me how to get
things working, I wanted a more systematic understanding of *why* they work:
how each API is structured, how conversation state is managed, and how design
choices affect cost, reliability, and behavior.

To do that, I am working through the Korean book **"요즘 AI 에이전트"**
(*AI Agents Today*), implementing every exercise myself, running it, and
writing down what I learn along the way. Treat this repo as a living lab
notebook: some code follows the book closely, and some is extended or
rewritten as I experiment with variations of my own.

## 🧭 What's Inside

| Folder | Topic | Highlights |
|---|---|---|
| `01_The Basics of LLM APIs` | Core LLM API usage | Chat Completions, Responses API, Anthropic Messages API |

### 01. The Basics of LLM APIs

- **`01_OpenAI_Chat Completion API Example.py`**
  A minimal chat loop using OpenAI's Chat Completions API with `system` and
  `user` roles.
- **`02_OpenAI_ResponseAPI.py`**
  The newer Responses API, including the built-in web search tool.
- **`03_AnthropicAPI.py`**
  Claude's Messages API with manual conversation history, showing that the API
  is stateless and that context must be sent on every request.

## 💡 Key Takeaways So Far

- **LLM APIs are stateless.** The model only "remembers" what is sent in
  `messages`, so conversation history is managed by the caller.
- **Roles matter.** `system`, `user`, and `assistant` messages are treated
  differently, and mislabeling them changes the model's behavior.
- **Response shapes differ by provider.** OpenAI returns `choices`, while
  Anthropic returns a list of content blocks (such as `text` and `thinking`),
  so selecting blocks by `type` is safer than relying on `content[0]`.
- **Secrets stay out of the code.** API keys are loaded from a `.env` file and
  excluded from version control.

## 🚀 Getting Started

**Requirements:** Python 3.13.2, plus an OpenAI and/or Anthropic API key.

```bash
# 1. Clone the repository
git clone https://github.com/kwonminseok242/AI-Agent.git
cd AI-Agent

# 2. Create and activate a virtual environment
python -m venv .aiagent
source .aiagent/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Add your API keys
cp .env.example .env   # then fill in your own keys
```

Example `.env`:

```env
OPENAI_API_KEY=your-openai-key
ANTHROPIC_API_KEY=your-anthropic-key
```

Run an example:

```bash
python "01_The Basics of LLM APIs/01_OpenAI_Chat Completion API Example.py"
```

## 🗺️ Roadmap
Following the structure of the book, from fundamentals to full agent systems.
### Part 1 · LLMs & LangChain
- [x] **Ch. 1** · LLM API Basics (OpenAI, Anthropic) 🔄 *in progress*
- [ ] **Ch. 2** · Building a Chatbot with LLM APIs
- [ ] **Ch. 3** · Core Concepts of LangChain
### Part 2 · Building AI Agents
- [ ] **Ch. 4** · OpenAI Agents SDK
- [ ] **Ch. 5** · Google ADK
- [ ] **Ch. 6** · LangGraph
### Part 3 · Agent Protocols
- [ ] **Ch. 7** · Anthropic MCP
- [ ] **Ch. 8** · Google A2A
### Part 4 · Advanced Projects
- [ ] **Ch. 9** · Multi-Agent News Collection & Summarization System
- [ ] **Ch. 10** · Advanced Agent with LangGraph and MCP


## 📝 Notes

This repository is for learning purposes. The book's original sample code lives
in a separate directory and is not redistributed here. API keys and any other
secrets are never committed.