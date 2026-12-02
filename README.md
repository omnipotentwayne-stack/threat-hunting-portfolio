# Threat Hunting Portfolio

Coursework from **Threat Hunting** (National Taiwan University of Science and Technology, Dept. of Information Management, Fall 2025, instructor Prof. Raymund Lin).
Twelve individual assignments covering threat-intelligence investigation, hypothesis-driven hunting, OSINT reconnaissance and deception technology. Reports were written in English.

**Wei-Cheng (Wayne) Lin** · [LinkedIn](https://www.linkedin.com/in/wayne-lin-34860b1a3/)

## Skills shown

`Threat Intelligence` `OSINT` `Hypothesis-driven Hunting` `Kestrel` `STIX 2.1` `MITRE ATT&CK` `Sysmon` `Firepit` `Honeypots` `WSL` `Docker Compose`

## Highlights

**1. Don't call it malicious until it's verified** – [report](reports/01_suspicious-connection-investigation.pdf)
Unknown connections found with `netstat` on my own machine were checked against VirusTotal, Pulsedive, AbuseIPDB and WHOIS. All sources pointed to Microsoft-owned infrastructure, so the alert was closed as benign. The point: cross-check several sources before reaching a verdict.

**2. Kestrel hunt workflow (scenario)** – [summary](hunt-workflow/README.md) · [report](reports/04_kestrel-hunt-workflow-redline-scenario.pdf)
A five-phase hunt for a RedLine Stealer scenario: C2 IOC search → PowerShell deobfuscation and scoring (Sysmon) → lateral-movement clustering (logon events) → threat-intel enrichment → exfiltration anomaly check, followed by containment steps.

**3. Exposed services and log-to-STIX** – [STIX summary](stix/README.md) · [report](reports/05_exposed-services-recon-and-stix.pdf)
Passive reconnaissance of internet-exposed MongoDB, Elasticsearch/Kibana, Redis and cloud storage with a risk assessment and fixes for each; then security logs modelled as STIX 2.1 objects mapped to MITRE ATT&CK (T1046, T1190, T1110) and loaded into Firepit.

## All assignments

| # | Date | Topic | Tools | Report |
|---|---|---|---|---|
| 1 | 2025-09-08 | APT group profile (POLONIUM) and C2 infrastructure lookup | Shodan, VirusTotal | – |
| 2 | 2025-09-15 | Investigating suspicious connections on a personal PC | netstat, VirusTotal, Pulsedive, AbuseIPDB, WHOIS | [PDF](reports/01_suspicious-connection-investigation.pdf) |
| 3 | 2025-09-22 | Investigating an unknown third-party domain seen while browsing | Chrome DevTools, nslookup, WHOIS, BuiltWith, Google dorks, curl | [PDF](reports/02_suspicious-domain-investigation.pdf) |
| 4 | 2025-10-06 | Hypothesis → analytic → log matching with an LLM-assisted hunt system (Thelma) | Thelma, Sysmon | – |
| 5 | 2025-10-13 | Spotting brand-impersonation domains in newly registered domain feeds | WHOIS, reverse WHOIS, DNS, crt.sh | [PDF](reports/03_brand-impersonation-domains.pdf) |
| 6 | 2025-10-20 | Domain generation algorithms (16 types) and first Kestrel hunts | Python notebook (Colab), Kestrel, WSL | – |
| 7 | 2025-10-27 | What public PDFs leak through metadata | ExifTool, Metagoofil, PyPDF2, Have I Been Pwned | – |
| 8 | 2025-11-03 | Passive OSINT on scam domains + Kestrel hunt workflow design | WHOIS, VirusTotal, Kestrel analytics | [PDF](reports/04_kestrel-hunt-workflow-redline-scenario.pdf) |
| 9 | 2025-11-10 | Exposed-service reconnaissance + log-to-STIX 2.1 with Firepit | Shodan, Censys, ZoomEye, CloudStorageFinder, GrayHatWarfare, Firepit | [PDF](reports/05_exposed-services-recon-and-stix.pdf) |
| 10 | 2025-11-17 | Assessing my own digital footprint | holehe, Epieos, Sherlock, Maigret | – |
| 11 | 2025-11-24 | Account-recovery information leaks; cross-platform profile correlation | Browser analysis, Nexfil | – |
| 12 | 2025-12-01 | Deploying and comparing two honeypots | honeypots (SSH), Trapster, Docker Compose | [PDF](reports/06_honeypot-deployment.pdf) |

Other reports are available on request (some contain personal data of mine or of third parties, so they are not published).

## Repository layout

```
reports/         six selected reports (PDF)
hunt-workflow/   Kestrel RedLine scenario, phase by phase
stix/            log → STIX 2.1 modelling and ATT&CK mapping
honeypot/        honeypot setup commands and log fields
code/            small Kestrel scripts and a PDF-metadata checker
tools-and-commands.md
```

## Notes

- Third-party IP addresses, hostnames and bucket names in report 05 have been redacted and its reconnaissance screenshots blurred. All reconnaissance was passive (search engines and public listings); no system was accessed.
- Report 04 is a scenario exercise; the hosts and numbers in it are not from a real incident.
- Student ID has been removed from all reports.
- AI tools were used for language editing, as acknowledged in each report.
