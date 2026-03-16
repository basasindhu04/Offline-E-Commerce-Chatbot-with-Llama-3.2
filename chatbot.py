import requests
import json
import os

# --- Constants ---
OLLAMA_ENDPOINT = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:3b"

# --- 20 Adapted E-commerce Queries ---
QUERIES = [
    "My discount code 'SAVE20' is not working at the checkout page.",
    "How can I track the real-time shipping status of my order #12345?",
    "I received a dress but it's the wrong size. How do I exchange it?",
    "Can I cancel my order if it hasn't been shipped yet?",
    "Do you offer international shipping to Canada or the UK?",
    "What are the available payment methods besides credit cards?",
    "I forgot my account password. How do I trigger a reset email?",
    "Is the 'Midnight Blue' handbag going to be back in stock soon?",
    "I see a double charge on my bank statement for my last order.",
    "Do you have a size guide for your footwear collection?",
    "How do I apply for a refund for a damaged item I received?",
    "Can I add more items to an order I just placed ten minutes ago?",
    "Is there a physical store where I can try on these clothes?",
    "I haven't received my order confirmation email yet.",
    "How do I join your loyalty or rewards program?",
    "Are your beauty products cruelty-free and vegan?",
    "The tracking says 'Delivered' but I don't see the package anywhere.",
    "Do you offer gift wrapping services for holiday purchases?",
    "What is the warranty period for your electronic accessories?",
    "How can I contact a human agent if this chat doesn't help?"
]

def load_template(filepath):
    if not os.path.exists(filepath):
        return "Template not found. Please check prompts folder."
    with open(filepath, 'r') as f:
        return f.read()

def query_ollama(prompt):
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }
    try:
        response = requests.post(OLLAMA_ENDPOINT, json=payload)
        response.raise_for_status()
        return json.loads(response.text).get("response", "").strip()
    except Exception as e:
        return f"Error connecting to Ollama: {e}"

def main():
    print(f"🚀 Starting Evaluation using {MODEL_NAME}...")
    
    # Load Templates
    z_template = load_template("prompts/zero_shot_template.txt")
    o_template = load_template("prompts/one_shot_template.txt")

    # Prepare Results File
    results_path = "eval/results.md"
    with open(results_path, "w", encoding="utf-8") as f:
        f.write("# Evaluation Results\n\n")
        f.write("| Query # | Customer Query | Method | Response | Relevance | Coherence | Helpfulness |\n")
        f.write("|---|---|---|---|---|---|---|\n")

        for i, query in enumerate(QUERIES, 1):
            print(f"📝 Processing Query {i}/20...")

            # Run Zero-Shot
            z_prompt = z_template.replace("{query}", query)
            z_resp = query_ollama(z_prompt).replace("\n", " ")
            f.write(f"| {i} | {query} | Zero-Shot | {z_resp} | | | |\n")

            # Run One-Shot
            o_prompt = o_template.replace("{query}", query)
            o_resp = query_ollama(o_prompt).replace("\n", " ")
            f.write(f"| {i} | {query} | One-Shot | {o_resp} | | | |\n")

    print(f"✅ Finished! Results saved to {results_path}")

if __name__ == "__main__":
    main()# Final Demo Version
