---
tags: [index, cursos, rcon, solyd]
tipo: index
---

# RCON — Solyd

Mapa das notas de reconhecimento (RCON) do curso. As notas registram coleta de informações com OSINT, DNS e ferramentas de enumeração; os arquivos de apoio ficam nesta pasta.

| Nota | Assunto | Arquivos de apoio |
| --- | --- | --- |
| [[DNS Reverse]] | DNS reverso, `dig`, `dnsenum`, crt.sh e Amass (pendente) | `dns_scan.sh`, `dns_wordlist.txt` |
| [[DNS Enum com Python e C]] | força bruta de subdomínios em Python e C | `dnsenum.py`, `dnsenum.c`, `dns_wordlist.txt` |
| [[ZoneTransfer]] | transferência de zona (AXFR) com `dig` | — |
| [[WhoIs]] | consulta dos dados de registro de um domínio | saídas em `pentest-bancocn/` |
| [[Coleta OSINT]] | The Harvester, Hunter.io, Have I Been Pwned, Shodan, Vazamentos e Wayback Machine | imagem em `Anexos/` |
| [[Google Hacking]] | operadores e dorks do Google | — |
| [[WAF IDS IPS]] | detecção de WAF com `wafw00f` e Nmap | saídas em `pentest-bancocn/` |
| [[Nmap]] | scan de portas, faixas, rede e versões de serviço | — |
| [[NetCat - Capturando banners]] | banner grabbing e scan de portas com `nc` | — |
| [[Scanners de rede]] | port scan TCP em Python/C e ICMP fast scan | `port_scan.py`, `port_scan.c`, `icmp_fast_scan.py`, `log1.txt` |
| [[RCON WEB]] | Burp Suite, Dirb, `robots.txt`/`sitemap.xml` e crawling | imagem em `Anexos/` |
| [[Coleta web com Python]] | web crawler, email finder e força bruta de diretórios | `web_crawler.py`, `email_finder.py`, `bruteforce_domains.py`, `domains-wordlist.txt` |

## Arquivos

- `dns_scan.sh` e `dns_wordlist.txt` — script shell e wordlist usados para testar subdomínios de `bancocn.com`.
- `dnsenum.py` e `dnsenum.c` — força bruta de subdomínios usando a `dns_wordlist.txt`.
- `port_scan.py`, `port_scan.c` e `icmp_fast_scan.py` — scanners de portas TCP e de hosts via ICMP.
- `web_crawler.py`, `email_finder.py` e `bruteforce_domains.py` — coleta de links e e-mails e força bruta de diretórios; usam `requests` e `beautifulsoup4`.
- `domains-wordlist.txt` — caminhos usados pelo `bruteforce_domains.py`.
- `log1.txt` — saída gerada pelo `icmp_fast_scan.py` (no momento contém `[]`).
- `pentest-bancocn/` — saídas de `dnsenum`, `wafw00f` e `whois` coletadas durante a aula.
- `assiscity.com_ips.txt` — arquivo vazio.

## Observações

- `bancocn.com` é o alvo de laboratório do curso; os arquivos em `pentest-bancocn/` são saídas dessas ferramentas.
- Dados pessoais de WHOIS foram omitidos em [[WhoIs]].
- Os scanners e scripts de enumeração são exemplos de estudo; use apenas em hosts próprios ou redes autorizadas.

## Links relacionados

- [[Cursos/Solyd/_index|Solyd]]
