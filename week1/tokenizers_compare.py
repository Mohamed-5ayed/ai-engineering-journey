# week1/tokenizers_compare.py
# Task 10: split the SAME sentence with 3 different tokenizers and compare.
# Sentence from Task 9: "The animal didn't cross the street because it was too tired."
#
# Why this setup: the full `transformers` library + torch is hundreds of MB
# and downloads whole model weights. This script uses ONLY the small
# `tokenizers` library and 3 small tokenizer.json files (~3.2 MB total),
# so it works on a weak connection. No internet is needed at run time
# once the 3 files are downloaded.
#
# Install (once):
#     pip install tokenizers
#
# Run (from the week1 folder):
#     python tokenizers_compare.py
#
# The script downloads the 3 tokenizer files itself the first time it runs,
# then prints the tokens, the token count, and the verdict on the hypothesis
# from Task 9. It also saves the same output to output/tokenizers_compare.txt

import os
import urllib.request

from tokenizers import Tokenizer

SENTENCE = "The animal didn't cross the street because it was too tired."

# name -> (local file name, download URL)
TOKENIZERS = {
    "BERT (WordPiece)": (
        "bert-base-uncased.json",
        "https://huggingface.co/bert-base-uncased/resolve/main/tokenizer.json",
    ),
    "GPT-2 (BPE)": (
        "gpt2.json",
        "https://huggingface.co/gpt2/resolve/main/tokenizer.json",
    ),
    "T5 (SentencePiece / Unigram)": (
        "t5-small.json",
        "https://huggingface.co/t5-small/resolve/main/tokenizer.json",
    ),
}

# Special tokens are added by the tokenizer itself, they are not part
# of the sentence. They must be removed before counting real pieces.
SPECIAL_TOKENS = {"[CLS]", "[SEP]", "[PAD]", "[UNK]", "[MASK]", "<s>", "</s>", "<pad>"}

# Hypothesis from Task 9 - to be tested, not assumed:
# "didn't" = 2 pieces ("did" + "not"), "tired" = 1 piece
HYPOTHESIS = {"didn't": 2, "tired": 1}


def download_if_missing(filename, url):
    """Download a tokenizer file once; skip it if it is already here."""
    if os.path.exists(filename):
        print(f"Found {filename}, no download needed.")
        return
    print(f"Downloading {filename} ...")
    urllib.request.urlretrieve(url, filename)
    size_kb = os.path.getsize(filename) // 1024
    print(f"Downloaded {filename} ({size_kb} KB).")


def content_tokens(tokenizer, text):
    """Encode text and return only the real tokens, without specials."""
    encoding = tokenizer.encode(text)
    return [token for token in encoding.tokens if token not in SPECIAL_TOKENS]


def main():
    lines = []
    lines.append("Sentence: " + SENTENCE)
    lines.append("Hypothesis from Task 9: didn't = 2 pieces, tired = 1 piece")
    lines.append("")

    results = {}
    for name, (filename, url) in TOKENIZERS.items():
        download_if_missing(filename, url)
        tokenizer = Tokenizer.from_file(filename)

        encoding = tokenizer.encode(SENTENCE)
        tokens = encoding.tokens
        content = [token for token in tokens if token not in SPECIAL_TOKENS]

        # " didn't" and " tired" with a leading space, the same way the
        # words appear inside the sentence. This matters: GPT-2 glues the
        # space to the next token (the "G" mark), so " tired" and "tired"
        # alone can split differently.
        didnt_pieces = content_tokens(tokenizer, " didn't")
        tired_pieces = content_tokens(tokenizer, " tired")
        results[name] = (didnt_pieces, tired_pieces)

        lines.append(f"--- {name} ---")
        lines.append(f"All tokens ({len(tokens)}): {tokens}")
        lines.append(f"Content tokens, no specials ({len(content)}): {content}")
        lines.append(f"Token ids: {encoding.ids}")
        lines.append(f"didn't -> {didnt_pieces} ({len(didnt_pieces)} pieces)")
        lines.append(f"tired  -> {tired_pieces} ({len(tired_pieces)} piece)")
        lines.append("")

    lines.append("--- Verdict vs. the hypothesis ---")
    for name, (didnt_pieces, tired_pieces) in results.items():
        didnt_ok = len(didnt_pieces) == HYPOTHESIS["didn't"]
        tired_ok = len(tired_pieces) == HYPOTHESIS["tired"]
        lines.append(
            f"{name}: didn't = {len(didnt_pieces)} "
            f"({'correct' if didnt_ok else 'NOT 2'}) | "
            f"tired = {len(tired_pieces)} "
            f"({'correct' if tired_ok else 'NOT 1'})"
        )
    lines.append("")
    lines.append("Note: the three tokenizers disagree on \"didn't\" but agree")
    lines.append("on \"tired\" inside this sentence. Same sentence, same words,")
    lines.append("different splits - that is the point of Task 10.")

    text = "\n".join(lines)
    print(text)

    os.makedirs("output", exist_ok=True)
    with open("output/tokenizers_compare.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print("\nSaved to output/tokenizers_compare.txt")


if __name__ == "__main__":
    main()