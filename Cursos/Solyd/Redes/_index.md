---
tags: [index, cursos, redes, solyd]
tipo: index
---

# Redes — Solyd

Mapa das notas de redes do curso. Os comandos estão nas notas; os scripts ficam nesta pasta.

| Nota | Assunto | Arquivos |
| --- | --- | --- |
| [[Cursos/Solyd/Redes/Introdução\|Introdução a Redes]] | LAN/WAN, IP, DHCP, NAT, ARP, UDP, TCP, DNS e portas | imagens em `Anexos/` |
| [[NetCat]] | conexão, escuta, scan e shell reversa com `nc` | — |
| [[NCat]] | NetCat com criptografia SSL | — |
| [[NGROK]] | túnel HTTP para expor uma porta local | — |
| [[SOCAT]] | redirecionamento TCP e conexão TTY | — |
| [[Sockets em Python]] | sockets TCP/UDP e os scripts da aula | `server_tcp.py`, `client_tcp.py`, `client_udp.py`, `client.c`, `transfer.txt` |

## Observações

- `client.c` é um rascunho incompleto de socket em C.
- `client_udp.py` usa `SOCK_STREAM` com `sendto`/`recvfrom`; para UDP o correto é `SOCK_DGRAM`.
- `client_ssh/` é um ambiente virtual com um exemplo de cliente SSH usando Paramiko; não é versionado e não foi copiado para este vault.
- `transfer.txt` é um arquivo de teste usado nas conexões.

## Links relacionados

- [[Cursos/Solyd/_index|Solyd]]
