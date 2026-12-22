---
document_id: CYBER-REFERENCE-004-V2
title: Cryptographic Building Blocks and Security Properties
category: cryptography_fundamentals
source: "Independent educational synthesis; NIST CSRC glossary and cryptographic standards; RFC 2104"
source_type: independently_prepared_reference
processing: original_markdown
corpus_version: v2
---

# Cryptographic Building Blocks and Security Properties

## Choosing a protection goal

Suppose a service stores customer records, transfers them to a second service and later verifies an archived transaction. The three activities have different security requirements. Cryptography supplies mathematical tools for addressing those requirements, but a complete cryptosystem also includes key handling, protocols, implementation and operational controls. Cryptanalysis investigates the strength of those tools and the ways their security assumptions can fail.

Four commonly discussed goals are confidentiality, integrity, authentication and non-repudiation:

| Goal | What the system should establish | Example mechanism |
|---|---|---|
| Confidentiality | Unauthorized observers cannot read protected information | Encryption with protected keys |
| Integrity | Unauthorized modifications can be detected | MAC, signature or authenticated encryption |
| Authentication | A claimed identity or message origin can be verified | Challenge-response or signature verification |
| Non-repudiation | Evidence can be associated with an originator | Digital signatures supported by trustworthy identity and key custody |

A valid signature supports non-repudiation but does not automatically establish legal responsibility. Integrity and authentication are related, not interchangeable. Authorization is another concern: even a correctly authenticated user may lack permission to access a resource.

Data at rest resides in storage, such as a backup or database. Data in transit (in motion) travels between systems; protecting the network channel helps resist interception and alteration. Data in use is being processed, for example in RAM. Encrypting a disk and a network channel does not necessarily protect the plaintext inside a running application. Access controls, protected execution environments and specialized techniques may address some of that exposure.

## Encryption as a keyed transformation

Plaintext is the original input; ciphertext is the encrypted output. Encryption (enciphering) transforms plaintext using an algorithm and key, while decryption (deciphering) reverses that operation using the appropriate key. Modern security should not depend on keeping a standard algorithm secret. A key is a parameter whose secrecy, authenticity or integrity matters according to its role.

Two independent ways to classify encryption are by how keys are related and by how the input is processed. A symmetric system uses a shared secret for the relevant cryptographic operations. An asymmetric or public-key system uses mathematically related public and private keys. Block ciphers operate on a fixed-size block; stream ciphers generate a sequence of values that can be combined with a message stream. Substitution replaces symbols, whereas transposition rearranges positions. These historical techniques help explain confusion (obscuring relationships involving the key and ciphertext) and diffusion (spreading the effect of input changes across output). Neither a simple substitution nor a permutation is adequate modern protection.

AES is a block cipher with a 128-bit block size, regardless of which supported key size is selected. A block cipher needs a suitable mode of operation to protect longer data. A stream cipher typically combines plaintext P with keystream S using exclusive OR: C = P XOR S, and P = C XOR S. XOR reverses itself. Repeating the same keystream with the same key across messages can undermine confidentiality. Key size, algorithm, nonce usage and implementation all influence security.

## Shared secrets and public keys

Symmetric encryption is efficient for bulk data such as a large backup. Both communicating parties need access to the appropriate secret key. The security of a shared-key system therefore depends on how keys are generated, stored, exchanged, rotated and revoked.

If every unordered pair of N participants needs its own distinct secret key, there are N(N-1)/2 pairwise keys. For 100 participants this yields 4,950 keys; for 20 it yields 190. A centralized key distribution design can avoid maintaining a long-term secret for every possible pair, but introduces a trusted service. Symmetric encryption by itself does not establish authenticity; a separate MAC or an authenticated-encryption scheme is needed.

In public-key encryption, anyone who has a verified copy of a recipient's public encryption key can encrypt for that recipient. The private key is required for decryption. A signing key is instead used to generate signatures that can be checked with its corresponding verification key. Not all public-key algorithms perform both functions. Digital signatures are not generally "encryption with the private key."

With one public/private key pair per participant, N participants have N key pairs, or 2N individual keys; 100 participants have 100 pairs (200 individual keys). This is a different scaling model from pairwise symmetric secrets, not a guarantee that a deployment needs only one key per person. Public-key operations are usually more computationally costly than bulk symmetric encryption; hybrid schemes combine their advantages. Verification of public-key identity remains essential.

## Hash functions: fingerprints rather than encryption

A deterministic hash function maps inputs of varying length to fixed-length digests. A digest is not ciphertext and does not have a normal decryption operation. For hash function H and message m, h = H(m). A cryptographic hash should make the following computational tasks difficult:

- Preimage resistance: given h, find an input m that hashes to h.
- Second-preimage resistance: given m, find a different input with the same digest.
- Collision resistance: find any two different inputs that produce the same digest.

A collision exists when distinct inputs x and y satisfy H(x) = H(y). Fixed-length outputs cannot be unique for all possible inputs. A file checksum calculated with a secure hash can reveal changes when compared to a digest obtained through a trusted channel, but an attacker who can replace both the file and the digest defeats this check. An unkeyed hash does not authenticate a sender.

Some hash constructions pad input with extra bits and a length encoding to meet their processing format. Password verification requires a purpose-built salted, cost-configurable password hashing scheme rather than a fast general-purpose message digest alone. Password hashing and encryption solve different problems.

## Authentication tags and authenticated encryption

A message authentication code (MAC) uses secret key material to produce a tag for a message. The receiver checks the tag with the shared key. Successful verification supplies evidence of integrity and origin from a holder of that secret, not necessarily which holder produced the tag. A MAC does not itself conceal a message and cannot establish independent non-repudiation among parties that share the same key.

HMAC is a hash-based message authentication code. Its construction uses separate inner and outer keyed hash computations; simply concatenating a password and message and hashing them is not equivalent. CMAC is a cipher-based message authentication code using a block cipher with prescribed chaining, padding and derived subkeys. Unlike encryption, either can authenticate data that remains readable.

Authenticated encryption with associated data (AEAD) protects both ciphertext confidentiality and integrity, and can authenticate unencrypted associated information such as a message type. An authentication tag must be verified before plaintext is accepted. AES-GCM is a standardized example; its nonce requirements must be satisfied. Authenticated encryption need not combine separate HMAC and CMAC algorithms. Using a vetted library and protocol is preferable to constructing custom cryptographic combinations.

## Concealment and cryptanalysis

Steganography hides the presence of information, such as by embedding it in an image; cryptography conceals meaning or provides security properties. The two can be combined. Steganalysis seeks evidence of hidden information. No detection tool guarantees discovery of every hidden message.

Cryptanalytic techniques are useful for understanding assumptions and choosing adequate protection. Frequency analysis examines symbol distributions; known-plaintext analysis studies corresponding plaintext and ciphertext; differential cryptanalysis examines relationships between input differences and output differences. A brute-force search considers possible keys, whereas a dictionary attack prioritizes likely passwords or other candidates. A collision attack targets equal hash outputs. A downgrade attack attempts to induce a weaker protocol or algorithm choice rather than directly breaking strong cryptography. Quantum algorithms motivate planning for migration of vulnerable public-key schemes; they do not affect every cryptographic mechanism identically or imply a definite date of compromise.

## References

This is an original educational synthesis of standard concepts, not a reproduced standard or lecture. Consult the specifications for implementation details.

- NIST CSRC glossary: https://csrc.nist.gov/glossary
- NIST SP 800-57 Part 1 Rev. 5, key management: https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final
- NIST FIPS 197, AES: https://csrc.nist.gov/pubs/fips/197/final
- NIST FIPS 180-4, Secure Hash Standard: https://csrc.nist.gov/pubs/fips/180-4/final
- NIST FIPS 186-5, Digital Signature Standard: https://csrc.nist.gov/pubs/fips/186-5/final
- RFC 2104, HMAC: https://www.rfc-editor.org/info/rfc2104/
- NIST block cipher techniques (including CMAC and GCM): https://csrc.nist.gov/Projects/block-cipher-techniques/bcm
- NIST post-quantum cryptography standards announcement: https://csrc.nist.gov/News/2024/postquantum-cryptography-fips-approved
