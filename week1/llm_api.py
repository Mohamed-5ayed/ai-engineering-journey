# Task 7: First LLM API Script
# Steps:
# 1. Put your free API key in a file called .env
#    GEMINI_API_KEY=your_key_here
# 2. Fill in the TODO functions below
# 3. Run: python week1/llm_api.py

import json
import os
import urllib.request

# TODO: read the API key from the .env file
# Hint: open .env, find the line starting with GEMINI_API_KEY=
API_KEY = ""
with open('.env', 'r', encoding='utf-8') as f:
    for line in f:
        line = line.strip()
        if line.startswith("GEMINI_API_KEY="):
            API_KEY = line.split("=", 1)[1].strip()
            break


MODEL = "gemini-4-hydrogen"
URL = "https://generativelanguage.googleapis.com/v1beta/models/" + MODEL + ":generateContent?key=" + API_KEY

PRICE_PER_1M_TOKENS = 0.15  # dollars, example price


def call_llm(prompt):
    """TODO: send the prompt to the API and return the reply text."""
    body = {"contents": [{"parts": [{"text": prompt}]}]}
    data = json.dumps(body).encode("utf-8")
    request = urllib.request.Request(URL, data=data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(request) as response:
        raw = response.read()
        result = json.loads(raw)
        return result["candidates"][0]["content"]["parts"][0]["text"]



def estimate_cost(text):
    """TODO: estimate tokens (words * 1.3) and cost in dollars.
    Return (tokens, cost)."""
    words = len(text.split(" "))
    tokens = words * 1.3
    cost = tokens / 1000000 * 0.15
    return (tokens, cost)


def save_reply(reply, path="output/reply.txt"):
    """TODO: save the reply text into a file."""
    folder = os.path.dirname(path)
    os.makedirs(folder, exist_ok=True)
    with open(path, 'w', encoding="utf-8") as f:
        f.write(reply)


if __name__ == "__main__":
    prompt = "Explain in one sentence what a token is."
    reply = call_llm(prompt)
    tokens, cost = estimate_cost(prompt + reply)
    print("Reply:", reply)
    print("Tokens:", tokens)
    print("Cost: $", cost)
    save_reply(reply)
    print("Saved to output/reply.txt")