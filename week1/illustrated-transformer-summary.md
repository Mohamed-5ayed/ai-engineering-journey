# The Illustrated Transformer — my summary

## Attention

The word "it" alone is ambiguous. Its meaning is decided by the words
the model focuses on.

Example: "The animal didn't cross the street because it was too tired."
- "it" refers to the animal, because the animal is the one who gets tired,
  not the street.
- If the sentence was "... because it was too wide", "it" would refer to
  the street, because the street is the one that is wide.

So Attention lets a word borrow meaning from other words in the sentence.

## My diagram

[The] [animal] [didn't] [cross] [the] [street] [because] [it] [was] [too] [tired]

it  ======>  animal   (strongest)
it  ------>  tired    (medium)
it  ......>  street   (weak)

## Self-Attention in 6 steps

1. Each word becomes 3 vectors: Query, Key, Value.
2. Score = Query of the word x Key of every other word.
3. Divide the scores by 8.
4. Softmax: scores become positive numbers that sum to 1.
5. Multiply each Value vector by its softmax score.
6. Sum the weighted Value vectors. The result is the new encoding of the word.

Embedding size: 512. Query / Key / Value size: 64.

## Tokenization

Hypothesis — to be tested in Task 10:

- "didn't" = 2 pieces: "did" (past) + "not" (negation).
- "tired" = 1 piece.