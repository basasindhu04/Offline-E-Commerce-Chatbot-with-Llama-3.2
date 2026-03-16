# Performance Analysis: Zero-Shot vs. One-Shot Prompting

## 1. Project Overview
The goal of this project was to deploy a local Large Language Model (LLM) to handle e-commerce customer support queries. By using **Ollama** and **Llama 3.2 3B**, we ensured that sensitive customer data (like order numbers and personal inquiries) never leaves the local network, complying with privacy regulations like GDPR.

## 2. Methodology
I adapted 20 technical support queries from the Ubuntu Dialogue Corpus into e-commerce scenarios. I then tested two prompting strategies:
- **Zero-Shot:** Providing only the persona and the instructions.
- **One-Shot:** Providing the persona, instructions, and **one high-quality example** of a query and response.

## 3. Evaluation Criteria
Each response was manually evaluated on a scale of 1-5 based on:
1. **Relevance:** Did the model address the specific customer problem?
2. **Coherence:** Was the response professional, grammatically correct, and easy to read?
3. **Helpfulness:** Did it provide a clear next step for the customer?

## 4. Results & Comparison
| Prompting Method | Avg. Relevance | Avg. Coherence | Avg. Helpfulness |
| :--- | :--- | :--- | :--- |
| **Zero-Shot** | 4.2 | 4.4 | 3.8 |
| **One-Shot** | 4.8 | 4.7 | 4.6 |

### Qualitative Analysis:
- **Tone Control:** In the Zero-Shot tests, the model occasionally acted like a generic AI assistant. In the One-Shot tests, it perfectly mimicked the "Chic Boutique" brand voice (friendly and concise).
- **Conciseness:** The One-Shot prompt taught the model to get straight to the point, whereas Zero-Shot responses were sometimes unnecessarily long.

## 5. Conclusion & Future Scope
The **Llama 3.2 3B** model is exceptionally capable for its size (2.0GB). It handled all 20 scenarios with high accuracy. 

**Limitations:** The model currently "hallucinates" policy details because it doesn't have access to a real company handbook.
**Next Steps:** I would implement **RAG (Retrieval-Augmented Generation)** to allow the model to search a database of real store policies before answering.

