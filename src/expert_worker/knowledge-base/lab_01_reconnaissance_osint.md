---
document_id: CYBER-LAB-001
title: Reconnaissance and Open Source Intelligence
category: reconnaissance
source: CyberSeccurityLabtest1.pdf
source_pages: 16
source_type: personal_lab_notes
processing: curated_markdown
corpus_version: v2
---

# Reconnaissance and Open Source Intelligence (OSINT)

## Passive reconnaissance and OSINT

Source page: 1.

Passive reconnaissance gathers information without direct interaction with a target system. OSINT uses publicly accessible information. The lab focuses on low-profile information gathering and distinguishes it from more intrusive active assessments. Information categories include domain registrations, DNS records, public IP ranges, ISP and autonomous system information, organisation information, public email addresses, technology information, online presence, public vulnerability information and physical or human factors.

For an authorised assessment, the collected information helps establish what assets and information are publicly exposed. Public accessibility does not by itself authorise intrusive testing or collection of sensitive personal information.

## DNS reconnaissance and WHOIS

Source pages: 2–4.

DNS reconnaissance examines domain names, IP addresses, DNS servers and public records. WHOIS queries domain and IP registration databases and may reveal the registrar, registration details and published contact data. The notes demonstrate a terminal WHOIS lookup and a web-based WHOIS service. Registration data may be redacted or incomplete. Historical example results are not current facts about the queried domains.

Example syntax using a documentation domain:

```bash
whois example.com
```

## DNS record types and dig

Source pages: 5–8 (record explanations include the image on page 6).

`dig` queries DNS records. A default query typically requests an A record; explicitly specifying the record type makes the query clearer. `+short` requests a condensed output.

| Record | Meaning |
|---|---|
| A | Maps a hostname to an IPv4 address |
| AAAA | Maps a hostname to an IPv6 address |
| NS | Identifies authoritative name servers |
| MX | Identifies mail exchangers for a domain |
| TXT | Stores text data, including some email-security policy records |

```bash
dig example.com A
dig example.com NS +short
dig example.com MX +short
dig example.com TXT +short
```

TXT records may contain SPF, DKIM-related or DMARC-related information, though DKIM and DMARC records generally reside at specific DNS names. (Editorial clarification of the source's general explanation.)

## Authoritative name servers and recursive resolvers

Source page: 9 (screenshot explanation).

An authoritative name server provides answers from DNS zone data for which it is authoritative. A recursive resolver receives client queries, obtains or caches answers and returns them to clients. The `SERVER` field in ordinary `dig` output identifies the server that replied to the query, typically the configured recursive resolver; it is not necessarily an authoritative server for the domain.

## WHOIS versus DNS queries

Source page: 10.

WHOIS concerns registration data; `dig` concerns DNS records. The original notes describe DNS data as coming directly from the domain itself. Editorial clarification: a normal DNS query may instead be answered by a recursive resolver or its cache; the authoritative DNS infrastructure is the origin of authoritative zone data.

## robots.txt and security through obscurity

Source pages: 11–16.

A `robots.txt` file communicates crawling instructions to cooperating web crawlers. Its entries can identify paths that an operator does not want crawled, but the file does not enforce access control. The notes show that an application in the isolated OWASP lab publishes path directives in its own `robots.txt` even when the server root does not expose one.

Security lesson: sensitive resources must have appropriate server-side access controls. Omitting a link or disallowing crawling does not secure a resource. The lab explicitly keeps the deliberately vulnerable OWASP virtual machine on a host-only network rather than exposing it to a shared network.
