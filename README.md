# 🎃 Story Generator

A minimal **DSPy** application that generates a **unique Halloween story** using a remote **Ollama** instance running on a GPU server. The app requires no input — simply run it and get a spooky one-paragraph story instantly!

---

## 🧩 Overview

This project demonstrates how to use **[DSPy](https://github.com/stanfordnlp/dspy)** to run a simple text generation pipeline powered by a **local Ollama LLM**.
It connects to your Ollama server at `http://10.0.0.133:11434`, queries a model like `llama3.1:8b`, and prints the generated story to the console.

---

## 🚀 Quick Start

### 1. Clone and enter the repo

```bash
git clone https://github.com/mikezupper/dspy-example-story-generator.git
cd dspy-example-story-generator
```

### 2. Install [uv](https://github.com/astral-sh/uv)

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### 3. Create the environment and sync dependencies

```bash
uv sync
```

This installs:

* `dspy-ai` for LLM orchestration
* `uv_build` for packaging support

---

## 🧠 Running the App

You can run the app using the defined CLI entrypoint:

```bash
uv run story-generator
```

Or directly:

```bash
uv run python -m story_generator.main
```

Example output:

```
A cold wind howled through Maple Hollow as the children, cloaked in tattered costumes, gathered around the old willow tree...
```

---

## ⚙️ Configuration

The LLM is configured in [`story_generator/main.py`](story_generator/main.py):

```python
lm = dspy.LM(
    "ollama_chat/llama3.1:8b",
    api_base="http://10.0.0.133:11434",
    temperature=0.8,
    max_tokens=400,
)
dspy.configure(lm=lm)
```

You can modify:

* **`model`** — change to any model pulled by your Ollama instance (`mistral`, `phi3`, `llama3.2`, etc.)
* **`temperature`** — adjust randomness of stories
* **`max_tokens`** — control length of stories
* **`api_base`** — point to a different Ollama host or port

---

## 🧰 Project Structure

```
story-generator/
├── pyproject.toml         # uv + DSPy configuration
├── story_generator/
│   ├── __init__.py
│   └── main.py            # Story generation logic
└── README.md
```

---

## 🧛‍♂️ Example Prompt Logic

The app defines a `HalloweenStory` signature:

> “Write a unique, PG-13 Halloween story as ONE paragraph (150–220 words). It should be eerie but fun, set on Halloween night, and avoid dialogue formatting and lists.”

DSPy uses this signature to automatically construct and execute a prediction call.

---

## 🕸️ Troubleshooting

| Issue                                        | Fix                                                                      |
| -------------------------------------------- | ------------------------------------------------------------------------ |
| `TypeError: 'module' object is not callable` | Ensure `[project.scripts]` entry points to `"story_generator.main:main"` |
| Connection refused                           | Verify Ollama is running on `10.0.0.133:11434`                           |
| `Model not found`                            | Run `ollama pull llama3.1:8b` (or your preferred model) on the GPU host  |

---

## 🧙 Author

**Mike Zupper**
📧 [me@mikezupper.com](mailto:me@mikezupper.com)