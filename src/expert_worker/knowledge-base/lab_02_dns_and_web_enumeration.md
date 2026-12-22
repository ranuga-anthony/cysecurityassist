---
document_id: CYBER-LAB-002
title: DNS and Web Enumeration
category: enumeration
source: CybersecurityLabtest2 - Week 3.pdf
source_pages: 41
source_type: personal_lab_notes
processing: curated_markdown
corpus_version: v2
---

# DNS and Web Enumeration

## DNS enumeration and its scope

Source pages: 1–3.

DNS enumeration obtains detailed information about DNS infrastructure and records, including hostnames, IP addresses, name servers, mail servers and subdomains. Unlike simple passive OSINT, some enumeration techniques make direct queries or many requests and may constitute active testing. The notes introduce `dnsenum`, a Kali Linux information-gathering tool that collects DNS records and reports query results and errors.

Only enumerate infrastructure within an authorised assessment scope. The source includes historic real-domain results; these are omitted from this curated corpus.

## DNS zone transfers: AXFR and IXFR

Source pages: 3–6, including explanatory images on pages 4–6.

A DNS zone transfer replicates DNS zone data from a primary name server to a secondary name server. Replication provides redundancy and reliability. A secondary can compare the SOA serial to determine whether its data is outdated.

| Transfer type | Purpose |
|---|---|
| AXFR | Full zone transfer |
| IXFR | Incremental transfer of changes |

Zone transfers commonly use TCP port 53. Unrestricted transfers risk exposing DNS records in bulk, so transfers should be limited to authorised secondary servers. The lab observed an AXFR query failure with the response `NOTIMP` (not implemented). This is evidence that the requested operation was not implemented or supported in that interaction, not conclusive proof of the exact server configuration. Network errors or other response codes may have different causes.

## Enumeration results and limitations

Source pages: 5–10 and 11–27.

The lab distinguishes ordinary record lookups from broader enumeration workflows that may include search engine data, wordlist-based subdomain discovery, WHOIS information and reverse DNS lookups. Wordlists are collections of candidate names. Reverse DNS queries look for PTR records mapping addresses to names. No returned PTR records does not prove that no hosts exist. Several names resolving to the same address may indicate shared hosting or another shared infrastructure configuration; this alone is not proof of virtual hosting.

Tools can report verbose progress, errors, timeouts and saved findings. More concurrent queries can increase traffic and load. The notes introduce `dnsenum`, `dnsmap` and `dnsrecon`; their results may differ because their data sources, defaults and wordlists differ. The notes report a compatibility issue with `dnsmap` in the author's environment, not a universal limitation of the tool. Use only approved scope and rate limits.

Editorial caution: claims in the notes about particular options (including whether an option performs WHOIS exclusively), default wordlist sizes and fixed defaults are version-dependent and have not been verified. The command recipes are not reproduced here.

## SpiderFoot and OSINT results

Source pages: 28–33.

SpiderFoot is an OSINT collection tool with a web interface. The lab selects its passive use case and reviews domain information, DNS TXT records, autonomous system membership (ASN), and information associated with physical server location. The lab illustrates how multiple publicly available information types can be organised for review. Geographic information is an estimate and should not be treated as precise physical location.

## Web resource discovery and DirBuster

Source pages: 34–41.

DirBuster is a web resource discovery tool that can crawl linked resources and check candidate paths from a wordlist. The lab demonstrates its use against a deliberately vulnerable OWASP VM and shows the discovery results and report-generation interface. HTTP response status codes provide clues about how a server handled a requested resource.

| HTTP status | Interpretation |
|---|---|
| 200 OK | Request succeeded |
| 404 Not Found | Requested resource was not found or its existence is not disclosed |
| 301 Moved Permanently | Permanent redirect |
| 401 Unauthorized | Authentication is required or not accepted |
| 403 Forbidden | Server refuses to fulfil the request |

Status codes alone do not establish that a resource exists, is accessible to every user, or is vulnerable. Custom error responses and redirects require interpretation. The source's screenshots show a report listing paths; resource discovery does not grant permission to access restricted resources.
