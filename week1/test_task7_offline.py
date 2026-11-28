# Offline test - no internet, no API key
from llm_api import estimate_cost, save_reply
fake_reply = "A token is a small piece of text that a model reads."
tokens, cost = estimate_cost(fake_reply)
print("Tokens:", tokens)
print("Cost: $", cost)
save_reply(fake_reply, "output/reply.txt")
with open("output/reply.txt", encoding="utf-8") as f:
    saved = f.read()
print("Saved matches fake reply:", saved == fake_reply)
print("Saved text:", saved)
prompt = "Explain in one sentence what a token is."
tokens2, cost2 = estimate_cost(prompt + " " + fake_reply)
print("Combined tokens:", tokens2)
print("Combined cost: $", cost2)
tokens3, cost3 = estimate_cost(prompt + fake_reply)
print("Glued (no space) tokens:", tokens3)
print("Glued cost: $", cost3)