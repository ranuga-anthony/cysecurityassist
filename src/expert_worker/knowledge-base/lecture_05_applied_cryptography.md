---
document_id: CYBER-REFERENCE-005-V2
title: Applied Cryptography and Key Management
category: applied_cryptography
source: "Independent educational synthesis; NIST FIPS and SP 800 standards; RFC 8017; RFC 4120"
source_type: independently_prepared_reference
processing: original_markdown
corpus_version: v2
---

# Applied Cryptography and Key Management

Selecting a cryptographic primitive is only one part of building a secure application. Developers must also select an appropriate construction, establish and protect keys, and validate identities. This document describes the main building blocks and contrasts modern choices with legacy mechanisms. Mathematical examples are for learning, not production implementation.

## Encrypting a large message

A block cipher is a keyed transformation on a fixed-size block. A mode of operation defines how the transformation is applied to a longer message. Write E_K for encryption under key K, D_K for the corresponding inverse, P_i for plaintext block i and C_i for its ciphertext. The following confidentiality-only modes illustrate why using a strong underlying cipher is not sufficient by itself.

- Electronic Codebook (ECB): C_i = E_K(P_i). Each block is independent. Identical plaintext blocks encrypted under the same key produce identical ciphertext blocks, revealing repetitions. ECB is unsuitable for general-purpose encryption of structured messages.
- Cipher Block Chaining (CBC): C_i = E_K(P_i XOR C_(i-1)), with an initialization vector (IV) in place of C_0. Recover P_i = D_K(C_i) XOR C_(i-1). CBC encryption requires an unpredictable IV, not necessarily a secret IV. The IV and ciphertext must be protected appropriately against tampering. CBC alone does not authenticate data.
- Counter Mode (CTR): encrypt a unique counter block T_i to obtain S_i = E_K(T_i), then C_i = P_i XOR S_i. Decryption applies XOR with the same keystream. Blocks can be processed independently and in parallel. Counter blocks must never repeat under the same key, even across messages. CTR alone does not supply integrity or origin authentication.

For a new application, prefer a supported authenticated-encryption construction such as AES-GCM. GCM combines counter-based encryption with an authentication mechanism and can authenticate associated data that is not encrypted. A nonce must be managed according to the construction's requirements, and failed authentication must cause rejection. Use established libraries instead of composing encryption modes and authentication manually.

## Comparing encryption algorithms

| Algorithm | Processing unit | Key information | Practical status |
|---|---|---|---|
| AES (Advanced Encryption Standard) | 128-bit block | 128, 192 or 256 bits | Modern standardized block cipher |
| DES (Data Encryption Standard) | 64-bit block | 56 effective key bits | Historical; inadequate key space |
| Triple DES (3DES, TDEA) | 64-bit block | Two or three DES keys in historical variants | Legacy; unsuitable for new encryption |
| RC4 | Stream cipher | Variable-length key; historical implementations include lengths up to 2,048 bits | Obsolete for secure new applications |

DES performs 16 Feistel rounds and has weak and semi-weak keys as well as a small effective key space. Some historical semi-weak key pairs have related inverse operations. Triple DES uses three DES operations, usually encrypt-decrypt-encrypt (EDE). With three keys A, B and C, the mathematical composition is E_C(D_B(E_A(P))). If all three keys are equal, it reduces to single DES. Multiple DES operations cannot eliminate the limitations of its small block size.

AES is based on Rijndael, selected through a NIST competition in 2000 and standardized in 2001. Every AES variant uses 128-bit blocks. AES-256 has a 256-bit key, not a 256-bit block. The theoretical number of keys is 2^128 for AES-128 (approximately 3.4 × 10^38) and 2^256 for AES-256. These counts describe possible keys, not the strength of a faulty implementation.

RC4, devised by Ron Rivest in 1987, generates a stream that is XORed with the message. It was formerly used in protocols including WEP and older TLS deployments. Statistical weaknesses make RC4 inappropriate for modern protection; its historical speed is not a reason to deploy it.

## Digests, MACs and digital signatures

Encryption does not solve every cryptographic problem. For a software release, for example, a recipient may want to establish that a downloaded file is the exact one published by a trusted maintainer, even though the file is public.

| Hash algorithm | Digest length | Security context |
|---|---:|---|
| MD5 | 128 bits | Collision attacks make it unsuitable for cryptographic trust |
| SHA-1 | 160 bits | Collision resistance is broken; legacy only for relevant security uses |
| SHA-256 | 256 bits | SHA-2 family; widely used cryptographic digest |

SHA-256 processes padded messages in 512-bit blocks. An internal 256-bit state is initialized, updated by compression for each block, and used to form the final 256-bit digest. Padding includes an encoding of message length. A trusted digest can be compared against a downloaded file's computed digest; matching a digest obtained from the same untrusted channel does not authenticate the file's publisher.

A digital signature is created with a private signing key and checked with the corresponding trusted public key. The signing algorithm normally uses hashing internally or as part of its specified operation. Verification establishes evidence of message integrity and origin authentication; reliable attribution also requires trustworthy identity binding and control of the private key. Non-repudiation is a supported objective, not an unconditional guarantee. A signature does not conceal the signed data. To obtain confidentiality as well, use an appropriate encryption scheme with the recipient's key or a hybrid encryption protocol.

| Mechanism | Main protection | Key or trust requirement |
|---|---|---|
| Unkeyed hash | Change detection against a trusted reference | Authentic reference digest |
| HMAC / CMAC | Integrity and shared-key message authentication | Shared secret |
| AEAD | Confidentiality and authenticated integrity | Shared secret and correct nonce handling |
| Digital signature | Publicly verifiable integrity and origin evidence | Private signing key and trusted public verification key |

## RSA: the mathematical model and real-world schemes

RSA is an asymmetric cryptographic family originating in the late 1970s. Its textbook mathematical model uses a modulus constructed from two primes. Given distinct primes p and q, n = pq and Euler's totient phi(n) = (p-1)(q-1). Choose e relatively prime to phi(n), and compute d such that ed = 1 mod phi(n). The public key includes (n,e); the private exponent d is secret. The public exponent 65537 is common in actual RSA implementations.

For a message representative m in the range 0 <= m < n, the simplified encryption operation is c = m^e mod n and decryption is m = c^d mod n. An independently constructed toy example uses p=11, q=17, n=187, phi(n)=160, e=3, d=107. Since 3 × 107 = 321, ed mod 160 = 1. For m=5 the ciphertext is 125; applying exponent d modulo 187 recovers 5. These tiny numbers and raw operations are deliberately insecure and demonstrate arithmetic only.

Real implementations use adequately sized keys and standardized schemes such as RSA-OAEP for encryption and RSA-PSS for signatures. Do not use raw RSA as a message encryption or signing API. Factoring the modulus is a central security concern; padding, randomness, side-channel resistance and key protection also matter.

## Establishing keys across a network

A session key is a temporary symmetric key established or derived for a particular connection or exchange. Long-term keys authenticate parties or protect key establishment; short-lived keys can restrict how much traffic is protected by one key. Key distribution can use secure provisioning channels, protected digital exchanges or hardware-backed storage. No transport or storage mechanism guarantees safety without appropriate access controls and lifecycle management.

Public Key Infrastructure (PKI) provides certificate issuance, distribution, validation and related key-management processes. A certificate associates a public key with an identity and is signed by an issuer. A relying party checks its trust chain, identity, time validity and other required constraints. A Certificate Authority (CA) is part of that trust arrangement. PKI is not itself an encryption algorithm.

Diffie–Hellman is a key-agreement technique. For a simplified finite-field illustration, agree on public parameters p and g. One party chooses secret a and publishes A = g^a mod p; the other chooses secret b and publishes B = g^b mod p. Each computes the same shared value, B^a mod p or A^b mod p, respectively. A new toy calculation: p=23, g=5, a=4 and b=3 produce A=4 and B=10; both shared values are 18. Actual protocols use vetted groups, key validation and a key derivation function. Unauthenticated Diffie–Hellman does not establish identity and cannot alone prevent a man-in-the-middle attack. Authentication can be supplied by signatures or other mechanisms specified by the protocol.

## Centralized authentication: Kerberos

A Key Distribution Center (KDC) offers a trusted intermediary for authentication and key distribution. Rather than provisioning every pair of users and services with a unique long-term secret, each principal can establish trust with the central system. This reduces pairwise key-management complexity but makes the KDC a critical service.

Kerberos version 5 illustrates this architecture through tickets and temporary keys. The Authentication Server (AS) and Ticket Granting Server (TGS) are logical roles in the KDC. The following is a conceptual client-to-service flow, rather than a complete message specification:

1. The client authenticates through the AS and receives a Ticket Granting Ticket (TGT) and client–TGS session key. The ticket is protected for the TGS; the client receives its own protected information separately.
2. The client presents the TGT and a fresh authenticator to the TGS to obtain a ticket for a named application service.
3. The TGS returns the service ticket and client–service session key. The service ticket is protected for the intended service.
4. The client presents the ticket and authenticator to that service. The service validates them and can return proof of its own identity when mutual authentication is used.

A client does not decrypt the TGT itself using the user's password. Time-limited tickets, timestamps, replay protection and time synchronization are important. The central ticket mechanism relies on symmetric cryptography; extensions can support public-key initial authentication. Tickets authenticate principals; authorization policy still determines permitted actions. This system addresses threats such as impersonation and replay without making a workstation's claimed network address sufficient proof of identity.

## References

Original explanations and calculations; external technical specifications are cited for further reading and are not reproduced here.

- NIST SP 800-38A, block cipher modes: https://csrc.nist.gov/pubs/sp/800/38/a/final
- NIST SP 800-38D, GCM: https://csrc.nist.gov/pubs/sp/800/38/d/final
- NIST FIPS 197, AES: https://csrc.nist.gov/pubs/fips/197/final
- NIST FIPS 180-4, hash algorithms: https://csrc.nist.gov/pubs/fips/180-4/final
- NIST FIPS 186-5, digital signatures: https://csrc.nist.gov/pubs/fips/186-5/final
- NIST SP 800-57 Part 1 Rev. 5, key management: https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final
- NIST SP 800-56A Rev. 3, discrete-logarithm key establishment: https://csrc.nist.gov/pubs/sp/800/56/a/r3/final
- RFC 8017, RSA cryptography specifications: https://www.rfc-editor.org/info/rfc8017/
- RFC 4120, Kerberos V5: https://www.rfc-editor.org/info/rfc4120/
