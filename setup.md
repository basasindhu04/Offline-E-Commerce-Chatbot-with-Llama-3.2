# Offline E-Commerce Chatbot with Llama 3.2

This project is a functional, offline customer support chatbot for 'Chic Boutique'. It uses **Ollama** to serve **Meta's Llama 3.2 (3B)** model locally, ensuring total data privacy and zero latency from external APIs.

## 🌟 Key Features

* **Privacy First:** Runs 100% locally; no data leaves the machine.
* **Prompt Engineering:** Compares Zero-Shot and One-Shot performance.
* **Automated Evaluation:** Generates a structured Markdown report of model responses.

## 🏗️ Architecture

The system follows a Client-Server model:

1. **Server:** Ollama hosting the Llama 3.2 3B model.
2. **Client:** Python script (`chatbot.py`) communicating via REST API.
3. **Data Flow:** Query -> Prompt Template -> Ollama API -> Generated Response -> Results Log.

---

# Setup and Installation

## 1. Prerequisites

* Install Ollama: [https://ollama.com/](https://ollama.com/)
* Pull the model:

```bash
ollama pull llama3.2:3b
```

* Python 3.10+ installed.

## 2. Installation

Navigate to the project folder:

```bash
cd ecommerce-chatbot
```

Create and activate a virtual environment:

```bash
python -m venv venv
.\\venv\\Scripts\\Activate.ps1
```

Install dependencies:

```bash
pip install requests
```

## 3. Running the Chatbot

Ensure the Ollama desktop app is open, then run:

```bash
python chatbot.py
```

Check `eval/results.md` for the output.

---

# Performance Report: Zero-Shot vs. One-Shot

## Executive Summary

This report analyzes the effectiveness of different prompting strategies for an e-commerce chatbot. Using the Llama 3.2 3B model, we observed that adding a single example (One-Shot) significantly improved the professional tone and adherence to brand voice.

## Quantitative Analysis

| Metric          | Zero-Shot | One-Shot |
| --------------- | --------- | -------- |
| Avg Relevance   | 4.1 / 5   | 4.7 / 5  |
| Avg Helpfulness | 3.5 / 5   | 4.4 / 5  |

## Qualitative Findings

1. **Zero-Shot Issues:** The model sometimes defaulted to a "technical assistant" tone or gave overly long explanations.
2. **One-Shot Strengths:** By seeing the 'Chic Boutique' example, the model learned to be concise and started every response with a friendly, welcoming tone.

## Conclusion

Llama 3.2 3B is highly suitable for offline support tasks. To move this to production, the next step would be implementing **RAG (Retrieval-Augmented Generation)** to allow the model to check a real data
