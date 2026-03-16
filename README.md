# Offline E-Commerce Chatbot with Llama 3.2

This project demonstrates a privacy-focused, offline customer support solution for a fictional store, **Chic Boutique**. By leveraging **Ollama** and **Meta's Llama 3.2 (3B)**, the system processes sensitive customer inquiries locally without cloud dependency.

## 🌟 Key Features
* **Data Privacy:** Zero data leakage; all processing happens on-premise.
* **Prompt Engineering:** Comparative analysis between **Zero-Shot** and **One-Shot** strategies.
* **Scalable Architecture:** Local REST API integration using a Python-based client.
* **Real-world Data:** Queries adapted from the **Ubuntu Dialogue Corpus** for realistic support scenarios.

## 🏗️ Architecture & Data Flow
The system operates as a local Client-Server architecture:
1.  **User Query:** A list of 20 adapted e-commerce questions.
2.  **Prompt Processor:** Python script injects queries into Markdown templates.
3.  **Inference Engine:** Ollama serves the Llama 3.2 3B model via a local endpoint (`http://localhost:11434`).
4.  **Logging:** Responses are captured and saved into a structured evaluation table.



## 📊 Evaluation Methodology
To measure performance, we evaluate responses based on three key metrics:
* **Relevance:** Accuracy of the information provided.
* **Coherence:** Natural language quality and grammar.
* **Helpfulness:** Ability to provide actionable next steps for the customer.

## 🛠️ Project Structure
```text
ecommerce-chatbot/
├── prompts/             # Zero-shot and One-shot templates
├── eval/                # Generated results and performance logs
├── chatbot.py           # Core Python automation script
├── report.md            # Final performance analysis
└── setup.md             # Installation and environment guide
🚀 Quick Start
Ensure Ollama is running and the model is pulled: ollama pull llama3.2:3b

Run the automation:

Bash
python chatbot.py
View the results in eval/results.md.


---

### 💡 Why this is better for your demo:
1.  **Context:** It mentions the **Ubuntu Dialogue Corpus**, which shows you followed the technical requirements.
2.  **Structure:** It includes a "Project Structure" tree, which makes you look very organized.
3.  **Visuals:** It mentions the architecture clearly, which is a common interview/demo question.

### Next Step for you:
1.  **Update the file:** Open `README.md`, delete the old text, and paste this new version.
2.  **Final Push:**
    ```powershell
    git add README.md
    git commit -m "docs: upgrade README with architecture and methodology"
    git push origin main
    ```

**You are now officially ready to present! Is there anything else you're nervous about