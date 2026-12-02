# Tools and Commands Used

## Threat intelligence and lookups
- **VirusTotal, Pulsedive, AbuseIPDB** – IP / domain reputation
- **WHOIS, reverse WHOIS (ViewDNS.info), crt.sh** – registration history, shared ownership, certificates
- **BuiltWith** – technology stack and history of a website
- **Google dorks** – `site:`, `inurl:`, `intitle:` style searches
- **Have I Been Pwned** – breach exposure of e-mail addresses

## Internet-wide search and reconnaissance (passive)
- **Shodan, Censys, ZoomEye** – exposed services (e.g. `port:27017`, `services.service_name: ELASTICSEARCH`, `port:6379`)
- **CloudStorageFinder, GrayHatWarfare** – publicly listed cloud-storage buckets

## OSINT on people and documents
- **holehe, Epieos** – which services an e-mail address is registered with
- **Sherlock, Maigret, Nexfil** – username search across platforms
- **ExifTool, Metagoofil, PyPDF2** – document metadata

## Hunting and analysis
- **Kestrel** (kestrel-lang) – declarative hunting language; analytics such as `psd`, `suspicious-scoring`, `lateral-movement-detection`, `domain-enrichment`
- **STIX-Shifter, STIX 2.1, Firepit** – normalising data into STIX and querying it
- **Sysmon, Windows event logs** (Event ID 1, 4624, 4625)
- **MITRE ATT&CK** – mapping behaviour to techniques

## Deception
- **honeypots** (Python package), **Trapster Community**

## Environment and network commands
- WSL (Ubuntu 22.04), Python virtual environments, Docker Compose, Google Colab
- Windows: `netstat`, `ipconfig`, `route print`, `nslookup`, `Resolve-DnsName`, `curl`, `ssh`
- Chrome DevTools (Network tab)
