---
tags: [index, cursos, rcon, solyd]
tipo: index
---

# RCON — Solyd

Mapa das notas de reconhecimento (RCON) do curso. As notas registram coleta de informações com OSINT, DNS e ferramentas de enumeração; os arquivos de apoio ficam nesta pasta.

| Nota | Assunto | Arquivos de apoio |
| --- | --- | --- |
| [[AMASS]] | enumeração de subdomínios com Amass | — |
| [[DNS Reverse]] | DNS reverso, `dig`, `dnsenum` e subdomínios com crt.sh | `dns_scan.sh`, `dns_wordlist.txt` |
| [[ZoneTransfer]] | transferência de zona (AXFR) com `dig` | — |
| [[WhoIs]] | consulta dos dados de registro de um domínio | saídas em `pentest-bancocn/` |
| [[The Harvester]] | coleta de hosts, IPs e e-mails com `theHarvester` | — |
| [[Emails]] | descoberta de e-mails com Hunter.io e verificação de vazamentos | imagem em `Anexos/` |
| [[Google Hacking]] | operadores e dorks do Google | — |
| [[Shodan]] | busca de dispositivos e serviços expostos | — |
| [[Vazamentos]] | consulta de bases de dados vazadas | — |
| [[Wayback Machine]] | versões antigas de sites | — |
| [[WAF IDS IPS]] | detecção de WAF com `wafw00f` e Nmap | saídas em `pentest-bancocn/` |
| [[Nmap]] | scan de portas, faixas, rede e versões de serviço | — |
| [[NetCat - Capturando banners]] | banner grabbing e scan de portas com `nc` | — |

## Arquivos

- `dns_scan.sh` e `dns_wordlist.txt` — script e lista usados para testar subdomínios de `bancocn.com`.
- `pentest-bancocn/` — saídas de `dnsenum`, `wafw00f` e `whois` coletadas durante a aula.
- `assiscity.com_ips.txt` — arquivo vazio.

## Observações

- `AMASS.md` ainda está sem conteúdo; a nota foi criada como espaço para os comandos da aula.
- `bancocn.com` é o alvo de laboratório do curso; os arquivos em `pentest-bancocn/` são saídas dessas ferramentas.
- Dados pessoais de WHOIS foram omitidos em [[WhoIs]].

## Links relacionados

- [[Cursos/Solyd/_index|Solyd]]
