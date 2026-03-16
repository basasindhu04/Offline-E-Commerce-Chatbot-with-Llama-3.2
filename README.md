# Offline E-Commerce Chatbot with Llama 3.2

This project is a functional, offline customer support chatbot for 'Chic Boutique'. It uses **Ollama** to serve **Meta's Llama 3.2 (3B)** model locally, ensuring total data privacy and zero latency from external APIs.

## 🌟 Key Features
* **Privacy First:** Runs 100% locally; no data leaves the machine.
* **Prompt Engineering:** Compares Zero-Shot and One-Shot performance.
* **Automated Evaluation:** Generates a structured Markdown report of model responses.

## 🏗️ Architecture
The system follows a Client-Server model:
1.  **Server:** Ollama hosting the Llama 3.2 3B model.
2.  **Client:** Python script (`chatbot.py`) communicating via REST API.
3.  **Data Flow:** Query -> Prompt Template -> Ollama API -> Generated Response -> Results Log.

