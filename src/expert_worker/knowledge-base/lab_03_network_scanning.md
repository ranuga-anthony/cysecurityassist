---
document_id: CYBER-LAB-003
title: Network Scanning and Service Enumeration
category: network_scanning
source: Cybersecurity Labtest3- Week 4 - Tuesday tute.pdf
source_pages: 23
source_type: personal_lab_notes
processing: curated_markdown
corpus_version: v2
---

# Network Scanning and Service Enumeration

## Nmap and host discovery

Source pages: 1–3.

Nmap is a network assessment tool used to identify reachable hosts, report TCP and UDP port states, inspect service information and estimate operating systems. The notes demonstrate an isolated OWASP virtual machine. The `man nmap` manual explains supported options.

Host discovery identifies responding systems. The `-sn` option performs host discovery without a port scan. The notes show a single host discovery and a subnet discovery, in which three hosts responded. Editorial clarification: host discovery is not limited to ICMP; probes may vary with privileges and network conditions, including ARP on a local Ethernet network. Failure to respond is not proof that a host is offline.

## TCP scan types and interpreting responses

Source pages: 4–8.

TCP scans infer port states from packet responses. The normal TCP connection handshake is SYN, SYN/ACK and ACK. The notes discuss NULL, FIN, SYN, ACK and connect scans. A SYN scan uses an initial SYN and does not complete a normal connection; a connect scan completes the connection through the operating system. NULL and FIN scans use unusual TCP flag patterns; ACK scans provide information about filtering, not whether a service is listening.

| Scan type | Interpretation |
|---|---|
| NULL / FIN | A reset can indicate a closed port; lack of response may be ambiguous |
| SYN | SYN/ACK indicates a listening TCP port; RST generally indicates closed |
| ACK | A reset indicates unfiltered; lack of response or certain ICMP errors may indicate filtered |
| Connect | Successful TCP connection indicates an open port |

Port states depend on the scan type and received responses. An `open|filtered` state means the scanner cannot distinguish between the two possibilities; it is not definitive evidence of an open port. A `filtered` state indicates filtering prevents determination of the port state. The source's NULL-scan example incorrectly uses `-sn`; this flag is host discovery only, not a NULL scan. The notes also incorrectly imply that ICMP needs a transport protocol; ICMP is carried directly within IP. Privileges can be required for some scan types.

## UDP scanning

Source page: 9.

UDP is connectionless and has no TCP-style connection handshake. UDP services include NTP (usually port 123) and SNMP (usually port 161). UDP port-state inference can be slow because a lack of a response is ambiguous, and timeouts or rate-limited ICMP responses may delay results. A UDP response can confirm an open port; ICMP port-unreachable generally indicates closed. Silence alone does not establish that a port is open.

## Operating system and service enumeration

Source pages: 10–12.

Enumeration collects details about the configuration of systems and services. OS fingerprinting compares observed network response characteristics against known operating-system fingerprints. Nmap may return an exact, partial, uncertain or absent match. In the lab, it suggested a Linux 2.6 kernel family for the OWASP VM. Service version detection examines exposed services and tries to identify their implementation and version. Neither fingerprinting nor version detection is infallible; a version finding is not by itself proof of a vulnerability.

## Scope and port selection

Source pages: 12–17.

The notes describe specific port selection, ranges and lists rather than scanning every port. Examples include SSH (commonly 22), HTTP (commonly 80), and HTTPS (commonly 443). Service labels based on port numbers are not guarantees of which software is listening. The `--reason` option reports why Nmap assigned a state to a port or host; the lab screenshot reports `syn-ack` for open TCP ports.

The source also discusses decoy scans and proxying. This corpus retains the defensive lesson that apparent traffic sources can be misleading and source attribution needs corroboration, rather than including procedures for concealing scan origins. No proxy provides a universal guarantee of anonymity.

## Saving scan results

Source page: 18.

Nmap supports normal (`-oN`), XML (`-oX`) and grepable (`-oG`) report formats. XML is useful for structured processing; the lab discusses grepable output for command-line filtering. Editorial note: the original notes also list a JSON option (`-oJ`), which is not a standard documented Nmap output option in typical releases. Check the installed version's manual rather than relying on this claim. The tilde `~` represents the user's home directory in typical shell path expansion.

## Nmap Scripting Engine (NSE)

Source pages: 19–23 (later pages are screenshots; selected evidence summarised).

The Nmap Scripting Engine extends assessment capabilities through scripts. The notes locate scripts in `/usr/share/nmap/scripts/` on Kali and show examples of SSH algorithm information, SSH authentication method information and HTTP service information. These outputs can support a configuration review. A reported authentication method, cipher, HTTP response or service banner should be interpreted against the actual security policy and verified before making a vulnerability claim. Scripts differ in their impact; select only those appropriate for the authorised scope.
