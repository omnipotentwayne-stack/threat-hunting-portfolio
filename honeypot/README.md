# Honeypot Deployment

From Assignment 12. Full report: [`../reports/06_honeypot-deployment.pdf`](../reports/06_honeypot-deployment.pdf)

## 1. `honeypots` package – SSH honeypot

```bash
# Windows: pip3 install honeypots fails (netifaces==0.11.0 must be compiled from source)
# Fix: install inside WSL (Ubuntu) instead
pip3 install honeypots

# start an SSH honeypot on an auto-assigned, non-privileged port
python3 -m honeypots --setup ssh --auto

# simulate an attacker from Windows PowerShell
ssh test@127.0.0.1 -p <port>
```

Fields captured per event (JSON):

| Category | Fields |
|---|---|
| Network | `src_ip`, `src_port`, `dest_ip`, `dest_port` |
| Authentication | `username`, `password` |
| Context | `action` (connection / login), `server`, `status`, `timestamp` |

## 2. Trapster Community – multi-service deception platform

```bash
git clone https://github.com/0xBallpoint/trapster-community
cd trapster-community
# removed the env_file settings from docker-compose.yml:
# they need docker-compose v2+, the machine had 1.29.2 (only used by the optional AI features)
docker-compose up

# test traffic
curl http://localhost:8080          # HTTP
curl -k https://localhost:8443      # HTTPS (emulates a firewall login page)
ssh test@localhost -p 2222          # SSH
```

13 services started (FTP, HTTP, HTTPS, SSH, DNS, VNC, MSSQL, MySQL and others). Logs are JSON with separate event types such as `ssh.connection`, `ssh.login`, `http.query`, `https.query`.

## Comparison

| | `honeypots` | Trapster |
|---|---|---|
| Configuration | One service per command-line call | Central JSON config, many services at once |
| SSH logging | Login attempts | Connection and login logged separately |
| HTTP context | – | Method, target, full headers, status code |
| Multi-deployment | – | `device` field to correlate across sensors |

Both are low-interaction honeypots: they do not capture what an attacker does after logging in.
