---
document_id: CYBER-REFERENCE-004-CLASSICAL-V2
title: Classical Ciphers and Modular Arithmetic
category: classical_ciphers
source: "Independent educational synthesis; University of Southampton number theory chapter; SageMath classical cryptosystems documentation"
source_type: independently_prepared_reference
processing: original_markdown
corpus_version: v2
---

# Classical Ciphers and Modular Arithmetic

Classical ciphers are useful for understanding reversible transformations, key spaces and the importance of statistical security. They operate on letters rather than modern binary messages. The examples below are newly constructed for this document. None of these ciphers is suitable for protecting contemporary sensitive data.

## Representing letters as numbers

Assign A to 0, B to 1 and so on up to Z = 25. Arithmetic modulo 26 wraps around the alphabet: 28 mod 26 = 2, corresponding to C. For the examples in this document, nonalphabetic characters are left unchanged in substitution exercises and removed in transposition exercises. These conventions are part of the example, not intrinsic security properties.

## Fixed shifts: Caesar cipher

A Caesar cipher (shift cipher) substitutes a letter with another letter at a constant offset. For plaintext value P, key k and ciphertext C, encryption computes C = (P + k) mod 26. Decryption computes P = (C - k) mod 26. ROT(k) denotes a rotation of k positions; ROT(0) is the identity transformation and leaves text unchanged. ROT(3) and ROT(7) use shifts of three and seven, respectively.

| Operation | Shift | Input | Result |
|---|---:|---|---|
| Encrypt | 3 | SAFE LINK | VDIH OLQN |
| Encrypt | 7 | BLUE SKY | ISBL ZRF |
| Decrypt | 3 | FORXG | CLOUD |

For instance, X has value 23; adding 7 gives 30, or 4 after reduction modulo 26, corresponding to E. There are only 26 possible rotations (including the identity), so a shift cipher offers almost no protection. Because the same letter always maps to the same replacement, frequency analysis also remains useful.

## Variable shifts: Vigenère cipher

A polyalphabetic substitution applies different letter mappings at different positions. Vigenère derives these shifts from a repeating keyword, sometimes called a password in historical descriptions. Convert the keyword characters to numbers to obtain the keystream. If P_i and K_i are the plaintext and key values at position i, then C_i = (P_i + K_i) mod 26; decoding subtracts K_i. A tabula recta (Vigenère square) is a table of cyclic shifts and can be used instead of arithmetic: with plaintext on the rows and key on the columns, the intersection supplies the ciphertext letter.

Original exercise: encrypt `NETWORK` with the repeated keyword `KEY`.

| Position | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Plaintext | N | E | T | W | O | R | K |
| Keystream | K | E | Y | K | E | Y | K |
| Ciphertext | X | I | R | G | S | P | U |

The encrypted sequence is `XIRGSPU`. For the first letter, 13 + 10 = 23 (X); for the third, 19 + 24 = 43, which reduces to 17 (R). Subtraction with the same key stream restores NETWORK. A repeated keyword creates periodic statistical relationships; multiple shifts make simple frequency analysis harder than Caesar but do not make this cipher secure.

## Permuting positions: transposition

Substitution changes symbol identities, whereas transposition keeps the symbols and rearranges their positions. A columnar transposition uses a keyword to determine a permutation of columns. Give each column a rank by sorting keyword letters alphabetically, breaking ties from left to right. Write the input into rows under the keyword, then concatenate columns in ascending rank.

Original example: encrypt `MEET AT NOON` using `LAMP`. Remove spaces to obtain `MEETATNOON` (10 letters).

| Keyword | L | A | M | P |
|---|---|---|---|---|
| Rank | 2 | 1 | 3 | 4 |
| Row 1 | M | E | E | T |
| Row 2 | A | T | N | O |
| Row 3 | O | N | | |

Read A, L, M, P in that order: ETN, MAO, EN, TO. The resulting ciphertext is `ETNMAOENTO`. No padding characters were inserted. For a message of length n and a keyword of width w, divide n by w: q = floor(n/w), r = n mod w. The first r original columns have q+1 letters; the others have q. For this exercise, 10 = 2 × 4 + 2, so the original first two columns have three letters and the remaining two have two letters.

To decrypt, determine those original column lengths, split the ciphertext in rank order, put each segment back into its original column, then read across rows. For repeated letters, for example the keyword `LEVEL`, the ranks are 3, 1, 5, 2, 4: the two E letters retain their left-to-right ordering, as do the two L letters. This makes the permutation deterministic. A message of 19 letters with five columns has four columns of length four and one of length three. No guessing or padding is necessary if the length is known.

Transposition preserves letter counts exactly. Combining substitution and permutation illustrates ideas used in much more sophisticated modern designs, but simply combining these historical algorithms does not create a secure cryptosystem.

## References

The mathematical rules are general cryptographic concepts; all worked examples here were independently constructed. The following resources are provided for further reading, not reproduced as source text:

- University of Southampton, *Introduction to Number Theory*, chapter "More cryptography": https://www.southampton.ac.uk/~wright/1001/chapter-morecryptography.html
- SageMath reference manual, *Classical Cryptosystems*: https://doc.sagemath.org/html/en/reference/cryptography/sage/crypto/classical.html
