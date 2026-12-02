# Kestrel Hunt Workflow – RedLine Stealer Scenario

> **Scenario exercise.** This is a hunt design written for Assignment 8. The environment, hosts, counts and scores are part of the scenario; no real enterprise data was used. Full report: [`../reports/04_kestrel-hunt-workflow-redline-scenario.pdf`](../reports/04_kestrel-hunt-workflow-redline-scenario.pdf)

## Setting

A mid-sized SOC (300 Windows endpoints, 50 Linux servers) queries its SIEM through **STIX-Shifter**. External threat intelligence reports an active RedLine Stealer campaign with known C2 infrastructure.

## Hunt phases

| Phase | Data source | Kestrel analytics / logic | What it finds |
|---|---|---|---|
| 1. Network IOC search | Network traffic (SIEM via STIX-Shifter) | Query outbound connections to known RedLine C2 domains | Which hosts talked to C2, and how often |
| 2. PowerShell analysis | Sysmon Event ID 1 (process creation) | `psd` (PowerShell deobfuscator) → `suspicious-scoring` | Base64-encoded downloader commands; processes above the risk threshold |
| 3. Lateral movement | Windows logon events 4624/4625 + network traffic | `lateral-movement-detection` (K-means clustering of users, sources, destinations) | Accounts logging in to servers outside their normal pattern (stolen-credential use) |
| 4. Threat-intel enrichment | Network-traffic entities to the C2 domain | `domain-enrichment`, `sansipenrich`, `piniponmap` | Domain reputation, SANS ISC activity, geographic map of infrastructure |
| 5. Exfiltration check | NetFlow from the file server | `dataexfiltration` (baseline + statistical anomaly) | Outbound volume far above baseline to the C2 domain |

## Response steps proposed

1. Isolate the affected hosts.
2. Push the C2 domain and related IPs to EDR and firewall blocklists.
3. Reset credentials of the abused account and any others exposed.
4. Export Kestrel variables and enriched results as STIX bundles for forensics.
5. Use Kestrel backward tracking to find the initial intrusion vector and other affected endpoints.

## Also in the report

- A summary table of the Kestrel analytics library (purpose, required input, output attributes, limitations).
- Part 1: passive OSINT on scam domains collected from Bitcointalk and paste sites, verified with WHOIS and VirusTotal.
