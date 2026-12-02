# Log → STIX 2.1 → Firepit

From Assignment 9 (advanced task). Full report: [`../reports/05_exposed-services-recon-and-stix.pdf`](../reports/05_exposed-services-recon-and-stix.pdf)

## What was done

1. **Tool choice.** Tried Splint for STIX 2.1 conversion on Windows and WSL; it is not installable from PyPI, so switched to **Firepit** (`pip install firepit==2.3.35`) in a Python virtual environment on WSL.
2. **Data.** Selected 12 representative events from the Kaggle dataset *Cybersecurity Threat Detection Logs* covering scanning, SQL injection attempts and brute force.
3. **Manual STIX 2.1 modelling.**
   - Source / destination IPs → `ipv4-addr`
   - Protocol, request path, action, log type → `network-traffic` (with custom extensions)
   - Detection logic → `indicator` objects with STIX patterns
   - Techniques → `attack-pattern` objects mapped to MITRE ATT&CK
   - Links between them → `relationship` objects
4. **Firepit.** Flattened the bundle into a list of objects (`stix_objects.json`), loaded it with `firepit cache`, listed the tables and queried `network-traffic`, `indicator`, `attack-pattern` and `relationship` to check the data and links.

## Indicator → ATT&CK mapping

| Indicator | Pattern looks for | MITRE ATT&CK |
|---|---|---|
| Network scanning | User-agent containing "Nmap" (Nmap Scripting Engine) | T1046 Network Service Discovery |
| SQL injection attempt | Request paths with `sqlmap`, `UNION`, `phpmyadmin`, `DROP TABLE` | T1190 Exploit Public-Facing Application |
| Brute force | Traffic containing "hydra" | T1110 Brute Force |

## Limitations (as stated in the report)

- Objects were built by hand, so they are a demonstration rather than a complete dataset.
- Only 12 events were converted; this does not represent the whole dataset.
- The workflow is not automated and would not scale as is. Automating the log-to-STIX conversion is a planned next step.
