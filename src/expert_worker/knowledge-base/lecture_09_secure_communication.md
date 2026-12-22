---
document_id: CYBER-REFERENCE-009-V2
title: Network Security Controls and Secure Communication Protocols
category: secure_communication
source: "Independent educational synthesis; NIST security control guidance; IETF RFCs on TLS, SSH, DNSSEC, IPsec and email security"
source_type: independently_prepared_reference
processing: original_markdown
corpus_version: v2
---

# Network Security Controls and Secure Communication Protocols

## Matching controls to the risk

A security control is a safeguard that reduces risk by preventing an unwanted event, detecting it, limiting the resulting damage or helping a system recover. For example, an organization running a remote administration service might require a policy defining who can connect, an operational procedure for reviewing access and a technical mechanism for authenticating connections.

Management controls establish direction and responsibilities, including policy, standards and risk decisions. Operational controls are implemented largely through people and procedures, such as account reviews and incident response. Technical controls use system capabilities such as access enforcement, encryption and monitoring. These are useful conceptual classifications rather than mutually exclusive categories.

Controls may also be grouped by purpose: supportive controls provide capabilities needed by other safeguards; preventive (preventative) controls reduce the opportunity for a violation; detective controls identify suspicious events; recovery controls restore operations or data. A safeguard can serve more than one purpose. Encryption, for example, does not replace account management or backup recovery.

## Decide what must be protected

Network security mechanisms differ in scope. A user who sends a signed email wants message authenticity even after it has been forwarded. A browser connecting to an online service needs channel security. Two office gateways may need to protect traffic for many different applications. No single protocol meets all these requirements.

| Mechanism | Protection scope | Main security property |
|---|---|---|
| DNSSEC | DNS data | Authenticity and integrity of signed DNS information |
| S/MIME or OpenPGP | Email or message contents | Signing and/or encryption |
| SSH | Remote access and multiplexed channels | Authenticated, protected session |
| HTTPS | HTTP messages carried over a secure channel | TLS-based channel security |
| TLS | Communication above a reliable transport such as TCP | Authenticated key establishment and record protection |
| IPsec | Selected IP packets | Network-layer protection according to security policy |

In a conventional TCP/IP teaching model, SSH, DNSSEC and email protocols operate at the application level; TLS provides security above transport and below application protocols such as HTTP; IPsec works at the IP/network layer. Protocol layering is a functional description rather than a guarantee of protection. TLS does not replace TCP; other designs, such as QUIC, integrate TLS handshake mechanisms differently.

## Establishing a protected web connection: TLS and HTTPS

Transport Layer Security (TLS) is commonly used to protect application communication. The handshake establishes shared cryptographic parameters and keys, and authenticates peers as required by the protocol. The record layer then protects exchanged application data. A server normally proves its identity with a certificate or another configured authentication mechanism; client certificate authentication is optional in many deployments.

TLS 1.3 establishes keys using its version-specific handshake, normally including a negotiated ephemeral key exchange or a pre-shared-key mechanism. The client begins with ClientHello, and the server responds with ServerHello when proceeding with the chosen parameters. The peers derive handshake keys, exchange the required authentication messages and use Finished messages to verify the handshake transcript. Certificate and CertificateVerify messages supply certificate-based authentication when applicable. After handshake completion, derived application traffic keys protect records with authenticated encryption (AEAD). Exact message sequences vary with the authentication and resumption mode.

Older TLS 1.2 descriptions often distinguish four conceptual stages: negotiation of capabilities in the hello messages, server authentication and key exchange, client key exchange and optional client authentication, and confirmation/activation of negotiated protection using ChangeCipherSpec and Finished. The historic message sequence can include ServerKeyExchange, ServerHelloDone and ClientKeyExchange depending on the cipher suite and authentication mode. TLS 1.3 does not use that same sequence; it does not rely on the older ChangeCipherSpec mechanism to activate negotiated keys. Finished authenticates the handshake transcript under derived keys. Do not treat a historical TLS 1.2 teaching sequence as universal.

In the older terminology, a TLS session describes reusable security parameters, whereas a connection is a particular protected communication relationship. TLS 1.3 supports resumption through its own pre-shared-key and session-ticket mechanisms. Resumption can reduce connection establishment costs, but the exact model depends on protocol version. TLS 1.0 and TLS 1.1 are obsolete for modern deployment.

HTTPS is HTTP carried with TLS protection. A browser validates the server identity, establishes cryptographic keys, and sends HTTP requests through protected communication. TLS protects data in transit, not necessarily data stored on either endpoint. It does not guarantee the site itself is trustworthy, free of software vulnerabilities or authorized to use a user's data. Certificate and hostname validation remain essential.

## Authenticating DNS records

Domain Name System Security Extensions (DNSSEC) protect the authenticity and integrity of DNS data. A signed zone publishes digital signatures for sets of DNS resource records (RRsets), and validating resolvers use trusted keys and a chain of trust to check those signatures. DNSSEC also supports authenticated denial of existence. It can help prevent acceptance of forged DNS data, including attacks intended to redirect a client to an incorrect destination.

DNSSEC does not encrypt queries or responses; DNS confidentiality is a separate goal. It signs data rather than each individual DNS transaction. Validation depends on correct deployment, signature checking and trust-anchor handling. Signed responses can be larger and require extra validation work. Historic DNS over UDP used a 512-byte message limit without extensions; EDNS allows larger advertised message sizes, and TCP can be used when necessary. DNSSEC does not prevent all forms of DNS abuse.

## Remote administration: Secure Shell

Secure Shell (SSH) replaces unprotected remote login mechanisms such as Telnet with encrypted and authenticated communication. SSH supports remote terminal access, file transfer and forwarding of logical channels. SSH version 2 is the relevant modern protocol family; historical SSH1 is obsolete.

The architecture divides responsibilities into three logical protocols:

- SSH Transport Layer Protocol: negotiates algorithms, establishes protected transport, authenticates the server and supplies confidentiality and integrity, with optional compression.
- SSH User Authentication Protocol: authenticates a user over the established protected transport.
- SSH Connection Protocol: multiplexes logical channels over the authenticated connection for supported services.

A typical connection begins with transport establishment, version identification and algorithm negotiation. The peers establish a shared secret through the selected key exchange, and the server proves possession of its host key. The client must verify the server host key through a trustworthy method. User authentication then occurs over the protected transport; authorized channels may be opened afterward. Diffie–Hellman or elliptic-curve key agreement is conceptually different from simply encrypting a chosen symmetric key with the server's public key. Strong transport cryptography cannot compensate for blindly trusting an unexpected host key or granting excessive access to an authenticated account.

## Message-level protection: S/MIME and OpenPGP

Secure/Multipurpose Internet Mail Extensions (S/MIME) supports cryptographic signing and encryption of MIME message content. It commonly uses certificate-based PKI and Certificate Authorities, which can be useful for organizational identity management. Email-client features depend on the client and its configuration.

Four common S/MIME packaging concepts are:

| Concept | What is packaged |
|---|---|
| Enveloped data | Encrypted content and protected content-encryption keys for recipients |
| Signed data | Message content together with a digital signature for verification |
| Clear-signed data | Readable message with a separate signature representation |
| Signed and enveloped data | Nested signing and encryption to combine protections |

Base64 is an encoding rather than an encryption algorithm. A signature can be verified only if the verifier has the relevant trusted key and understands the signature format. Clear-signed content can remain readable without successful verification.

Pretty Good Privacy (PGP) and the OpenPGP standard support message signing and encryption. A possible trust model is a decentralized web of trust, in which users attest to associations between identities and keys; centralized key management can also be used. S/MIME typically uses a certificate hierarchy, while OpenPGP permits other identity-verification arrangements. The trust model, not simply the algorithm, determines how the recipient establishes confidence in a public key.

Hybrid encryption combines a fresh symmetric content key for efficient message encryption with public-key protection of that key for the intended recipient. For a signed and encrypted message, a sender can sign using a private signing key, then encrypt the content and signature; the recipient recovers the content key, decrypts and verifies using the trusted sender public key. The actual order and algorithms depend on the message format and implementation. A hash algorithm such as SHA-256 is not on its own a signature algorithm. Message-level protection may persist after delivery, unlike protection limited to one transport connection; metadata and endpoint exposure remain possible.

## Protecting packets: IPsec

Internet Protocol Security (IPsec) provides mechanisms for authenticating and/or encrypting selected IP traffic. Its architecture uses security policies and security associations (SAs) to determine which packets receive which protection. A security association specifies parameters for a direction of protected traffic. Key establishment and management are commonly performed with IKE. IPsec can protect traffic without requiring every application to implement its own cryptography.

Encapsulating Security Payload (ESP) can provide confidentiality, integrity and origin authentication depending on the selected configuration. Authentication Header (AH) provides authentication and integrity without payload encryption. The following comparison describes ESP with encryption enabled:

| Property | Transport mode | Tunnel mode |
|---|---|---|
| Encrypted portion | Original upper-layer payload and relevant ESP trailer fields | Entire original IP packet, including its inner IP header, and relevant ESP trailer fields |
| Routing header | Original IP header remains available for routing | A new outer IP header is available for routing |
| Typical use | Host-to-host protection | Gateway-to-gateway VPN or remote-access tunnel |

In transport mode, the original IP header remains outside ESP's encrypted portion. In tunnel mode, the protected inner packet is encapsulated behind a new outer header. ESP does not encrypt that outer routing header. Integrity coverage is distinct from encryption coverage and depends on the selected IPsec protocol and configuration.

An independently constructed example is a company connecting two offices through security gateways. Selected traffic between office subnets enters an IPsec tunnel; the outer addresses allow packets to travel between gateways, and the destination gateway recovers and forwards the original inner packet. This can simplify protection for applications unaware of the tunnel. Remote-access VPNs can similarly protect selected traffic from individual devices. Partner connectivity and internal network links are other use cases. Proper routing and policy enforcement are required; IPsec cannot guarantee that traffic outside a configured tunnel is protected. Endpoint security and application authorization remain necessary.

## References

These are independently written educational explanations, not reproduced protocol specifications. The RFCs are cited by title and number for further reading; their rights remain with their respective holders.

- NIST CSRC glossary, security controls and related terminology: https://csrc.nist.gov/glossary
- RFC 9846, TLS 1.3 (obsoletes RFC 8446): https://www.rfc-editor.org/info/rfc9846/
- RFC 5246, historical TLS 1.2 specification: https://www.rfc-editor.org/info/rfc5246/
- RFC 4033, DNS Security Introduction and Requirements: https://www.rfc-editor.org/info/rfc4033/
- RFC 4251, SSH Protocol Architecture: https://www.rfc-editor.org/info/rfc4251/
- RFC 8551, S/MIME Version 4.0: https://www.rfc-editor.org/info/rfc8551/
- RFC 9580, OpenPGP: https://www.rfc-editor.org/info/rfc9580/
- RFC 4301, Security Architecture for IP: https://www.rfc-editor.org/info/rfc4301/
- RFC 4303, IP Encapsulating Security Payload: https://www.rfc-editor.org/info/rfc4303/
