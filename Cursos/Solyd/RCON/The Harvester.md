---
tags: [curso, rcon, solyd, osint, theharvester]
tipo: curso
fonte: "Solyd"
---

# The Harvester

Coleta hosts, IPs, e-mails e nomes usando fontes públicas:

```bash
theHarvester -d assiscity.com -b all
```

Resultado usando sem nenhuma API key configurada (apenas fontes gratuitas):

```text
[*] IPs found: 12
-------------------
104.26.14.13
104.26.15.13
172.67.72.119
192.178.234.109
2606:4700:20::681a:e0d
2606:4700:20::681a:f0d
2606:4700:20::ac43:4877
97.74.26.1

[*] No emails found.

[*] No people found.

[*] Hosts found: 32
---------------------
*.assiscity.com
clube.assiscity.com
clube.assiscity.com:104.26.14.13
especial.assiscity.com:107.180.127.76
famosos.assiscity.com
famosos.assiscity.com:104.26.14.13
famosos.assiscity.com:104.26.15.13
famosos.assiscity.com:172.67.72.119
famosos.assiscity.com:2606:4700:20::681a:e0d
famosos.assiscity.com:2606:4700:20::681a:f0d
famosos.assiscity.com:2606:4700:20::ac43:4877
famosos.assiscity.com:2a06:98c1:3122:8000::
famosos.assiscity.com:2a06:98c1:3122:8000::4
famosos.assiscity.com:2a06:98c1:3122:e000::5
famosos.assiscity.com:2a06:98c1:3123:8000::
famosos.assiscity.com:2a06:98c1:3123:8000::4
famosos.assiscity.com:2a06:98c1:3123:e000::5
famosos.assiscity.com:8.47.69.0
famosos.assiscity.com:8.6.112.0
famosos.assiscity.com:dedicado1.infocoweb.com.br
famosos.assiscity.com:dedicado1.infocoweb.com.br.
ftp.assiscity.com
linode.assiscity.com
linode.assiscity.com:192.155.90.215
linode.assiscity.com:2600:3c03::f03c:92ff:fe33:3617
m.assiscity.com:104.26.15.13
mail.assiscity.com
media.assiscity.com
media.assiscity.com:104.26.14.13
play.assiscity.com
stg.assiscity.com
test.assiscity.com

[*] Performing SecurityScorecard scan...
Read api-keys.yaml from /etc/theHarvester/api-keys.yaml
An exception has occurred in SecurityScorecard scanning:
[!] Missing API key for SecurityScorecard.

[*] Performing BuiltWith scan...
Read api-keys.yaml from /etc/theHarvester/api-keys.yaml

[!] Missing API key for BuiltWith.
```

## Links relacionados

- [[Emails]]
- [[DNS Reverse]]
- [[Cursos/Solyd/RCON/_index|Índice de RCON]]
