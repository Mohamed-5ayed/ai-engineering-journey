import tiktoken

Phrase = "The animal didn't cross the street because it was too tired."

def num_of_token(Phrase, oneEncoding):
    encoding = tiktoken.get_encoding(oneEncoding)
    tokens = encoding.encode(Phrase)
    tokens_num = len(tokens)
    return tokens_num

def print_each_word(Phrase, oneEncoding):
    encoding = tiktoken.get_encoding(oneEncoding)
    tokens = encoding.encode(Phrase)
    for token in tokens:
        word = encoding.decode([token])
        print(word)

def estimate_cost(num_of_tokens):
    return (num_of_tokens / 1000000 * 0.15)
    
    
for oneEncoding in ["cl100k_base", "r50k_base"]:
    # Num of Tokens
    

    print(f"Number of Tokens: {num_of_token(Phrase, oneEncoding)}")
    print()
    print(f"Cost of {oneEncoding}: {estimate_cost(num_of_token(Phrase, oneEncoding))}")
    print()


    # Print Each Token
    print("Each Single Token's Number: ")
    print_each_word(Phrase, oneEncoding)

cl100k_count = num_of_token(Phrase, "cl100k_base")
r50k_count = num_of_token(Phrase, "r50k_base")

if cl100k_count > r50k_count:
    print("cl100k_base split the sentence into more tokens than r50k_base.")
elif r50k_count > cl100k_count:
    print("r50k_base split the sentence into more tokens than cl100k_base.")
else:
    print("Both encodings split the sentence into the same number of tokens.")