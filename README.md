<div align="center">

# 📊 rag-eval-studio

**A lightweight UI to evaluate RAG pipelines and compare LLM responses side-by-side.**

[![PyPI version](https://badge.fury.io/py/rag-eval-studio.svg)](https://badge.fury.io/py/rag-eval-studio)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

<br/>

</div>

---

## ✨ Why this exists

Building a Retrieval-Augmented Generation (RAG) pipeline is easy. Figuring out if it is actually good is hard. You need to know if the context retrieved actually answers the question, and if the LLM hallucinated outside of that context.

**rag-eval-studio** provides a fast, local Streamlit dashboard where you can paste your RAG inputs and outputs, and use "LLM-as-a-judge" (powered by `litellm`) to grade the response on Context Relevance, Groundedness, and Answer Relevance.

### Features
- 📈 **Standard Metrics:** Grades on a 1-5 scale for Groundedness, Context Relevance, and Answer Relevance.
- 🎨 **Beautiful UI:** Powered by Streamlit and Pandas for clean data visualization.
- 🧠 **Bring Your Own Judge:** Use any LLM supported by `litellm` (OpenAI, Anthropic, local Ollama) as the evaluator.

---

## 🚀 Quickstart

### Install
```bash
pip install rag-eval-studio
```

### Usage

Set your API key (if using a cloud provider for the judge):
```bash
export OPENAI_API_KEY="sk-..."
```

Run the Streamlit studio:
```bash
streamlit run rag_eval/app.py
```
*(Or use the `rageval` entry point if installed globally!)*

---

## ⚠️ Evaluation limitations

The scores are heuristic judgments produced by the selected model and can vary across runs, prompts, providers, and retrieved context. Use this studio for exploratory comparisons and regression checks, not as a replacement for labeled test sets, human review, or production monitoring. Do not upload confidential data to a hosted judge unless your provider and organization permit it.

## 🤖 AI Agent Context

See [CLAUDE.md](CLAUDE.md) for contribution guidelines.

---

## 📄 License

MIT © Varun Ruhella. See [LICENSE](LICENSE) for details.

## Who this is for

RAG Eval Studio helps engineers compare retrieval-augmented generation pipelines, inspect retrieved context, and evaluate LLM answers side by side. It is a practical starting point for RAG experiments, regression checks, and prompt-quality review.

## Why star this repository

Star this project if you work on retrieval-augmented generation, LLM evaluation, vector search, or reproducible AI application testing.
