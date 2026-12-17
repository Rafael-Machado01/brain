---
tags: [curso, rcon, solyd, waf, ids, ips]
tipo: curso
fonte: "Solyd"
---

# WAF, IDS e IPS

## WAF — Web Application Firewall

### Detectando com wafw00f

```bash
wafw00f assiscity.com
```

```text
                   ~ WAFW00F : v2.4.2 ~
       ~ Sniffing Web Application Firewalls since 2009 ~

[*] Checking https://assiscity.com
[+] The site https://assiscity.com is behind Cloudflare (Cloudflare Inc.) WAF.
[~] Number of requests: 2
```

### Detectando com Nmap

```bash
nmap -p 80,443 assiscity.com --script=http-waf-detect
```

```text
Starting Nmap 7.993 ( https://nmap.org ) at 2026-12-17 17:01 -0300
Warning: Hostname assiscity.com resolves to 6 IPs. Using 172.67.72.119.
Nmap scan report for assiscity.com (172.67.72.119)
Host is up (0.0076s latency).
Other addresses for assiscity.com (not scanned): 2606:4700:20::ac43:4877 2606:4700:20::681a:f0d 2606:4700:20::681a:e0d 104.26.15.13 104.26.14.13

PORT    STATE SERVICE
80/tcp  open  http
| http-waf-detect: IDS/IPS/WAF detected:
|_assiscity.com:80/?p4yl04d3=<script>alert(document.cookie)</script>
443/tcp open  https

Nmap done: 1 IP address (1 host up) scanned in 1.30 seconds
```

## Links relacionados

- [[Nmap]]
- [[Cursos/Solyd/RCON/_index|Índice de RCON]]
