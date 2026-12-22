---
document_id: CYBER-LAB-007
title: Network Vulnerabilities and Traffic Security
category: network_security
source: Finding and Exploiting Network Vulnerabilities _ Week 7 tute.pdf
source_pages: 21
source_type: personal_lab_notes
processing: curated_markdown
corpus_version: v2
---

# Network Vulnerabilities and Traffic Security

## Plain HTTP and packet inspection

Source pages: 1–7.

The lab uses Kali Linux, Wireshark and a deliberately vulnerable web application (DVWA) within a host-only virtual network to demonstrate why plain HTTP is unsuitable for transporting sensitive information. The author generated their own lab traffic. Wireshark displays network packet details and allows filtering by protocol. The screenshots show a captured HTTP POST form submission and its decoded fields, demonstrating that form data transmitted over unencrypted HTTP may be readable by an observer with access to the traffic.

The lab describes this as basic authentication in a general sense; editorial clarification: the example shows an HTML form submission, not necessarily the HTTP Basic authentication scheme. Do not treat encoding (including URL encoding or hexadecimal display) as encryption. Real credentials and identifiers are not included in this corpus.

## HTTPS and confidentiality

Source pages: 6–7.

The central lesson of the first lab activity is to use HTTPS rather than plaintext HTTP for sensitive communications. HTTPS uses TLS to protect application data in transit, subject to correct certificate verification and secure configuration (editorial clarification). This reduces exposure of form data to network observers. TLS does not make the application itself immune to vulnerabilities.

## Man-in-the-middle (MITM) attacks and session hijacking

Source pages: 8–11 and 21.

A man-in-the-middle attack occurs when an intermediary intercepts communication between two parties, such as a client and a server, and may relay or alter messages. Session hijacking concerns unauthorised control of an established session; interception may enable hijacking when session secrets are exposed. The notes demonstrate a controlled lab scenario with Ettercap and discuss the risk to unprotected traffic. Interception should not be confused with proof that a session was actually taken over.

## ARP and ARP poisoning

Source pages: 8–15 and 21.

The Address Resolution Protocol (ARP) resolves IPv4 addresses to link-layer MAC addresses on a local network. ARP lacks built-in authentication of ordinary resolution messages. ARP poisoning involves false address mappings being accepted into a device's ARP cache. This may cause traffic intended for another device to be sent to an unexpected device, potentially enabling interception or disrupting communication.

The source uses a host machine, Kali VM and vulnerable OWASP VM. Its later screenshots show altered ARP mappings and discuss how traffic was forwarded through the intermediary. These are observations from an isolated teaching environment, not instructions for reproducing interception on a real network.

## Observing abnormal traffic and defensive implications

Source pages: 15–21.

The lab checks address mappings and observes duplicated packets in the particular capture setup: traffic was seen on its way to the intermediary and when forwarded onward. This is evidence from that lab, not a universal diagnostic signature of ARP poisoning. Unexpected changes in IP-to-MAC mappings can warrant investigation, but legitimate configuration changes can also change mappings.

The lab demonstrates why network isolation and encrypted communication matter. Additional defensive context (editorial): investigate unexpected ARP changes, use authenticated encryption, and consider appropriately configured switch protections such as Dynamic ARP Inspection on managed networks. The original operational attack steps and captured login values are deliberately excluded from this educational RAG corpus.
